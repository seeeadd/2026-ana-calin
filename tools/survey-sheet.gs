/*
  Ana Calin, The Exit Plan: sign-ups, the survey answers, exit numbers, VIP review submissions, VIP partner sign-ups and sales, into one Google Sheet.

  Set up once (about 5 minutes):
  1. Make a new Google Sheet, for example "The Exit Plan · survey".
  2. Extensions > Apps Script. Delete what's there, paste this whole file.
  3. Change KEY below to a secret word of your own (letters and numbers, no spaces).
  4. Save, then Deploy > New deployment > type "Web app".
     Execute as: Me. Who has access: Anyone. Deploy, allow access, and copy the "Web app URL" (it ends in /exec).
  5. In Vercel, project 2026-ana-calin > Settings > Environment Variables (Production):
       SURVEY_SHEET_URL = the Web app URL
       SURVEY_SHEET_KEY = the same secret word as KEY
     Then redeploy (a changed variable only reaches the site on the next deployment).

  The tabs "Registrants", "Survey", "Exit numbers", "VIP review", "Partners", "Sales", "Exit Plan Waitlist" and "Summary" make themselves on the first row.
  If you change this script later: Deploy > Manage deployments > edit > Version: New version (the URL stays the same).

  ThriveCart sales (The Exit Lab, Dec 2): the same Web app URL also takes ThriveCart's sale webhook and writes each order
  to the "Exit Lab sales" tab (one row per order, refunds marked on the same row). Steps: assets/offer/THRIVECART-KIT-AND-SHEET.md.
  Set TC_SECRET below to the secret word shown in ThriveCart (Settings > API & Webhooks), never to anything else.
*/
var KEY = 'change-me';
var TC_SECRET = 'paste-the-thrivecart-secret-here';   // ThriveCart > Settings > API & Webhooks > ThriveCart order validation (secret word)

var TABS = {
  survey: {
    name: 'Survey',
    head: ['Time', 'Page', 'First name', 'Email', 'Ref', 'Time zone',
           'Can be there live', 'Subscribers', 'Bought before', 'Work right now', 'Sounds most like them', 'People come to them for', 'Worth it if they'],
    keys: ['q1', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7']
  },
  exit: {
    name: 'Exit numbers',
    head: ['Time', 'Page', 'First name', 'Email', 'Ref', 'Time zone',
           'Goal per month ($)', 'Offer price ($)', 'Buyers per month', 'Buyers per year', 'Paid sub price ($/month)', 'Paid subscribers needed', 'Free readers needed (at 5%)'],
    keys: ['goal_month', 'price', 'buyers_month', 'buyers_year', 'sub_price', 'subs_needed', 'free_needed']
  },
  register: {  // from api/ana-register.js, one row per sign-up (a second sign-up with the same email is marked "yes")
    name: 'Registrants',
    head: ['Time', 'Page', 'First name', 'Email', 'Ref (partner)', 'Time zone', 'Where they are now', 'Signed up before', 'Source', 'Medium', 'Campaign', 'Headline version', 'Kit'],
    keys: ['situation', 'again', 'utm_source', 'utm_medium', 'utm_campaign', 'sticky_variant', 'kit']
  },
  review: {  // from the VIP confirmation's "What would you like me to look at?" form (api/ana-survey.js, kind "review")
    name: 'VIP review',
    head: ['Time', 'Page', 'First name', 'Email they bought with', 'Ref', 'Time zone', 'What they are working on and want help deciding', 'Link', 'OK to show on screen'],
    keys: ['work', 'link', 'show']
  },
  partner: {  // from /partner/ (api/ana-survey.js, kind "partner"): a VIP takes a code; every sign-up and sale with that code has it in "Ref (partner)"
    name: 'Partners',
    head: ['Time', 'Page', 'First name', 'Email they bought with', 'Code', 'Time zone', 'Code', 'Their link'],
    keys: ['code', 'link']
  },
  sale: {  // from api/stripe-webhook.js, one row per payment
    name: 'Sales',
    head: ['Time', 'Product', 'First name', 'Email', 'Ref (partner)', 'Time zone', 'Product', 'Amount', 'Discount', 'Currency', 'Stripe checkout session'],
    keys: ['product', 'amount', 'discount', 'currency', 'session']
  }
};

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(15000);
  try {
    if (e && e.parameter && e.parameter.thrivecart_secret != null) return out(thrivecart(e.parameter));   // ThriveCart posts a form, not JSON
    var b = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    if (b.key !== KEY) return out({ ok: false, error: 'key' });
    var r = b.row || {}, t = TABS[r.kind];
    if (r.kind === 'waitlist') return out(waitlist(r));   // one row per email, updated in place (see below)
    if (r.kind === 'hit') return out(hit(r));             // the Exit Lab page counter (api/ep-hit.js), see below
    if (!t) return out({ ok: false, error: 'kind' });
    var sh = tab(t);
    var vals = [new Date(), r.page, r.first, r.email, r.ref, r.tz].concat(t.keys.map(function (k) { return r[k] == null ? '' : r[k] }));
    vals = vals.map(function (v) { return typeof v === 'string' && /^[=+\-@]/.test(v) ? "'" + v : v });
    sh.appendRow(vals);
    if (r.kind === 'register') markRegistered(r.email);   // a waitlisted person who books a seat gets registered_at filled
    return out({ ok: true });
  } catch (err) {
    return out({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}

// The early-invite waitlist (/waitlist/, api/ana-waitlist.js): ONE row per email. A second sign-up, or the optional
// business question (with the permission to discuss it live), updates that row and keeps the first waitlisted_at.
// early_invite_sent_at is filled by the team when the early invitation goes out; registered_at fills itself when the same
// email registers for the workshop (markRegistered, called from the Registrants rows).
var WL = {
  name: 'Exit Plan Waitlist',
  head: ['first_name', 'email', 'waitlisted_at', 'source', 'business_question', 'permission_to_discuss_live', 'early_invite_sent_at', 'registered_at', 'time_zone', 'kit']
};
function wlSheet() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), sh = ss.getSheetByName(WL.name);
  if (sh) return sh;
  sh = ss.insertSheet(WL.name);
  sh.getRange(1, 1, 1, WL.head.length).setValues([WL.head]).setFontWeight('bold').setBackground('#FFD400');
  sh.setFrozenRows(1);
  ['C:C', 'G:H'].forEach(function (a) { sh.getRange(a).setNumberFormat('yyyy-mm-dd hh:mm') });
  sh.setColumnWidth(2, 240); sh.setColumnWidth(5, 420);
  return sh;
}
function wlFind(sh, email) {
  var n = sh.getLastRow();
  if (n < 2) return 0;
  var col = sh.getRange(2, 2, n - 1, 1).getValues();
  for (var i = 0; i < col.length; i++) if (String(col[i][0]).toLowerCase() === email) return i + 2;
  return 0;
}
function waitlist(r) {
  var email = String(r.email || '').toLowerCase();
  if (!email) return { ok: false, error: 'email' };
  var safe = function (v) { return typeof v === 'string' && /^[=+\-@]/.test(v) ? "'" + v : v };
  var sh = wlSheet(), row = wlFind(sh, email);
  if (!row) {
    sh.appendRow([safe(r.first || ''), email, new Date(), safe(r.source || ''), safe(r.business_question || ''), r.permission || '', '', '', r.tz || '', r.kit || '']);
    return { ok: true, row: 'new' };
  }
  if (r.business_question) { sh.getRange(row, 5).setValue(safe(r.business_question)); sh.getRange(row, 6).setValue(r.permission || 'no') }
  if (r.first && !sh.getRange(row, 1).getValue()) sh.getRange(row, 1).setValue(safe(r.first));
  if (r.source && !sh.getRange(row, 4).getValue()) sh.getRange(row, 4).setValue(safe(r.source));
  if (r.kit) sh.getRange(row, 10).setValue(r.kit);
  return { ok: true, row: 'updated' };
}
function markRegistered(email) {
  email = String(email || '').toLowerCase();
  var sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(WL.name);
  if (!sh || !email) return;
  var row = wlFind(sh, email);
  if (row && !sh.getRange(row, 8).getValue()) sh.getRange(row, 8).setValue(new Date());
}

// ThriveCart's webhook (Settings > API & Webhooks > Webhooks & notifications). It posts a form with the order; we keep
// only The Exit Lab and only the events below. One row per order_id: a retry or a second payment updates that row, so
// nothing is counted twice. "mode" is test or live, so test orders are easy to filter out.
var TC = {
  name: 'Exit Lab sales',
  head: ['order_id', 'first_seen', 'last_event', 'mode', 'first_name', 'last_name', 'email', 'product', 'total', 'currency', 'payments_received', 'refunded', 'affiliate', 'kit_tag']
};
function thrivecart(p) {
  if (p.thrivecart_secret !== TC_SECRET) return { ok: false, error: 'secret' };
  var ev = p.event || '', name = p.base_product_name || '';
  if (!/exit lab/i.test(name)) return { ok: true, ignored: name };   // Ana sells other products on the same account
  if (!/^order\.(success|subscription_payment|refund)$/.test(ev)) return { ok: true, ignored: ev };
  var ss = SpreadsheetApp.getActiveSpreadsheet(), sh = ss.getSheetByName(TC.name);
  if (!sh) {
    sh = ss.insertSheet(TC.name);
    sh.getRange(1, 1, 1, TC.head.length).setValues([TC.head]).setFontWeight('bold').setBackground('#FFD400');
    sh.setFrozenRows(1);
    sh.getRange('B:C').setNumberFormat('yyyy-mm-dd hh:mm');
  }
  var safe = function (v) { v = v == null ? '' : String(v); return /^[=+\-@]/.test(v) ? "'" + v : v };
  var id = String(p.order_id || p.invoice_id || ''), last = sh.getLastRow(), row = 0;
  if (id && last > 1) { var ids = sh.getRange(2, 1, last - 1, 1).getValues(); for (var i = 0; i < ids.length; i++) if (String(ids[i][0]) === id) { row = i + 2; break } }
  var now = new Date(), total = p['order[total_str]'] || p['order[total]'] || '';
  if (!row) {
    sh.appendRow([safe(id), now, ev, safe(p.mode), safe(p['customer[first_name]']), safe(p['customer[last_name]']), safe(p['customer[email]']),
                  safe(name), safe(total), safe(p.currency), ev === 'order.refund' ? 0 : 1, ev === 'order.refund' ? 'yes' : '', safe(p['affiliate[affiliate_id]'] || ''), '']);
  } else {
    sh.getRange(row, 3).setValue(ev);
    if (ev === 'order.subscription_payment') sh.getRange(row, 11).setValue((Number(sh.getRange(row, 11).getValue()) || 0) + 1);
    if (ev === 'order.refund') sh.getRange(row, 12).setValue('yes');
  }
  return { ok: true };
}

// Run once from the editor to check the Exit Lab sales tab (it uses your TC_SECRET). Delete the test row after.
function testThrivecart() {
  Logger.log(JSON.stringify(thrivecart({ thrivecart_secret: TC_SECRET, event: 'order.success', mode: 'test', order_id: 'TEST-1',
    base_product_name: 'The Exit Lab', 'customer[first_name]': 'TEST', 'customer[last_name]': 'delete me', 'customer[email]': 'test-delete-me@example.com',
    'order[total_str]': '850.00', currency: 'USD' })));
}

function doGet() { return out({ ok: true, sheet: 'The Exit Plan survey' }) }

// The Exit Lab page counter (Thea, Dec 10): api/ep-hit.js sends one row per view of /join/ or /program/ and per click to
// the checkout. Nothing personal: page, event, button, where they came from, phone or computer, country.
// "Exit Lab funnel" (made on the first hit) adds it up per day with the sales from "Exit Lab sales" (live orders, not
// refunded). Views and clicks use the New York day; sales use this spreadsheet's own time zone (File > Settings).
var HIT = { name: 'Exit Lab page', head: ['Time', 'Day (New York)', 'Page', 'Event', 'Button', 'Source', 'Medium', 'Device', 'Country'] };
function hit(r) {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), sh = ss.getSheetByName(HIT.name);
  if (!sh) {
    sh = ss.insertSheet(HIT.name);
    sh.getRange(1, 1, 1, HIT.head.length).setValues([HIT.head]).setFontWeight('bold').setBackground('#FFD400');
    sh.setFrozenRows(1);
    sh.getRange('A:A').setNumberFormat('yyyy-mm-dd hh:mm');
    sh.getRange('B:B').setNumberFormat('@');   // kept as text, so the funnel can match it
    funnel(ss);
  }
  var safe = function (v) { v = v == null ? '' : String(v).slice(0, 80); return /^[=+\-@]/.test(v) ? "'" + v : v };
  var ev = r.event === 'click' ? 'click' : 'view';
  sh.appendRow([new Date(), safe(r.day), safe(r.page), ev, safe(r.cta), safe(r.source), safe(r.medium), safe(r.device), safe(r.country)]);
  return { ok: true };
}
function funnel(ss) {
  var f = ss.getSheetByName('Exit Lab funnel'); if (f) return;
  f = ss.insertSheet('Exit Lab funnel');
  var head = ['Day', 'Page views', 'Checkout clicks', 'Sales', 'Click rate (clicks / views)', 'Conversion (sales / views)'];
  f.getRange(1, 1, 1, head.length).setValues([head]).setFontWeight('bold').setBackground('#FFD400');
  f.setFrozenRows(1);
  var rows = [], n = 17;   // Dec 9 to Dec 25 (doors close Dec 24)
  for (var i = 0; i < n; i++) {
    var r = i + 2, d = 'TEXT($A' + r + ',"yyyy-mm-dd")';
    rows.push([new Date(2026, 11, 9 + i),
      '=COUNTIFS(\'Exit Lab page\'!$B:$B,' + d + ',\'Exit Lab page\'!$D:$D,"view")',
      '=COUNTIFS(\'Exit Lab page\'!$B:$B,' + d + ',\'Exit Lab page\'!$D:$D,"click")',
      '=IFERROR(COUNTIFS(\'Exit Lab sales\'!$B:$B,">="&$A' + r + ',\'Exit Lab sales\'!$B:$B,"<"&($A' + r + '+1),\'Exit Lab sales\'!$D:$D,"<>test",\'Exit Lab sales\'!$L:$L,"<>yes"),0)',
      '=IF(B' + r + '>0,C' + r + '/B' + r + ',"")', '=IF(B' + r + '>0,D' + r + '/B' + r + ',"")']);
  }
  var t = n + 2;
  rows.push(['Total', '=SUM(B2:B' + (t - 1) + ')', '=SUM(C2:C' + (t - 1) + ')', '=SUM(D2:D' + (t - 1) + ')', '=IF(B' + t + '>0,C' + t + '/B' + t + ',"")', '=IF(B' + t + '>0,D' + t + '/B' + t + ',"")']);
  f.getRange(2, 1, rows.length, head.length).setValues(rows);
  f.getRange('A2:A' + (t - 1)).setNumberFormat('ddd mmm d');
  f.getRange('E2:F' + t).setNumberFormat('0.0%');
  f.getRange(t, 1, 1, head.length).setFontWeight('bold');
  f.setColumnWidths(1, head.length, 170);
}
// Run once from the editor to check the counter tabs. Delete the test row after.
function testHit() { Logger.log(JSON.stringify(hit({ day: Utilities.formatDate(new Date(), 'America/New_York', 'yyyy-MM-dd'), page: '/join/', event: 'view', source: 'test-delete-me', device: 'computer' }))) }

function out(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON) }

function tab(t) {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), sh = ss.getSheetByName(t.name);
  if (sh) return sh;
  sh = ss.insertSheet(t.name);
  sh.getRange(1, 1, 1, t.head.length).setValues([t.head]).setFontWeight('bold').setBackground('#FFD400');
  sh.setFrozenRows(1);
  sh.getRange('A:A').setNumberFormat('yyyy-mm-dd hh:mm');
  if (t.name === 'VIP review') { sh.setColumnWidth(7, 480); sh.getRange('G:G').setWrap(true) }
  if (t.name === 'Survey') summary(ss);
  return sh;
}

// a live count of every answer, one block per question (multi-answers on "Bought before" count each combination)
function summary(ss) {
  var sh = ss.getSheetByName('Summary') || ss.insertSheet('Summary');
  sh.clear();
  var t = TABS.survey, cols = ['G', 'H', 'I', 'J', 'K', 'L', 'M'];
  sh.getRange('A1').setValue('Answers so far').setFontWeight('bold');
  sh.getRange('A2').setFormula('=COUNTA(Survey!A2:A)&" people answered"');
  cols.forEach(function (c, i) {
    var col = 1 + i * 3;
    sh.getRange(4, col).setValue(t.head[6 + i]).setFontWeight('bold').setBackground('#FFF1B3');
    sh.getRange(5, col).setFormula('=IFERROR(QUERY(Survey!' + c + '2:' + c + ', "select ' + c + ', count(' + c + ') where ' + c + ' is not null group by ' + c + ' order by count(' + c + ') desc label count(' + c + ') \'\'", 0), "")');
    sh.setColumnWidth(col, 260);
  });
}

// Run these once from the editor (Run > testRegister / testWaitlist / testReview) to check the sheet is wired. Delete the test rows after.
function testRegister() {
  var sh = tab(TABS.register);
  sh.appendRow([new Date(), 'test', 'TEST from Apps Script, delete me']);
}
function testWaitlist() {
  Logger.log(JSON.stringify(waitlist({ first: 'TEST', email: 'test-delete-me@example.com', source: 'apps script', business_question: 'TEST question, delete me', permission: 'yes', tz: 'Asia/Manila', kit: 'test' })));
}
function testReview() {
  var sh = tab(TABS.review);
  sh.appendRow([new Date(), 'test', 'TEST from Apps Script, delete me', '', '', '', 'TEST submission, delete me', '', 'no']);
}
