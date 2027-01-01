// Central HACCP records. Every rule is enforced by the database (supabase/migrations/20261230*);
// this page only collects input, queues new entries while offline and shows what the server says.
import { getClient } from './auth/shared.js';

const $ = id => document.getElementById(id);

// page direction and title follow ?lang=; the labels themselves are shown in both languages
let lang = new URLSearchParams(location.search).get('lang') === 'ar' ? 'ar' : 'en';
function language() {
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === 'ar' ? 'rtl' : 'ltr';
  document.title = lang === 'ar' ? 'سجلات الهاسب المركزية | الشيف أحمد شكري' : 'HACCP Central Records | Chef Ahmed Shokry';
  $('lang').textContent = lang === 'ar' ? 'English' : 'العربية';
}
language();
$('lang').onclick = () => { lang = lang === 'ar' ? 'en' : 'ar'; language(); };
const FIELDS = ['time', 'station', 'shift', 'service', 'area', 'item', 'supplier', 'lot', 'origin', 'equipment', 'ccp', 'method',
  'sample', 'reading', 'unit', 'limit', 'result', 'disposition', 'parameter', 'checkTime', 'start', 'end', 'instrument', 'calDue',
  'qty', 'qtyRecovered', 'reference', 'hold', 'actionDue', 'effectiveness', 'chemical', 'concentration', 'contact', 'recipe',
  'allergen', 'ticket', 'delivery', 'expiry', 'prepared', 'discard', 'transport', 'lab', 'action', 'root', 'prevent', 'follow',
  'evidence', 'notes', 'lateReason'];
const LABELS = { time: 'Time · الوقت', station: 'Station · المحطة', result: 'Result · النتيجة', unit: 'Unit · الوحدة',
  reading: 'Reading · القراءة', disposition: 'Disposition · التصرف', action: 'Action · الإجراء', notes: 'Notes · ملاحظات',
  item: 'Item · الصنف', lateReason: 'Late-entry reason · سبب التأخير', lot: 'Lot · التشغيلة', qty: 'Quantity · الكمية', qtyRecovered: 'Quantity recovered · الكمية المستردة', reference: 'Record reference · رقم السجل المرجعي', checkTime: 'Measured at · وقت القياس', parameter: 'Parameter · المعيار' };
const CHOICES = { result: ['Compliant', 'Deviation', 'Observation'], unit: ['C', 'F'],
  shift: ['AM', 'PM', 'Night', 'Event'], disposition: ['Released', 'Held', 'Reworked', 'Discarded', 'Returned', 'Pending QA', 'Not applicable'] };
const el = (tag, text, parent) => { const n = document.createElement(tag); if (text !== undefined) n.textContent = text; if (parent) parent.append(n); return n; };
const say = text => { $('status').textContent = text; };

let shown = 200, client, user, outlets = [], amending = null, resending = null, sending = false, again = false;
const LAST_USER = 'chefAhmed.haccpCentral.lastUser';
const session = async () => { try { return (await client.auth.getSession()).data?.session || null; } catch { return null; } };

// ---------- durable outbox (IndexedDB): an entry leaves only after the server confirms it
const db = () => new Promise((resolve, reject) => {
  const open = indexedDB.open('chefAhmed.haccpCentral', 1);
  open.onupgradeneeded = () => open.result.createObjectStore('outbox', { keyPath: 'clientId' });
  open.onsuccess = () => resolve(open.result);
  open.onerror = () => reject(open.error);
});
async function tx(mode, work) {
  const base = await db();
  return new Promise((resolve, reject) => {
    const t = base.transaction('outbox', mode), request = work(t.objectStore('outbox'));
    t.oncomplete = () => { base.close(); resolve(request.result); };
    t.onerror = t.onabort = () => { base.close(); reject(t.error); };
  });
}
// userId null = typed while this account was not confirmed as signed in; someone must claim it explicitly
const queued = async () => (await tx('readonly', s => s.getAll())).filter(e => e.userId === user.id || e.userId === null);
const stored = id => tx('readonly', s => s.get(id));
const put = entry => tx('readwrite', s => s.put(entry));
const drop = id => tx('readwrite', s => s.delete(id));

// A request that never reached the server is retried; an answer from the server is final until the user acts.
const offline = response => !navigator.onLine || !response.error.code || /fetch|network/i.test(response.error.message || '')
  || [401, 408, 429].includes(response.status) || response.status >= 500 || /^(5|08|40|PGRST[03])/.test(response.error.code);

async function send() {
  if (sending) { again = true; return; }
  sending = true;
  let sent = 0, waiting = 0, refused = 0, unclaimed = 0;
  try {
    // never send without this user's live session: the server would refuse an anonymous call
    const live = await session();
    if (live && live.user.id !== user.id) return location.reload();   // someone else signed in in another tab
    if (!live) {
      $('signin').hidden = false;
      await showOutbox();
      return say('Sign in to send the waiting entries · سجّل الدخول لإرسال الإدخالات المنتظرة');
    }
    $('signin').hidden = true;
    for (const { clientId } of await queued()) {
      const entry = await stored(clientId);        // it may have been discarded or edited meanwhile
      if (!entry) continue;
      if (entry.userId === null) { unclaimed++; continue; }
      if (entry.refused) { refused++; continue; }
      let response;
      try { response = await client.rpc('create_record', { ...entry.args, p_actor: entry.userId }); } catch (error) { response = { error }; }
      if (!response.error) { await drop(entry.clientId); sent++; }
      else if (offline(response) || response.error.code === 'PT401' || (response.error.code === '42501' && !await session())) waiting++;
      else if (await stored(clientId)) { entry.refused = response.error.message; await put(entry); refused++; }
    }
  } finally { sending = false; }
  await showOutbox();
  say(`Sent ${sent} · waiting ${waiting} · refused ${refused} · unclaimed ${unclaimed} — أُرسل ${sent} · ينتظر ${waiting} · رُفض ${refused} · بلا صاحب ${unclaimed}`);
  if (sent) await showRecords();
  if (again) { again = false; await send(); }
}

async function showOutbox() {
  const box = $('outbox'); box.textContent = '';
  const live = await session(), signedIn = !!live && live.user.id === user.id;
  for (const entry of await queued()) {
    // without this account's session the content stays hidden: the device may be shared
    const unclaimed = entry.userId === null;
    const card = el('article', `${entry.args.p_type} · ${entry.args.p_date}\n${signedIn ? JSON.stringify(entry.args.p_data) + '\n' : ''}` +
      (unclaimed ? 'Not attributed to anyone yet · لم يُنسب لأحد بعد'
        : entry.refused ? 'Refused by the server · رفضه الخادم: ' + entry.refused : 'Waiting for a connection · بانتظار الاتصال'), box);
    if (!signedIn) continue;
    const discard = () => el('button', 'Discard · احذف', card).onclick = async () => { if (confirm('Discard this unsent entry? · حذف هذا الإدخال غير المرسل؟')) { await drop(entry.clientId); await showOutbox(); } };
    if (unclaimed) {
      el('button', 'I typed this: send it as me · أنا كتبته: أرسله باسمي', card).onclick = async () => {
        if (!confirm(`Send this entry as ${live.user.email || live.user.id}? · إرسال هذا الإدخال باسمك؟`)) return;
        const current = await stored(entry.clientId);
        if (!current || current.userId !== null) return showOutbox();
        current.userId = user.id; current.args.p_data.captured = 'signed-out';
        await put(current); await showOutbox(); await send();
      };
    } else if (entry.refused) {
      card.className = 'bad';
      el('button', 'Edit and resend · عدّل وأعد الإرسال', card).onclick = () => {
        reset(); resending = entry.clientId; fill(entry.args); $('cancel').hidden = false;
      };
    }
    discard();
  }
}

function fill(args) {
  $('outlet').value = args.p_outlet; $('type').value = args.p_type; $('date').value = args.p_date;
  for (const key of FIELDS) $('f_' + key).value = args.p_data[key] || '';
  $('form').scrollIntoView();
}

function today() { const d = new Date(); return new Date(d - d.getTimezoneOffset() * 60000).toISOString().slice(0, 10); }
function reset() {
  amending = null; resending = null; $('form').reset(); $('date').value = today(); $('cancel').hidden = true;
  $('formTitle').textContent = 'New record · سجل جديد';
  for (const id of ['outlet', 'type', 'date']) $(id).disabled = false;
}

async function save(event) {
  event.preventDefault();
  const data = { date: $('date').value };
  for (const key of FIELDS) { const value = $('f_' + key).value.trim(); if (value) data[key] = value; }
  const outlet = outlets.find(o => o.id === $('outlet').value);
  if (!outlet) return say('Choose an outlet · اختر المنفذ');
  if (amending) {
    // corrections need the current version, so they are never queued
    const reason = prompt('Reason for the correction · سبب التعديل');
    if (!reason) return;
    let response;
    try { response = await client.rpc('amend_record', { p_actor: user.id, p_id: amending.id, p_expected_version: amending.current_version, p_data: data, p_reason: reason }); }
    catch (error) { response = { error }; }
    if (response.error) return say('Not saved; your text is still in the form · لم يُحفظ؛ النص ما زال في النموذج: ' + response.error.message);
    reset(); say('Correction saved · حُفظ التعديل'); return showRecords();
  }
  if (resending && sending) return say('Sending is in progress; try again in a moment · الإرسال جارٍ، أعد المحاولة بعد لحظة');
  const clientId = resending || crypto.randomUUID();
  const earlier = resending && await stored(resending);
  if (earlier && earlier.args.p_data.captured) data.captured = earlier.args.p_data.captured;
  const entry = { clientId, userId: null, args: { p_property: outlet.property_id, p_outlet: outlet.id, p_type: $('type').value,
    p_date: data.date, p_data: data, p_client_id: clientId, p_amends: null } };
  // stored before anything that can be slow: a reload while the session is being checked loses nothing
  await put(entry);
  reset();
  // attribute it only if this page's account is confirmed quickly; a token refresh can take many seconds
  const live = await Promise.race([session(), new Promise(done => setTimeout(done, 1500, null))]);
  if (entry.userId === null && live && live.user.id === user.id) { entry.userId = user.id; await put(entry); }
  await showOutbox(); send().catch(error => say('Not sent · لم يُرسل: ' + error.message));
}

async function call(name, args) {
  let response;
  try { response = await client.rpc(name, { ...args, p_actor: user.id }); } catch (error) { response = { error }; }
  say(response.error ? 'Refused · رُفض: ' + response.error.message : 'Done · تم');
  if (!response.error || response.error.code === 'PT409') await showRecords(response.error ? $('status').textContent : '');
}

// The server returns at most a page per request, so read page by page until enough or nothing is left.
async function pages(query, wanted) {
  const data = [];
  while (data.length < wanted) {
    const page = await query().range(data.length, data.length + 199);
    if (page.error) return page;
    data.push(...page.data);
    if (page.data.length < 200) break;
  }
  return { data };
}

async function showRecords(keepStatus) {
  const [records, actions] = await Promise.all([
    pages(() => {
      const query = client.from('haccp_records').select('*');
      return ($('filter').value ? query.eq('status', $('filter').value) : query).order('created_at', { ascending: false });
    }, shown),
    pages(() => client.from('corrective_actions').select('*').order('created_at', { ascending: false }), Infinity)]);
  if (actions.error) return say('Could not load corrective actions · تعذر تحميل الإجراءات: ' + actions.error.message);
  if (records.error) return say('Could not load records · تعذر تحميل السجلات: ' + records.error.message);
  const box = $('records'); box.textContent = '';
  for (const r of records.data) {
    const card = el('article', `${r.record_no} · v${r.current_version} · ${r.status}${r.is_deviation ? ' · DEVIATION انحراف' : ''}` +
      `${r.superseded_by ? ' · superseded' : ''}\n${r.record_type} · ${r.record_date}\nrecorded by ${r.data.by} [${String(r.created_by).slice(0, 8)}]\n` +
      Object.entries(r.data).map(([k, v]) => `${k}: ${v}`).join('\n') + (r.voided_reason ? `\nvoided: ${r.voided_reason}` : ''), box);
    card.dataset.id = r.id;
    const button = (label, action) => { el('button', label, card).onclick = action; };
    const ask = (question, then) => () => { const answer = prompt(question); if (answer) then(answer); };
    button('History · السجل', () => history(r, card).catch(error => say('Could not load history · تعذر تحميل السجل: ' + error.message)));
    if (r.status !== 'voided' && !r.superseded_by) {
      button('Correct · تعديل', () => {
        amending = r; fill({ p_outlet: r.outlet_id, p_type: r.record_type, p_date: r.record_date, p_data: r.data });
        for (const id of ['outlet', 'type', 'date']) $(id).disabled = true;
        $('formTitle').textContent = `Correcting ${r.record_no} v${r.current_version} · تعديل`; $('cancel').hidden = false;
      });
      if (r.status === 'submitted') {
        button('Approve · اعتماد', () => confirm(`Approve ${r.record_no} version ${r.current_version}?`) &&
          call('review_record', { p_id: r.id, p_expected_version: r.current_version, p_decision: 'approved', p_comment: '' }));
        button('Reject · رفض', ask('Reason · السبب', why => call('review_record', { p_id: r.id, p_expected_version: r.current_version, p_decision: 'rejected', p_comment: why })));
      }
      button('Void · إلغاء', ask('Reason · السبب', why => call('void_record', { p_id: r.id, p_expected_version: r.current_version, p_reason: why })));
      if (r.is_deviation) button('Open corrective action · إجراء تصحيحي', () => {
        const description = prompt('Action required · الإجراء المطلوب'), owner = description && prompt('Owner user id · معرّف المسؤول', user.id),
          due = owner && prompt('Due (YYYY-MM-DD) · الموعد');
        const when = due && new Date(due + 'T23:59:00');
        if (when && !Number.isNaN(when.getTime())) call('create_corrective_action', { p_record: r.id, p_description: description, p_owner: owner, p_due: when.toISOString() });
      });
    }
    for (const c of (actions.data || []).filter(a => a.record_id === r.id)) {
      const line = el('div', `↳ ${c.status}: ${c.description}${c.root_cause ? ' · root: ' + c.root_cause : ''}${c.effectiveness_check ? ' · check: ' + c.effectiveness_check : ''}`, card);
      const next = { open: ['in_progress'], in_progress: ['verified'], verified: ['closed', 'in_progress'] }[c.status] || [];
      for (const to of next) el('button', '→ ' + to, line).onclick = ask('Note (5+ characters) · ملاحظة',
        note => call('advance_corrective_action', { p_id: c.id, p_expected: c.status, p_to: to, p_note: note }));
    }
  }
  if (!records.data.length) el('p', 'No records · لا توجد سجلات', box);
  $('older').hidden = records.data.length < shown;
  if (keepStatus) say(keepStatus);
}

// every version and every review, with who and why
async function history(r, card) {
  const [versions, reviews] = await Promise.all([
    client.from('haccp_record_versions').select('*').eq('record_id', r.id).order('version', { ascending: true }),
    client.from('record_reviews').select('*').eq('record_id', r.id).order('reviewed_at', { ascending: true })]);
  if (versions.error || reviews.error) throw new Error((versions.error || reviews.error).message);
  card.querySelector('.history')?.remove();
  const box = el('div', undefined, card); box.className = 'history';
  for (const v of versions.data) el('div', `v${v.version} · ${v.changed_at || ''} · [${String(v.changed_by).slice(0, 8)}] · ${v.reason}\n` +
    Object.entries(v.data).map(([k, x]) => `${k}: ${x}`).join('; '), box);
  for (const v of reviews.data) el('div', `${v.decision} v${v.version} · ${v.reviewed_at || ''} · ${v.reviewer_role || ''} [${String(v.reviewer).slice(0, 8)}] ${v.comment || ''}`, box);
}

// M1: limits are approved and lots are traced here; the database decides who may
async function approveLimit(event) {
  event.preventDefault();
  const outlet = outlets.find(o => o.id === $('outlet').value), number = id => $(id).value === '' ? null : Number($(id).value);
  const { error } = await client.rpc('set_critical_limit', { p_actor: user.id, p_property: outlet.property_id, p_outlet: $('limitAll').checked ? null : outlet.id,
    p_type: $('type').value, p_parameter: $('limitParameter').value, p_unit: $('limitUnit').value, p_min: number('limitMin'), p_max: number('limitMax'), p_source: $('limitSource').value });
  say(error ? 'Refused · رُفض: ' + error.message : 'Limit approved · اعتُمد الحد');
  if (!error) $('limitForm').reset();
}
async function trace() {
  const outlet = outlets.find(o => o.id === $('outlet').value);
  const { data, error } = await client.rpc('trace_lot', { p_property: outlet.property_id, p_lot: $('traceLot').value });
  const box = $('traceResult'); box.textContent = '';
  if (error) return say('Refused · رُفض: ' + error.message);
  for (const r of data) el('article', `${r.record_no} · ${r.record_date} · ${r.record_type} · ${r.status}\n${r.data.item || ''} · ${r.data.disposition || ''}`, box);
  if (!data.length) el('p', 'No record names this lot · لا سجل بهذه التشغيلة', box);
}

async function master() {
  const cacheKey = 'chefAhmed.haccpCentral.master.' + user.id;
  const [o, t] = await Promise.all([
    client.from('outlets').select('id,name,property_id').eq('active', true).order('name'),
    client.from('record_types').select('code,label_en,label_ar').eq('active', true).order('label_en')]).catch(() => [{ error: true }, {}]);
  if (!o.error && !t.error) { localStorage.setItem(cacheKey, JSON.stringify({ o: o.data, t: t.data })); return { o: o.data, t: t.data }; }
  return JSON.parse(localStorage.getItem(cacheKey) || 'null');
}

async function start() {
  navigator.storage?.persist?.().catch(() => {});   // ask the browser not to evict the queue
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('haccp-sw.js').catch(() => {});
  client = getClient();
  user = (await session())?.user;
  if (user) localStorage.setItem(LAST_USER, JSON.stringify({ id: user.id, at: Date.now() }));
  else {
    // keep accepting entries for the person who was signed in here within the last day; sending needs a sign-in
    const last = JSON.parse(localStorage.getItem(LAST_USER) || 'null');
    if (last) {           // entries made now have no owner, so an old sign-in is not a risk
      user = { id: last.id }; $('signin').hidden = false;
      el('p', 'Not signed in. Entries are kept on this device without an owner; after sign-in the person who typed each one must claim it. · غير مسجل الدخول: تُحفظ الإدخالات على الجهاز بلا صاحب، وبعد الدخول يجب أن يؤكد كاتبها أنها له.', $('signin'));
    }
  }
  if (!user) { $('signin').hidden = false; return say('Sign in first · سجّل الدخول أولًا'); }
  for (const key of FIELDS) {
    const label = el('label', LABELS[key] || key, $('fields'));
    const input = document.createElement(CHOICES[key] ? 'select' : ['action', 'notes', 'root', 'prevent'].includes(key) ? 'textarea' : 'input');
    input.id = 'f_' + key; label.append(input);
    if (CHOICES[key]) for (const value of ['', ...CHOICES[key]]) el('option', value || '— choose · اختر —', input).value = value;
    else input.maxLength = ['action', 'notes', 'root', 'prevent'].includes(key) ? 1200 : 200;
    if (key === 'time' || key === 'checkTime') input.type = 'time';
  }
  $('f_station').required = true; $('f_result').required = true;
  const lists = await master();
  if (!lists) return say('Connect once to download the outlets and record types · اتصل مرة واحدة لتنزيل القوائم');
  outlets = lists.o;
  for (const o of outlets) el('option', o.name, $('outlet')).value = o.id;
  for (const t of lists.t) el('option', `${t.label_en} · ${t.label_ar}`, $('type')).value = t.code;
  reset();
  const submit = $('form').querySelector('[type=submit]');
  let saving = false;
  $('form').addEventListener('submit', event => {
    event.preventDefault();
    if (saving) return;                 // a second tap must not create a second entry
    saving = true; submit.disabled = true;
    const done = () => { saving = false; submit.disabled = false; };
    save(event).catch(error => say('Not saved · لم يُحفظ: ' + error.message)).finally(done);
  });
  $('cancel').onclick = reset;
  $('send').onclick = async () => { for (const e of await queued()) if (e.refused) { delete e.refused; await put(e); } await send(); };
  $('reload').onclick = () => showRecords();
  $('filter').onchange = () => showRecords();
  $('older').onclick = () => { shown += 200; showRecords(); };
  $('print').onclick = () => print();
  $('limitForm').addEventListener('submit', event => approveLimit(event).catch(error => say('Not saved · لم يُحفظ: ' + error.message)));
  $('traceGo').onclick = () => trace().catch(error => say('Could not trace · تعذر التتبع: ' + error.message));
  addEventListener('online', send);
  $('app').hidden = false;
  say('Ready · جاهز');
  await showOutbox();
  if (await session()) await showRecords().catch(() => say('Offline: new entries will be queued · بلا اتصال: ستُحفظ الإدخالات في الطابور'));
  await send();
}
start().catch(error => say('Could not start · تعذر التشغيل: ' + error.message));
