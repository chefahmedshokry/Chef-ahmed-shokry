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
  'evidence', 'notes'];
const LABELS = { time: 'Time · الوقت', station: 'Station · المحطة', result: 'Result · النتيجة', unit: 'Unit · الوحدة',
  reading: 'Reading · القراءة', disposition: 'Disposition · التصرف', action: 'Action · الإجراء', notes: 'Notes · ملاحظات',
  item: 'Item · الصنف', lot: 'Lot · التشغيلة', qty: 'Quantity · الكمية', qtyRecovered: 'Quantity recovered · الكمية المستردة', reference: 'Record reference · رقم السجل المرجعي', checkTime: 'Measured at · وقت القياس', parameter: 'Parameter · المعيار' };
const CHOICES = { result: ['Compliant', 'Deviation', 'Observation'], unit: ['C', 'F'],
  shift: ['AM', 'PM', 'Night', 'Event'], disposition: ['Released', 'Held', 'Reworked', 'Discarded', 'Returned', 'Pending QA', 'Not applicable'] };
const el = (tag, text, parent) => { const n = document.createElement(tag); if (text !== undefined) n.textContent = text; if (parent) parent.append(n); return n; };
const say = text => { $('status').textContent = text; };

let client, user, outlets = [], amending = null, resending = null, sending = false, again = false;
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
      try { response = await client.rpc('create_record', entry.args); } catch (error) { response = { error }; }
      if (!response.error) { await drop(entry.clientId); sent++; }
      else if (offline(response) || (response.error.code === '42501' && !await session())) waiting++;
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
    try { response = await client.rpc('amend_record', { p_id: amending.id, p_expected_version: amending.current_version, p_data: data, p_reason: reason }); }
    catch (error) { response = { error }; }
    if (response.error) return say('Not saved; your text is still in the form · لم يُحفظ؛ النص ما زال في النموذج: ' + response.error.message);
    reset(); say('Correction saved · حُفظ التعديل'); return showRecords();
  }
  const clientId = resending || crypto.randomUUID();
  const earlier = resending && await stored(resending);
  if (earlier && earlier.args.p_data.captured) data.captured = earlier.args.p_data.captured;
  const entry = { clientId, userId: resending ? user.id : null, args: { p_property: outlet.property_id, p_outlet: outlet.id, p_type: $('type').value,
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
  try { response = await client.rpc(name, args); } catch (error) { response = { error }; }
  say(response.error ? 'Refused · رُفض: ' + response.error.message : 'Done · تم');
  if (!response.error || response.error.code === 'PT409') await showRecords(response.error ? $('status').textContent : '');
}

async function showRecords(keepStatus) {
  const [records, actions] = await Promise.all([
    client.from('haccp_records').select('*').order('created_at', { ascending: false }).limit(200),
    client.from('corrective_actions').select('*').order('created_at', { ascending: true }).limit(1000)]);
  if (records.error) return say('Could not load records · تعذر تحميل السجلات: ' + records.error.message);
  const box = $('records'); box.textContent = '';
  for (const r of records.data) {
    const card = el('article', `${r.record_no} · v${r.current_version} · ${r.status}${r.is_deviation ? ' · DEVIATION انحراف' : ''}` +
      `${r.superseded_by ? ' · superseded' : ''}\n${r.record_type} · ${r.record_date}\n` +
      Object.entries(r.data).map(([k, v]) => `${k}: ${v}`).join('\n') + (r.voided_reason ? `\nvoided: ${r.voided_reason}` : ''), box);
    card.dataset.id = r.id;
    const button = (label, action) => { el('button', label, card).onclick = action; };
    const ask = (question, then) => () => { const answer = prompt(question); if (answer) then(answer); };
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
  if (keepStatus) say(keepStatus);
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
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('haccp-sw.js').catch(() => {});
  client = getClient();
  user = (await session())?.user;
  if (user) localStorage.setItem(LAST_USER, JSON.stringify({ id: user.id, at: Date.now() }));
  else {
    // keep accepting entries for the person who was signed in here within the last day; sending needs a sign-in
    const last = JSON.parse(localStorage.getItem(LAST_USER) || 'null');
    if (last && Date.now() - last.at < 864e5) {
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
  addEventListener('online', send);
  $('app').hidden = false;
  say('Ready · جاهز');
  await showOutbox();
  if (await session()) await showRecords().catch(() => say('Offline: new entries will be queued · بلا اتصال: ستُحفظ الإدخالات في الطابور'));
  await send();
}
start().catch(error => say('Could not start · تعذر التشغيل: ' + error.message));
