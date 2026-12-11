/**
 * PassOnc multiplayer: shared MCQ races with a live scoreboard.
 *
 * Paste this whole file into a new project at script.google.com (or Extensions >
 * Apps Script in the "PassOnc Multiplayer" sheet), then Deploy > New deployment >
 * Web app (Execute as: Me, Who has access: Anyone). Put the web app URL in mp.json.
 *
 * What the web app allows, and nothing else:
 *   create  - start a race (host) from 5 to 20 question keys
 *   join    - join a race by its 6-letter code with a display name
 *   start   - the host starts the race (host's own token only)
 *   answer  - record one answer, once per question, with your own token only
 *   end     - the host ends the race
 *   board   - read the race and its scoreboard (no tokens are ever returned)
 * Nothing can be deleted, and nobody can change another player's answers.
 */

var SHEET_ID = '1pE6lnv7K2Lh8UCF2lWo3FX-9Q6gE5QtBUBedb00WVtM';
var MAX_Q = 20, MIN_Q = 5, MAX_PLAYERS = 60, JOIN_HOURS = 24, PLAY_HOURS = 48;
var CODE_CHARS = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
var SUBJ = { onc: 1, heme: 1, pizzo: 1 }, LEVEL = { easy: 1, hard: 1, both: 1 };

var HEAD = {
  Sessions: ['code', 'created', 'status', 'host', 'hostId', 'subj', 'level', 'title', 'questions', 'started'],
  Players: ['code', 'playerId', 'token', 'name', 'joined', 'results', 'correct', 'answered', 'ms', 'lastAt'],
  Answers: ['at', 'code', 'playerId', 'name', 'qIndex', 'qkey', 'choice', 'correct', 'ms']
};

function doGet(e) {
  var p = (e && e.parameter) || {};
  return handle_(p.action || 'ping', p);
}
function doPost(e) {
  var body = {};
  try { body = JSON.parse((e && e.postData && e.postData.contents) || '{}') || {}; } catch (err) { return out_({ error: 'Bad request' }); }
  return handle_(String(body.action || ''), body);
}

function handle_(action, p) {
  try {
    if (action === 'ping') return out_({ ok: true, app: 'passonc-mp' });
    if (action === 'board') return out_(board_(code_(p.code)));
    if (action === 'create') return out_(locked_(function () { return create_(p); }));
    if (action === 'join') return out_(locked_(function () { return join_(p); }));
    if (action === 'start') return out_(locked_(function () { return setStatus_(p, 'live'); }));
    if (action === 'end') return out_(locked_(function () { return setStatus_(p, 'ended'); }));
    if (action === 'answer') return out_(locked_(function () { return answer_(p); }));
    return out_({ error: 'Unknown action' });
  } catch (err) {
    return out_({ error: String(err && err.message || err).slice(0, 200) });
  }
}

/* ---------- actions ---------- */

function create_(p) {
  rateLimit_('create', 40, 600);
  var name = name_(p.name);
  var keys = Array.isArray(p.keys) ? p.keys.map(String) : [];
  if (keys.length < MIN_Q || keys.length > MAX_Q) throw new Error('A race needs ' + MIN_Q + ' to ' + MAX_Q + ' questions');
  keys.forEach(function (k) { if (!/^[0-9a-f]{10}$/.test(k)) throw new Error('Bad question key'); });
  if (unique_(keys).length !== keys.length) throw new Error('Repeated question');
  var subj = SUBJ[p.subj] ? p.subj : 'onc', level = LEVEL[p.level] ? p.level : 'easy';
  var title = clean_(p.title, 80) || 'PassOnc race';
  var sh = sheet_('Sessions'), code;
  for (var tries = 0; tries < 20; tries++) { code = newCode_(); if (!findRows_(sh, code).length) break; }
  var me = newPlayer_();
  sh.appendRow([t_(code), new Date(), 'lobby', t_(name), t_(me.id), subj, level, t_(title), t_(keys.join(',')), '']);
  sheet_('Players').appendRow([t_(code), t_(me.id), t_(me.token), t_(name), new Date(), t_(dots_(keys.length)), 0, 0, 0, new Date()]);
  bust_(code);
  return { code: code, playerId: me.id, token: me.token, board: board_(code) };
}

function join_(p) {
  var code = code_(p.code), s = session_(code), name = name_(p.name);
  if (s.status === 'ended') throw new Error('This race has ended');
  if (Date.now() - s.created.getTime() > JOIN_HOURS * 3600e3) throw new Error('This race is too old to join');
  var ps = sheet_('Players'), rows = findRows_(ps, code);
  if (rows.length >= MAX_PLAYERS) throw new Error('This race is full');
  var taken = rows.map(function (r) { return String(ps.getRange(r, 4).getValue()).toLowerCase(); });
  var base = name, n = 2;
  while (taken.indexOf(name.toLowerCase()) >= 0) name = (base.slice(0, 20) + ' ' + n++);
  var me = newPlayer_();
  ps.appendRow([t_(code), t_(me.id), t_(me.token), t_(name), new Date(), t_(dots_(s.keys.length)), 0, 0, 0, new Date()]);
  bust_(code);
  return { code: code, playerId: me.id, token: me.token, name: name, board: board_(code) };
}

function setStatus_(p, status) {
  var code = code_(p.code), s = session_(code);
  var me = auth_(code, p.playerId, p.token);
  if (me.id !== s.hostId) throw new Error('Only the host can do that');
  if (s.status === 'ended') return { ok: true, board: board_(code) };
  var sh = sheet_('Sessions');
  sh.getRange(s.row, 3).setValue(status);
  if (status === 'live' && !s.started) sh.getRange(s.row, 10).setValue(new Date());
  bust_(code);
  return { ok: true, board: board_(code) };
}

function answer_(p) {
  var code = code_(p.code), s = session_(code);
  if (s.status === 'lobby') throw new Error('The race has not started yet');
  if (s.status === 'ended') throw new Error('This race has ended');
  if (Date.now() - s.created.getTime() > PLAY_HOURS * 3600e3) throw new Error('This race has closed');
  var me = auth_(code, p.playerId, p.token);
  var i = int_(p.i, 0, s.keys.length - 1), choice = int_(p.choice, 0, 4);
  var ok = p.correct === true, ms = int_(p.ms, 0, 3600000, true);
  ms = Math.min(ms, 600000);
  var res = me.results.split('');
  while (res.length < s.keys.length) res.push('.');
  if (res[i] !== '.') return { ok: true, duplicate: true };
  res[i] = ok ? 'c' : 'x';
  var correct = res.filter(function (c) { return c === 'c'; }).length;
  var answered = res.filter(function (c) { return c !== '.'; }).length;
  var ps = sheet_('Players');
  ps.getRange(me.row, 6, 1, 5).setValues([[t_(res.join('')), correct, answered, me.ms + ms, new Date()]]);
  sheet_('Answers').appendRow([new Date(), t_(code), t_(me.id), t_(me.name), i, t_(s.keys[i]), choice, ok, ms]);
  bust_(code);
  return { ok: true };
}

function board_(code) {
  var cache = CacheService.getScriptCache(), hit = cache.get('b:' + code);
  if (hit) return JSON.parse(hit);
  var s = session_(code), ps = sheet_('Players'), rows = findRows_(ps, code), players = [];
  rows.forEach(function (r) {
    var v = ps.getRange(r, 1, 1, 10).getValues()[0];
    players.push({ id: String(v[1]), name: String(v[3]), results: String(v[5]), correct: +v[6] || 0, answered: +v[7] || 0, ms: +v[8] || 0, last: v[9] instanceof Date ? v[9].getTime() : 0 });
  });
  players.sort(function (a, b) { return b.correct - a.correct || a.ms - b.ms || b.answered - a.answered || a.name.localeCompare(b.name); });
  var out = {
    session: { code: code, status: s.status, host: s.host, hostId: s.hostId, subj: s.subj, level: s.level, title: s.title, keys: s.keys,
      created: s.created.getTime(), started: s.started ? s.started.getTime() : 0 },
    players: players, now: Date.now()
  };
  cache.put('b:' + code, JSON.stringify(out), 2);
  return out;
}

/* ---------- helpers ---------- */

function sheet_(name) {
  var ss = SpreadsheetApp.openById(SHEET_ID), sh = ss.getSheetByName(name);
  if (!sh) { sh = ss.insertSheet(name); sh.appendRow(HEAD[name]); sh.setFrozenRows(1); }
  return sh;
}
function findRows_(sh, code) {
  if (sh.getLastRow() < 2) return [];
  return sh.getRange(2, 1, sh.getLastRow() - 1, 1).createTextFinder(code).matchEntireCell(true).matchCase(true)
    .findAll().map(function (r) { return r.getRow(); });
}
function session_(code) {
  var sh = sheet_('Sessions'), rows = findRows_(sh, code);
  if (!rows.length) throw new Error('No race with that code');
  var v = sh.getRange(rows[0], 1, 1, 10).getValues()[0];
  return { row: rows[0], code: code, created: v[1] instanceof Date ? v[1] : new Date(v[1]), status: String(v[2]), host: String(v[3]), hostId: String(v[4]),
    subj: String(v[5]), level: String(v[6]), title: String(v[7]), keys: String(v[8]).split(',').filter(String), started: v[9] instanceof Date ? v[9] : null };
}
function auth_(code, playerId, token) {
  var ps = sheet_('Players'), id = String(playerId || ''), tok = String(token || '');
  if (!/^[a-z0-9]{8}$/.test(id) || tok.length < 20) throw new Error('Not a player in this race');
  var rows = findRows_(ps, code);
  for (var k = 0; k < rows.length; k++) {
    var v = ps.getRange(rows[k], 1, 1, 10).getValues()[0];
    if (String(v[1]) === id) {
      if (String(v[2]) !== tok) throw new Error('Not a player in this race');
      return { row: rows[k], id: id, name: String(v[3]), results: String(v[5]), ms: +v[8] || 0 };
    }
  }
  throw new Error('Not a player in this race');
}
function locked_(fn) {
  var lock = LockService.getScriptLock();
  if (!lock.tryLock(15000)) throw new Error('Busy, please try again');
  try { return fn(); } finally { lock.releaseLock(); }
}
function rateLimit_(what, max, seconds) {
  var c = CacheService.getScriptCache(), k = 'rl:' + what + ':' + Math.floor(Date.now() / (seconds * 1000));
  var n = +(c.get(k) || 0) + 1; c.put(k, String(n), seconds);
  if (n > max) throw new Error('Too many races started just now, please wait a few minutes');
}
function t_(s) { return "'" + s; }  // store as plain text, never as a number, date or formula
function bust_(code) { CacheService.getScriptCache().remove('b:' + code); }
function newCode_() { var s = ''; for (var i = 0; i < 6; i++) s += CODE_CHARS.charAt(Math.floor(Math.random() * CODE_CHARS.length)); return s; }
function newPlayer_() {
  var id = Utilities.getUuid().replace(/-/g, '').slice(0, 8).toLowerCase();
  return { id: id, token: Utilities.getUuid() + Utilities.getUuid() };
}
function code_(c) { c = String(c || '').toUpperCase().replace(/[^A-Z0-9]/g, ''); if (!/^[A-HJ-NP-Z2-9]{6}$/.test(c)) throw new Error('Race codes are 6 letters and numbers'); return c; }
function clean_(s, max) {
  s = String(s == null ? '' : s).replace(/[\u0000-\u001f\u007f<>]/g, '').replace(/\s+/g, ' ').trim();
  return s.slice(0, max);
}
function name_(n) { n = clean_(n, 24); if (!n) throw new Error('Please enter your name'); return n; }
function int_(v, lo, hi, clamp) {
  var n = Math.floor(Number(v));
  if (!isFinite(n)) throw new Error('Bad number');
  if (clamp) return Math.max(lo, Math.min(hi, n));
  if (n < lo || n > hi) throw new Error('Bad number');
  return n;
}
function dots_(n) { return new Array(n + 1).join('.'); }
function unique_(a) { return a.filter(function (x, i) { return a.indexOf(x) === i; }); }
function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

/** Optional: run this by hand from the editor to check the sheet is reachable. */
function testSetup() { ['Sessions', 'Players', 'Answers'].forEach(sheet_); Logger.log('PassOnc multiplayer sheet is ready.'); }
