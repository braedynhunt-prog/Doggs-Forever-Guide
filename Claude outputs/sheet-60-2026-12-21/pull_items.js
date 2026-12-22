// Wowhead Forever item-page pull for the level-60 lists of 21 Dec 2026. Run from a tab on www.wowhead.com.
// Set window.__ids = [item ids] first, then run this. Every page's line is written to localStorage (key bis21)
// the moment it is parsed, so a closed tab or an ended session loses nothing; a second run skips what is stored.
// One line per item, fields cut by " ## ":
//   id ## title ## tabs on the page ## D<n>:name/count/outof/zone/rank; ... ## Q<n>:id/name; ... ## S<n>:id/name/zone/cost
//      ## O<n>:name/count/outof/zone ## I<n>:id/name/count/outof ## C<n>:spell/name/skill/learnedat/reagent*count+...
// (D dropped by, Q quest reward, S sold by, O in an object, I in an item, C created by; n is the full row count,
// the rows are the four with the highest count.)
// As run on 21 Dec 2026 the C part asked for the tab 'created-by', which the item pages do not have (it is
// 'created-by-spell', corrected below), so the 147 lines of wowhead_items_2026-12-21.txt carry no C part. The
// recipes of the 16 crafted items and eight quest pages were read in a second pass (wowhead_extra_2026-12-21.txt),
// the tier tokens in a third (wowhead_tokens_2026-12-21.txt). The stored lines were read out of the tab as page
// text (a <pre> inside an <article>) and checked against the length and the sum*31 mod 1e9+7 hash computed there.
(() => {
  const KEY = 'bis21';
  const ids = window.__ids;
  const st = JSON.parse(localStorage.getItem(KEY) || '{}');
  const Q = window.__pq = {total: ids.length, i: 0, waits: 0, log: [], bad: [], done: false};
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
  const clean = s => String(s === undefined || s === null ? '' : s).replace(/[#;\/\n\t]/g, ' ');
  const top = (rows, n) => rows.slice().sort((a, b) => (b.count || 0) - (a.count || 0)).slice(0, n);
  const part = (h, id, tag, fmt, n) => {
    const rows = listview(h, id);
    if (rows === null) return '';
    if (rows === 'PARSEERR') return tag + '?:PARSEERR';
    return tag + rows.length + ':' + top(rows, n).map(fmt).join('; ');
  };
  const cost = c => { try { return JSON.stringify(c).replace(/[#;\/]/g, ' '); } catch (e) { return ''; } };
  const parse = h => {
    const tabs = [...new Set([...h.matchAll(/id: '([a-z0-9-]+)'/g)].map(m => m[1]))].join(',');
    const loc = r => (r.location || []).join(',');
    return [tabs,
      part(h, 'dropped-by', 'D', r => [clean(r.name), r.count, r.outof, loc(r), r.classification].join('/'), 4),
      part(h, 'reward-from-q', 'Q', r => [r.id, clean(r.name)].join('/'), 4),
      part(h, 'sold-by', 'S', r => [r.id, clean(r.name), loc(r), cost(r.cost)].join('/'), 3),
      part(h, 'contained-in-object', 'O', r => [clean(r.name), r.count, r.outof, loc(r)].join('/'), 3),
      part(h, 'contained-in-item', 'I', r => [r.id, clean(r.name), r.count, r.outof].join('/'), 3),
      part(h, 'created-by-spell', 'C', r => [r.id, clean(r.name), (r.skill || []).join(','), r.learnedat,
                                       (r.reagents || []).map(x => x[0] + '*' + x[1]).join('+')].join('/'), 2)
    ].join(' ## ');
  };
  (async () => {
    for (; Q.i < ids.length; Q.i++) {
      const id = ids[Q.i];
      if (st[id]) continue;
      let ok = false;
      for (let k = 0; k < 10 && !ok; k++) {
        try {
          const ctl = new AbortController(); const to = setTimeout(() => ctl.abort(), 25000);
          const r = await fetch('/forever/item=' + id, {credentials: 'include', signal: ctl.signal});
          const h = await r.text(); clearTimeout(to);
          let title = (h.match(/<title>([^<]*)<\/title>/) || [])[1] || '';
          title = title.replace(/&#0?39;/g, "'").replace(/&amp;/g, '&').replace(/&quot;/g, '"');
          if (r.status === 200 && title.indexOf(' - Item - ') >= 0) {
            st[id] = id + ' ## ' + clean(title.split(' - Item - ')[0]) + ' ## ' + parse(h); ok = true;
          } else if (r.status === 404 || (r.status === 200 && title.indexOf(' - Item - ') < 0)) {
            st[id] = id + ' ## MISSING ## ' + r.status + ' ' + clean(title); Q.bad.push(id + ':' + r.status); ok = true;
          } else { Q.log.push(id + ':st' + r.status); Q.waits++; await sleep(300000); }
        } catch (e) { Q.log.push(id + ':err'); Q.waits++; await sleep(60000); }
        if (ok) localStorage.setItem(KEY, JSON.stringify(st));
      }
      if (!ok) Q.bad.push(id + ':GAVEUP');
      await sleep(3200);
    }
    Q.done = true;
  })();
  return 'started ' + ids.length + ', stored already ' + Object.keys(st).length;
})()
