import { getClient, requireOwnerAal2 } from "./shared.js";

const client = getClient();
const $ = id => document.getElementById(id);
const state = { user:null, kind:"articles", articles:[], categories:[], selected:null, ready:false };
const articleInputs = ["slug","category","title-en","body-en","title-ar","body-ar"];
const categoryInputs = ["slug","category-en","description-en","category-ar","description-ar"];

function message(text, error=false) {
  $("message").textContent = text;
  $("message").classList.toggle("error",error);
}
function setEnabled(enabled) {
  state.ready = enabled;
  $("new-item").disabled = !enabled;
  $("save").disabled = !enabled;
  $("cancel").disabled = !enabled;
}
function translations(value) {
  if (!value || typeof value !== "object" || Array.isArray(value)) return {en:{},ar:{}};
  return {en:value.en && typeof value.en==="object" ? value.en : {}, ar:value.ar && typeof value.ar==="object" ? value.ar : {}};
}
function labelOf(row, kind) {
  const t=translations(row.translations);
  return kind==="articles" ? (t.en.title || t.ar.title || row.slug) : (t.en.name || t.ar.name || row.slug);
}
function clearForm() {
  $("content-form").reset();
  $("record-id").value="";
  state.selected=null;
  $("record-state").textContent="NEW DRAFT";
  $("editor-title").textContent=state.kind==="articles"?"New article · مقال جديد":"New category · تصنيف جديد";
  message("");
}
function setFormEnabled(enabled) {
  const ids=state.kind==="articles"?articleInputs:categoryInputs;
  ids.forEach(id=>$(id).disabled=!enabled);
  $("category").disabled=!enabled || state.kind!=="articles";
  $("title-en").required=enabled && state.kind==="articles";
  $("body-en").required=enabled && state.kind==="articles";
  $("title-ar").required=enabled && state.kind==="articles";
  $("body-ar").required=enabled && state.kind==="articles";
  $("save").disabled=!enabled;
  $("cancel").disabled=!enabled;
}
function fillCategoryOptions() {
  const select=$("category");
  select.replaceChildren(new Option("Uncategorised · بدون تصنيف",""));
  state.categories.forEach(row=>select.add(new Option(labelOf(row,"categories"),row.id)));
}
function renderList() {
  const query=$("search").value.trim().toLowerCase();
  const rows=(state.kind==="articles"?state.articles:state.categories)
    .filter(row=>(row.slug+" "+labelOf(row,state.kind)).toLowerCase().includes(query));
  $("record-count").textContent=String(rows.length);
  $("records-list").replaceChildren();
  if(!rows.length){const p=document.createElement("p");p.className="muted";p.textContent="No records found. · لا توجد سجلات."; $("records-list").append(p);return;}
  rows.forEach(row=>{
    const b=document.createElement("button");b.type="button";b.className="record"+(state.selected===row.id?" selected":"");
    const strong=document.createElement("strong");strong.textContent=labelOf(row,state.kind);
    const small=document.createElement("small");small.textContent=row.slug+" · "+(state.kind==="articles"?(row.status||"draft"):(row.is_published?"published":"unpublished"));
    b.append(strong,small);b.addEventListener("click",()=>selectRecord(row));$("records-list").append(b);
  });
}
function selectRecord(row) {
  state.selected=row.id;
  $("record-id").value=row.id;
  $("slug").value=row.slug||"";
  const t=translations(row.translations);
  if(state.kind==="articles"){
    $("category").value=row.category_id||"";
    $("title-en").value=t.en.title||"";
    $("body-en").value=t.en.body||"";
    $("title-ar").value=t.ar.title||"";
    $("body-ar").value=t.ar.body||"";
  } else {
    $("category-en").value=t.en.name||"";
    $("description-en").value=t.en.description||"";
    $("category-ar").value=t.ar.name||"";
    $("description-ar").value=t.ar.description||"";
  }
  $("editor-title").textContent=labelOf(row,state.kind);
  const published = state.kind==="articles" ? row.status==="published" : row.is_published===true;
  $("record-state").textContent=state.kind==="articles"?(row.status||"draft").toUpperCase():(row.is_published?"PUBLISHED":"UNPUBLISHED");
  // Published rows are deliberately immutable in this first editor. Editing them
  // would change data visible through the public SELECT policies immediately.
  setFormEnabled(!published);
  renderList();
  if(published){
    message("Published content is locked. Create a new draft for a reviewed replacement; direct edits are disabled. · المحتوى المنشور مقفل. أنشئ مسودة جديدة لمراجعتها؛ التعديل المباشر معطل.",true);
  } else {
    message("");
  }
}
function setKind(kind) {
  state.kind=kind;state.selected=null;
  const articles=kind==="articles";
  $("articles-tab").classList.toggle("active",articles);
  $("categories-tab").classList.toggle("active",!articles);
  $("articles-tab").setAttribute("aria-pressed",String(articles));
  $("categories-tab").setAttribute("aria-pressed",String(!articles));
  $("list-title").textContent=articles?"Articles · المقالات":"Categories · التصنيفات";
  $("editor-title").textContent=articles?"Select an article":"Select a category";
  $("new-item").textContent=articles?"New article · مقال جديد":"New category · تصنيف جديد";
  $("article-fields").hidden=!articles;$("category-fields").hidden=articles;
  $("category").disabled=!articles;
  setFormEnabled(false);clearForm();renderList();
}
async function loadRecords() {
  $("session-status").textContent="Verifying owner role and AAL2 session…";
  const user=await requireOwnerAal2(client);state.user=user;
  $("session-status").textContent="Secure owner session confirmed · تم تأكيد جلسة المالك الآمنة.";
  const [cats,arts]=await Promise.all([
    client.from("knowledge_categories").select("id,slug,translations,is_published,sort_order,created_at,updated_at").order("sort_order").limit(1000),
    client.from("knowledge_articles").select("id,slug,translations,status,category_id,published_at,created_at,updated_at").order("updated_at",{ascending:false}).limit(1000)
  ]);
  if(cats.error)throw cats.error;if(arts.error)throw arts.error;
  state.categories=cats.data||[];state.articles=arts.data||[];
  fillCategoryOptions();renderList();setEnabled(true);$("record-state").textContent="SELECT A RECORD";
}
function validSlug(value){return /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(value);}
async function saveRecord(event) {
  event.preventDefault();message("");
  if(!state.ready)return;
  const slug=$("slug").value.trim();
  if(!validSlug(slug)){message("Use a lowercase URL slug with hyphens only. · استخدم رابطًا مختصرًا بحروف إنجليزية صغيرة وشرطات فقط.",true);return;}
  try{
    const user=await requireOwnerAal2(client);
    $("save").disabled=true;
    if(state.kind==="articles"){
      const en={title:$("title-en").value.trim(),body:$("body-en").value.trim()};
      const ar={title:$("title-ar").value.trim(),body:$("body-ar").value.trim()};
      if(!en.title||!en.body||!ar.title||!ar.body)throw new Error("Complete both English and Arabic title and body fields.");
      const existing=state.selected ? state.articles.find(row=>row.id===state.selected) : null;
      const prior=translations(existing?.translations);
      const payload={slug,category_id:$("category").value||null,translations:{
        ...existing?.translations,
        en:{...prior.en,...en},
        ar:{...prior.ar,...ar}
      },updated_by:user.id};
      if(state.selected){
        const {error}=await client.from("knowledge_articles").update(payload).eq("id",state.selected);if(error)throw error;
      }else{
        const {error}=await client.from("knowledge_articles").insert({...payload,status:"draft",created_by:user.id});if(error)throw error;
      }
    }else{
      const en={name:$("category-en").value.trim(),description:$("description-en").value.trim()};
      const ar={name:$("category-ar").value.trim(),description:$("description-ar").value.trim()};
      if(!en.name||!ar.name)throw new Error("Enter the category name in both English and Arabic.");
      const existing=state.selected ? state.categories.find(row=>row.id===state.selected) : null;
      const prior=translations(existing?.translations);
      const payload={slug,translations:{
        ...existing?.translations,
        en:{...prior.en,...en},
        ar:{...prior.ar,...ar}
      },updated_by:user.id};
      if(state.selected){const {error}=await client.from("knowledge_categories").update(payload).eq("id",state.selected);if(error)throw error;}
      else{const {error}=await client.from("knowledge_categories").insert({...payload,is_published:false,created_by:user.id});if(error)throw error;}
    }
    await loadRecords();clearForm();setFormEnabled(false);
    message("Saved securely. New records remain unpublished drafts. · تم الحفظ بأمان. تظل السجلات الجديدة مسودات غير منشورة.");
  }catch(error){message(error?.message||"Save failed.",true);}
  finally{$("save").disabled=!state.ready||!state.selected&&!$("slug").value;}
}
$("articles-tab").addEventListener("click",()=>setKind("articles"));
$("categories-tab").addEventListener("click",()=>setKind("categories"));
$("new-item").addEventListener("click",()=>{clearForm();setFormEnabled(true);$("slug").focus();});
$("cancel").addEventListener("click",()=>{clearForm();setFormEnabled(false);});
$("search").addEventListener("input",renderList);
$("content-form").addEventListener("submit",saveRecord);
$("signout").addEventListener("click",async()=>{await client.auth.signOut();location.assign("./login.html");});
try{await loadRecords();setKind("articles");setFormEnabled(false);}
catch(error){$("session-status").textContent=error?.message||"Owner verification failed.";message("Access blocked. No content was loaded or changed. · تم حظر الوصول ولم يتم تحميل المحتوى أو تغييره.",true);setEnabled(false);}
