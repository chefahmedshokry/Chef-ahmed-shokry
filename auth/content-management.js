import { getClient, requireOwnerAal2, loadTable, collectDiagnostics, renderGuardFailure, signOutOwner, PRODUCTION_ORIGIN } from "./shared.js";

const client = getClient();
const $ = id => document.getElementById(id);
// `load[kind].status` is the single source of truth for what the list may show:
// loading | ok | error (query failed) | blocked (owner/session guard failed). Only "ok" can mean "empty".
const state = { user:null, kind:"articles", articles:[], categories:[], selected:null, ready:false,
  load:{ articles:{status:"loading"}, categories:{status:"loading"} } };
const TABLES = {
  categories:{ table:"knowledge_categories", columns:"id,slug,translations,is_published,sort_order,created_at,updated_at", order:[{column:"sort_order"}], limit:1000 },
  articles:{ table:"knowledge_articles", columns:"id,slug,translations,status,category_id,published_at,created_at,updated_at", order:[{column:"updated_at",ascending:false}], limit:1000 }
};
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
function notice(text, className) {
  const p=document.createElement("p");p.className=className;p.textContent=text;
  if(className==="alert")p.setAttribute("role","alert");
  return p;
}
function renderList() {
  const list=$("records-list"),load=state.load[state.kind],noun=state.kind==="articles"?"articles":"categories";
  list.replaceChildren();
  list.dataset.load=load.status;$("record-count").dataset.load=load.status;
  // A list that was not successfully loaded never shows a number or "No records found".
  if(load.status==="loading"){$("record-count").textContent="—";list.append(notice("Loading records… · جارٍ تحميل السجلات…","muted"));return;}
  if(load.status==="blocked"){$("record-count").textContent="—";list.append(notice(`Not loaded: owner access is blocked [${load.reason?.code||"BLOCKED"}]. This is NOT an empty list; see the status above. · لم يتم التحميل: الوصول محظور. هذه ليست قائمة فارغة.`,"alert"));return;}
  if(load.status==="error"){
    $("record-count").textContent="—";
    list.append(notice(`Could not load ${noun} [${load.error.code}]: ${load.error.message}${load.error.hint?" — "+load.error.hint:""} · تعذر تحميل السجلات. هذه ليست قائمة فارغة.`,"alert"));
    return;
  }
  const all=state.kind==="articles"?state.articles:state.categories;
  const query=$("search").value.trim().toLowerCase();
  const rows=all.filter(row=>(row.slug+" "+labelOf(row,state.kind)).toLowerCase().includes(query));
  $("record-count").textContent=String(rows.length);
  if(!rows.length){
    list.append(notice(all.length
      ? "No records match your search. · لا توجد نتائج مطابقة."
      : `Query succeeded: 0 ${noun} in this table. The table is empty, or its rows are hidden from this account by row-level security. · نجح الاستعلام: لا توجد سجلات. الجدول فارغ أو أن صلاحيات الصفوف تخفيها عن هذا الحساب.`,"muted"));
    return;
  }
  if(load.truncated)list.append(notice("Showing the first 1000 records only. · عرض أول 1000 سجل فقط.","muted"));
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
async function showDiagnostics(open) {
  try {
    const d=await collectDiagnostics(client,{productionOrigin:PRODUCTION_ORIGIN});
    const lines=[
      `Checked at: ${d.checkedAt}`,
      `Page origin: ${d.origin}${d.onProductionOrigin===false?"  (NOT the production origin "+d.productionOrigin+" — sessions are stored per origin)":""}`,
      `Browser storage: ${d.localStorage}`,
      `Stored session keys (names only): ${Array.isArray(d.storedSessionKeys)?(d.storedSessionKeys.join(", ")||"none"):d.storedSessionKeys}`,
      `Session: ${d.session}${typeof d.sessionExpiresInMinutes==="number"?` (access token renews in ~${d.sessionExpiresInMinutes} min)`:""}`,
      `Assurance level: ${d.assurance?`${d.assurance.current} (next: ${d.assurance.next})`:"unknown"}`,
      `Owner guard: ${state.blocked?`BLOCKED [${state.blocked.code}]`:state.user?"passed":"not run"}`
    ];
    for(const kind of ["articles","categories"]){
      const l=state.load[kind];
      lines.push(`${kind}: ${l.status==="ok"?`query OK, ${(kind==="articles"?state.articles:state.categories).length} row(s) visible`:l.status==="error"?`QUERY FAILED [${l.error.code}] ${l.error.message}`:l.status}`);
    }
    $("diag-body").textContent=lines.join("\n");
    if(open)$("diagnostics").open=true;
  } catch { $("diag-body").textContent="Diagnostics could not be collected."; }
}
function blockAccess(error) {
  const info=renderGuardFailure($("session-status"),error);
  state.blocked=info;state.user=null;
  state.load.articles={status:"blocked",reason:info};state.load.categories={status:"blocked",reason:info};
  setEnabled(false);setFormEnabled(false);
  $("retry").hidden=!info.retryable;
  $("record-state").textContent="ACCESS BLOCKED";
  message("Access blocked. No content was loaded or changed. · تم حظر الوصول ولم يتم تحميل المحتوى أو تغييره.",true);
  renderList();
  return showDiagnostics(true);
}
function sessionEnded() {
  // Fired by the auth listener when the session ends while the editor is open (sign-out here or elsewhere).
  if(!state.ready)return;
  blockAccess({code:"SESSION_REJECTED",message:"Signed out."});
}
async function loadRecords() {
  setEnabled(false);state.blocked=null;$("retry").hidden=true;
  state.load.articles={status:"loading"};state.load.categories={status:"loading"};
  renderList();
  $("session-status").textContent="Verifying owner role and AAL2 session…";
  let user;
  try { user=await requireOwnerAal2(client); }
  catch(error){ await blockAccess(error); return false; }
  state.user=user;
  $("session-status").textContent="Secure owner session confirmed · تم تأكيد جلسة المالك الآمنة.";
  const [cats,arts]=await Promise.all([loadTable(client,TABLES.categories),loadTable(client,TABLES.articles)]);
  state.categories=cats.ok?cats.rows:[];state.articles=arts.ok?arts.rows:[];
  state.load.categories=cats.ok?{status:"ok",truncated:cats.truncated}:{status:"error",error:cats.error};
  state.load.articles=arts.ok?{status:"ok",truncated:arts.truncated}:{status:"error",error:arts.error};
  const allOk=cats.ok&&arts.ok;
  fillCategoryOptions();renderList();setEnabled(allOk);
  $("record-state").textContent=allOk?"SELECT A RECORD":"LOAD ERROR";
  $("retry").hidden=allOk;
  if(!allOk){
    const failed=[cats,arts].filter(r=>!r.ok).map(r=>`${r.table} [${r.error.code}] ${r.error.message}`).join(" | ");
    message(`Database read failed: ${failed}. Editing is disabled until the data loads. · فشلت قراءة قاعدة البيانات. تم تعطيل التحرير حتى يتم تحميل البيانات.`,true);
  }
  await showDiagnostics(!allOk);
  return allOk;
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
    const refreshed=await loadRecords();clearForm();setFormEnabled(false);
    if(refreshed)message("Saved securely. New records remain unpublished drafts. · تم الحفظ بأمان. تظل السجلات الجديدة مسودات غير منشورة.");
    else message("Saved, but the list could not be refreshed. See the status above. · تم الحفظ لكن تعذر تحديث القائمة.",true);
  }catch(error){message(error?.message||"Save failed.",true);}
  finally{$("save").disabled=!state.ready||!state.selected&&!$("slug").value;}
}
$("articles-tab").addEventListener("click",()=>setKind("articles"));
$("categories-tab").addEventListener("click",()=>setKind("categories"));
$("new-item").addEventListener("click",()=>{clearForm();setFormEnabled(true);$("slug").focus();});
$("cancel").addEventListener("click",()=>{clearForm();setFormEnabled(false);});
$("search").addEventListener("input",renderList);
$("content-form").addEventListener("submit",saveRecord);
$("signout").addEventListener("click",()=>signOutOwner(client));
$("retry").addEventListener("click",async()=>{await loadRecords();setFormEnabled(false);});
// DOM-only handler: auth methods must not be awaited inside the listener.
client.auth.onAuthStateChange(event=>{if(event==="SIGNED_OUT")setTimeout(sessionEnded,0);});
setKind("articles");
await loadRecords();
setFormEnabled(false);
