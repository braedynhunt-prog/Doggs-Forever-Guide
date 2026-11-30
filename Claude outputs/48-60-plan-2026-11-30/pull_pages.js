// Combined Wowhead Forever page pull (quest / item / npc pages), run from a tab on www.wowhead.com.
// Set window.__pqIn = {quests: [...], items: [...], npcs: [...]} first, then run this.
// Output lines (same shape as data/browser/r2_pages_2026-11-12.tsv):
//   QUEST<TAB>id<TAB>{"title","facts","series"}   ITEM<TAB>id<TAB>{"title","npcs","objects","nodrop"}   NPC<TAB>id<TAB>{"title","facts","spells","sells","map"}
(() => {
  const IN = window.__pqIn;
  const queue = [].concat(IN.quests.map(i => ['QUEST', i]), IN.items.map(i => ['ITEM', i]), (IN.npcs || []).map(i => ['NPC', i]));
  window.__pq = {queue, lines: [], log: [], done: false, i: 0, waits: 0, bad: []};
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const arrAt = (h, d) => {
    let depth = 0, j = d, inStr = false, esc = false;
    for (; j < h.length; j++) {
      const c = h[j];
      if (inStr) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === '"') inStr = false; continue; }
      if (c === '"') inStr = true; else if (c === '[') depth++; else if (c === ']') { depth--; if (depth === 0) break; }
    }
    return h.slice(d, j + 1);
  };
  const listview = (h, id) => {
    const i = h.indexOf("id: '" + id + "'");
    if (i < 0) return null;
    const d = h.indexOf('data: [', i);
    if (d < 0 || d - i > 4000) return null;
    try { return JSON.parse(arrAt(h, d + 6)); } catch (e) { return 'PARSEERR'; }
  };
  const facts = h => {
    const i = h.indexOf('[ul][li]');
    if (i < 0) return '';
    const j = h.indexOf('[\\/ul]', i);
    let s = h.slice(i, j + 6);
    try { s = JSON.parse('"' + s + '"'); } catch (e) { s = s.replace(/\\\//g, '/').replace(/\\"/g, '"'); }
    return s;
  };
  const pick = (rows, keys) => (rows || []).map(r => { const o = {}; keys.forEach(k => { if (r[k] !== undefined) o[k] = r[k]; }); return o; });
  const parsers = {
    QUEST: (h, id) => {
      const m = h.match(/<table class="series">[\s\S]*?<\/table>/);
      const series = m ? [...m[0].matchAll(/quest=(\d+)|<b>([^<]+)<\/b>/g)].map(x => x[1] || 'SELF') : [];
      return {facts: facts(h), series};
    },
    ITEM: (h, id) => {
      const n = listview(h, 'dropped-by'), o = listview(h, 'contained-in-object');
      const out = {npcs: n === 'PARSEERR' ? [] : pick(n, ['id', 'name', 'count', 'outof', 'minlevel', 'maxlevel', 'classification']),
                   objects: o === 'PARSEERR' || !o ? [] : pick(o, ['id', 'name', 'count', 'outof'])};
      if (n === null) out.nodrop = true;
      if (n === 'PARSEERR' || o === 'PARSEERR') out.parseerr = true;
      return out;
    },
    NPC: (h, id) => {
      const mi = h.indexOf('var g_mapperData = ');
      let map = '';
      if (mi >= 0) { const e = h.indexOf(';\n', mi); map = h.slice(mi + 19, e > 0 ? e : mi + 4000).slice(0, 6000); }
      return {facts: facts(h), spells: [], sells: [], map};
    }
  };
  const kind = {QUEST: 'quest', ITEM: 'item', NPC: 'npc'}, tword = {QUEST: ' - Quest - ', ITEM: ' - Item - ', NPC: ' - NPC - '};
  (async () => {
    const Q = window.__pq;
    for (; Q.i < Q.queue.length; Q.i++) {
      const [t, id] = Q.queue[Q.i]; let ok = false;
      for (let k = 0; k < 14 && !ok; k++) {
        try {
          const ctl = new AbortController(); const to = setTimeout(() => ctl.abort(), 20000);
          const r = await fetch('/forever/' + kind[t] + '=' + id, {credentials: 'include', signal: ctl.signal}); const h = await r.text(); clearTimeout(to);
          const title = (h.match(/<title>([^<]*)<\/title>/) || [])[1] || '';
          if (r.status === 200 && title.indexOf(tword[t]) >= 0) {
            const d = parsers[t](h, id); d.title = title.replace(/&#0?39;/g, "'").replace(/&amp;/g, '&').replace(/&quot;/g, '"');
            Q.lines.push(t + '\t' + id + '\t' + JSON.stringify(d)); ok = true;
          } else if (r.status === 404 || (r.status === 200 && /WoW Forever/.test(title) && title.indexOf(tword[t]) < 0)) {
            Q.bad.push(t + id + ':' + r.status); Q.lines.push(t + '\t' + id + '\t' + JSON.stringify({title: title, missing: true})); ok = true;
          } else { Q.log.push(t + id + ':st' + r.status); Q.waits++; await sleep(120000); }
        } catch (e) { Q.log.push(t + id + ':err'); Q.waits++; await sleep(60000); }
      }
      if (!ok) Q.bad.push(t + id + ':GAVEUP');
      await sleep(3200);
    }
    Q.text = Q.lines.join('\n') + '\n'; let hh = 0; for (let k = 0; k < Q.text.length; k++) hh = (hh * 31 + Q.text.charCodeAt(k)) % 1000000007; Q.hash = hh; Q.done = true;
  })();
  return 'started ' + queue.length;
})()
