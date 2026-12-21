"""
The wheel of f57v cut into its rings, to be turned by hand in a browser (RemoteFox, 6 Oct 2026).

Cuts the scan into the centre and the four rings (one picture each, the rest transparent) and writes a page
that stacks them: every ring can be dragged round or stepped by one place of the row of seventeen (360/68
degrees) and by a quarter. Every ring has a second picture with the transliteration drawn along it, and the
page switches between the scan and the transliteration. A pointer shows one radius, and under the wheel
stands what each ring has on that radius, read from the table of the rings measured on the scan
(data/f57v_prstence.tsv).

The page shows the wheel as RemoteFox reads it (f57v_reading.py: joined, RED, CENTRE), in the drawings, in the
table of the radius and in the reading of the manuscript below: `saly`, `dydas` and `saiin` are one item
each, `ch'` is `sh`, `I` is `c`, the centre has `aralarar`, the items of two glyphs read as marks are red as
the single marks are, the signs written by a number have a colour of their own. ring_items() keeps the items
of the transliteration, for the scripts that lay the reading over it themselves.

The page opens with the scan and the reading written over it: every layer has a third picture, clear but for
the reading of every item in the blank band just outside the ink of its ring (LABELS; the centre beside its
inscriptions, CENTRE_INK: three points of every inscription read off the scan), and these lie over all the
cuts of the scan and turn with their layers. A label cut with the scan would lose its top at the cut between
two rings. The same labels are drawn into the pictures of the pages by theory_page_figures.overlaid.

Under the wheel the manuscript is read by the drawn wheel: a line of the manuscript is typed in or chosen,
every glyph (or word, or the last glyph of a word) is looked up on one ring, and what the other rings have
on that radius is written out, with the rings as they are turned. Turning is the only setting.

Folded under that is the device of the trials (wheel_device_step2.py, FAKTA I39): a sentence typed in is cut
into syllables and written by the device, unit by unit, with the state shown. It is the device of the trial,
not the drawn wheel read literally: the ring of words is the rests of language B, commonest first, a syllable
has the place of its rank in Caesar (an unknown syllable gets a place behind them), and only the order of the
row of seventeen is taken from the leaf.

The quarters of the row of seventeen can be shown: four black dashed lines from the hub to the edge, each in
the middle of the gap between the last sign of one repetition of the row and the first sign of the next (the
bounds of f57v_quarters.py, as on the page of the analysis of the wheel). They stand still: they show the
quarters of the wheel as it is drawn, whatever is turned.

The pointer is a line that can be taken by the mouse anywhere outside the wheel (the page leaves a margin
round the wheel for that) and swung as a ring is turned. There can be more lines, each of its own colour and
with its own column in the table under the wheel; the one nearest to the mouse is taken, and the first is the
one the reading of the manuscript starts from. A mark by the knob of a line draws it on through the centre to
the other side; such a line is taken by either end, and its column says what stands on both sides. The mouse can draw instead: on a sheet that stays still over
the wheel, or on the ring the stroke starts on, and then the stroke turns with that ring. Beside the wheel,
where the window is wide enough, stand a small field for notes and the leaf f66r as text (the word of its
first column, the sign of the second, the line of the text), with its scan on demand. The leaf is read from
the print of f66r_figure.py: that script cannot be imported here, it draws by theory_page_figures, which
imports this one. The turns, the lines, the drawing and the notes are kept in the browser (localStorage).

A switch makes the rings behave as discs lying on one another (turning a ring carries every ring inside it,
as a lower disc of parchment carries those on top of it). The rings are cut in the middle of the empty bands
between them; the outermost cut reaches past the outer
circle, so that the word `dairal` written outside it at the start of the rings turns with the first ring. The first script of the page has no access
to the document, so it can be tried without a browser (tests at the end of main).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs python ../scripts/figures/f57v_turntable.py
"""

from __future__ import annotations

import csv
import json
import math
import corpus
import metrics
import quickjs
from box.sources import labels
import f57v_drawing
import f57v_reading as reading
from figures import device_text
from figures import device_tables
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from collections import Counter

SCAN = Path("scans/f57v.jpg")
RINGS_TABLE = Path("f57v_prstence.tsv")
FOLDER = Path("../tools/f57v_kolo")
CENTRE = (1728, 1459)
CUTS = {"stred": (0, 505), "prstenec4": (505, 639), "prstenec3": (639, 827), "prstenec2": (827, 1020), "prstenec1": (1020, 1340)}
NAMES = {"prstenec1": "1. prstenec (vnější)", "prstenec2": "2. prstenec (řada sedmnácti)", "prstenec3": "3. prstenec", "prstenec4": "4. prstenec", "stred": "střed"}
OUTER = 1340
OUTSIDE = f57v_drawing.OUTSIDE
HUB = 130
SIDE = 1240
SCALE = SIDE / (2 * OUTER)
RING_WORDS = 2400
SENTENCE = "gallia est omnis divisa in partes tres quarum unam incolunt belgae"
SAMPLE_PAGES = ("f1r", "f49v", "f57r", "f58r", "f66r", "f75r", "f78r", "f103r", "f108v")
SAMPLE_LINES = 3
LEAF_PRINT = Path("f66r_figure_run.txt")
PARAGRAPH_OPENS = {"8", "14", "18", "21"}
LEAF_PICTURE = "../../images/teorie/f66r_sken_s_prepisem.jpg"
LABELS = {"prstenec4": 618, "prstenec3": 798, "prstenec2": 1000, "prstenec1": 1168}
OUTSIDE_LABEL = 1300
OUTSIDE_ANGLE = 312.5
LETTER = 40
INNER = 34
LONGER = 26
WIDE = 0.602
ROOM = 14
MARKED_INK = "#c00000"
WORD_INK = "#0a2f9c"
CENTRE_INK = (
    ("otodaram", ((43, 447), (57, 455), (70.6, 466)), "in", 60),
    ("oparairdly", ((126, 472), (141, 468), (155, 463)), "in", 42),
    ("olkeedal", ((197.5, 398), (212, 392), (225.5, 385)), "in", 60),
    ("otardaly", ((252, 273), (280, 242), (307, 214)), "in", 66),
    ("ara?arar", ((57, 122), (58, 230), (58.6, 336)), "cw", 42),
    ("okeely", ((133, 117), (135.5, 175), (137.6, 230)), "cw", 42),
    ("ocfhor okear", ((219, 84), (223.5, 211), (227, 338)), "cw", 66),
    ("arkaldy", ((332, 118), (329, 190), (325.7, 266)), "cw", 42),
)

CORE = """
const data = __DATA__;
const step = 360 / 68;
const GLYPH = /c[ktpf]h|ch|sh|i+|./g;
const VOWELS = "aeiouy";

function norm(angle) { return ((angle % 360) + 360) % 360; }

function standing(key, angle, turned, gap) {
  const ring = data.items[key];
  if (!ring) return "";
  const at = norm(angle - turned);
  const hit = ring.filter(([text, from, to]) => norm(at - from) <= norm(to - from));
  if (hit.length) return hit.map(item => item[0]).join(" ");
  if (gap !== undefined) return gap;
  const next = ring.map(([text, from]) => [norm(from - at), text]).sort((a, b) => a[0] - b[0])[0];
  const last = ring.map(([text, from, to]) => [norm(at - to), text]).sort((a, b) => a[0] - b[0])[0];
  return `(mezi ${last[1]} a ${next[1]})`;
}

function nearest(angles, angle) {
  const apart = angles.map(other => Math.min(norm(other - angle), norm(angle - other)));
  return apart.indexOf(Math.min(...apart));
}

function bounds() {
  const row = data.items.prstenec2;
  return row.filter((item, place) => place % data.row.length === 0).map((first, quarter) => {
    const end = row[(quarter * data.row.length + row.length - 1) % row.length][2];
    return norm(end + norm(first[1] - end) / 2);
  });
}

function spot(radius, angle) {
  const turned = angle * Math.PI / 180;
  return [Math.round(radius * Math.sin(turned)), Math.round(-radius * Math.cos(turned))];
}

function reading(text, mode, from, turns, ray) {
  const words = text.trim().split(/[\\s.,]+/).filter(word => word);
  const rows = [];
  words.forEach((word, index) => {
    const glyphs = word.match(GLYPH) || [];
    const tokens = mode === "word" ? [word] : mode === "last" ? glyphs.slice(-1) : glyphs;
    tokens.forEach((token, place) => {
      const met = data.items[from].filter(item => item[0] === token || (token === "p" && item[0] === "f") || (token === "f" && item[0] === "p"))
        .map(item => norm(item[1] + norm(item[2] - item[1]) / 2 + turns[from]))
        .sort((a, b) => norm(a - ray) - norm(b - ray));
      const row = {word, token, opens: place === 0, index, angle: met.length ? met[0] : null, read: {}};
      for (const key of Object.keys(data.items)) row.read[key] = met.length && key !== from ? standing(key, met[0], turns[key], "·") : "";
      rows.push(row);
    });
  });
  return rows;
}

function syllables(word) {
  const parts = [""];
  for (let i = 0; i < word.length; i++) {
    const opens = !VOWELS.includes(word[i]) && i + 1 < word.length && VOWELS.includes(word[i + 1]) && [...parts[parts.length - 1]].some(letter => VOWELS.includes(letter));
    if (opens) parts.push("");
    parts[parts.length - 1] += word[i];
  }
  return parts;
}

function unitsOf(text) {
  const plain = text.toLowerCase().normalize("NFD").replace(/[^a-z]+/g, " ").trim();
  return plain ? plain.split(" ").flatMap(syllables) : [];
}

function placeOf(unit) {
  if (unit in data.places) return data.places[unit];
  let hash = 7;
  for (const letter of unit) hash = (hash * 31 + letter.charCodeAt(0)) % 100003;
  const known = Object.keys(data.places).length;
  return known + hash % (data.ring.length - known);
}

function dealer(seed) {
  let state = seed;
  return () => { state = (state * 1103515245 + 12345) % 2147483648; return state / 2147483648; };
}

function startFor(end, rest, second, deal) {
  const cell = data.starts[end + "|" + rest.match(GLYPH)[0]];
  if (second === "none" || !cell) return "";
  if (second === "rule") return cell[0][0];
  let left = deal() * cell.reduce((sum, item) => sum + item[1], 0);
  for (const [start, times] of cell) { left -= times; if (left < 0) return start; }
  return cell[0][0];
}

function encode(text, options) {
  const units = unitsOf(text);
  const deal = dealer(1);
  const rows = [];
  let madeUp = options.madeUp;
  let inner = 0;
  let previous = "";
  units.forEach((unit, index) => {
    const first = index % data.line === 0;
    if (first) {
      if (index) madeUp = data.madeUp[(data.madeUp.indexOf(madeUp) + 1) % data.madeUp.length];
      inner = data.row.indexOf(madeUp);
    }
    const turned = options.turning === "small" ? options.quarter + inner % 3 : options.quarter * data.row.length + inner;
    const rest = data.ring[(placeOf(unit) + turned) % data.ring.length];
    const start = first ? madeUp : startFor(previous[previous.length - 1], rest, options.second, deal);
    const word = start + rest;
    rows.push({unit, first, state: data.row[inner], place: inner, turned, rest, start, word});
    if (data.row.includes(word[word.length - 1])) inner = data.row.indexOf(word[word.length - 1]);
    previous = word;
  });
  return rows;
}
"""

PAGE = """<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>f57v: kolo k otáčení</title>
<style>
  body { font-family: sans-serif; margin: 12px; background: #f4efe6; color: #222; }
  #bench { display: flex; flex-wrap: wrap; gap: 16px; justify-content: center; align-items: flex-start; }
  #left { width: min(97vmin, 1350px); }
  #under { overflow-x: auto; }
  #controls td.read { min-width: 12em; }
  #stage { position: relative; width: min(97vmin, 1350px); aspect-ratio: 1; touch-action: none; user-select: none; cursor: grab; }
  #stage.draws { cursor: crosshair; }
  #wheel { position: absolute; inset: 4.5%; }
  #wheel div.ring { position: absolute; inset: 0; pointer-events: none; }
  #wheel img { position: absolute; inset: 0; width: 100%; height: 100%; }
  #wheel.text img.scan, #wheel:not(.text) img.drawn { display: none; }
  #wheel:not(.labelled) div.labels { display: none; }
  #sheet { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; pointer-events: none; }
  #quarters line { stroke: #000; stroke-width: 2px; stroke-dasharray: 9 7; vector-effect: non-scaling-stroke; }
  #sheet polyline { fill: none; stroke-width: 3px; vector-effect: non-scaling-stroke; stroke-linecap: round; stroke-linejoin: round; }
  .ray { position: absolute; left: 50%; top: -3.6%; width: 2px; margin-left: -1px; height: 53.6%; opacity: 0.8; transform-origin: 50% 100%; pointer-events: none; }
  .ray::before { content: ""; position: absolute; left: -6px; top: -7px; width: 14px; height: 14px; border-radius: 50%; background: inherit; }
  .ray.across { height: 107.2%; transform-origin: 50% 50%; }
  .ray.across::after { content: ""; position: absolute; left: -6px; bottom: -7px; width: 14px; height: 14px; border-radius: 50%; background: inherit; }
  .through { position: absolute; left: 12px; top: -10px; padding: 0 3px; font-size: 16px; line-height: 1.1; background: #fff; border: 1px solid currentColor; border-radius: 4px; pointer-events: auto; cursor: pointer; }
  .ray.across .through { background: #ffe680; font-weight: bold; }
  #side { flex: 1 1 26em; min-width: 22em; max-width: 54em; max-height: min(97vmin, 1350px); overflow: auto; }
  #side p { margin: 6px 0; }
  #notes { width: 100%; box-sizing: border-box; font-family: monospace; font-size: 1.1em; }
  #leaf { margin: 6px 0; font-family: monospace; font-size: 13px; white-space: nowrap; }
  #leaf td { padding: 1px 8px 1px 0; border: 0; }
  #leaf tr.opens td { padding-top: 12px; }
  #leaf td.word { color: __WORD_INK__; }
  #leaf td.sign { color: __MARKED_INK__; }
  #leaf td.numbered { color: __NUMBERED__; }
  #leafPicture { width: 100%; }
  table { border-collapse: collapse; margin: 12px auto; }
  td, th { padding: 4px 8px; border-bottom: 1px solid #ccc; text-align: left; }
  button { margin: 0 2px; }
  .read, #written, #out td { font-family: monospace; font-size: 1.1em; }
  p, h2 { max-width: 60em; margin: 10px auto; }
  #sentence { width: min(90vw, 50em); font-size: 1em; }
  #written { background: #fff; padding: 8px; }
  #out tr.first td { border-top: 2px solid #999; }
  #out tr { cursor: pointer; }
</style>
</head>
<body>
<p><b>f57v, kolo k otáčení.</b> Točí se jen vnitřní kolo: třetí a čtvrtý prstenec a střed jsou spojené, chyť je myší a toč, nebo krokuj tlačítky. První prstenec a řada sedmnácti stojí. „místo“ je jedno místo řady sedmnácti (360/68&nbsp;°), „čtvrt“ je čtvrt kruhu. Červená čára je paprsek: chyť myší kdekoli vně kola nebo na stojících prstencích a toč jí stejně jako vnitřním kolem. Značka „↕“ u kolečka na konci čáry ji protáhne přes střed na druhou stranu (a zase zkrátí). Čar může být víc, chytí se ta, jejíž konec je myši nejblíž; sbalená tabulka pod kolem říká, co na které čáře v kterém prstenci stojí. Úhly: nula nahoře, po směru hodin.</p>
<p>Kolo je tu v našem čtení, ne v běžném přepisu: <code>saly</code>, <code>dydas</code> a <code>saiin</code> jsou každé jedno slovo, <code>sh</code>, <code>chety</code> a <code>tedar</code> ve třetím prstenci, <code>e</code> na šestnáctém místě řady, <code>aralarar</code> ve středu (<a href="../../site/d/remotefox_analyza_kola.html#kde-cteme-kolo-jinak-nez-prepis">kde čteme kolo jinak než přepis</a>).</p>
<p>na kole: <select id="view"><option value="labelled">sken s latinkou nad slovy</option><option value="scan">jen sken</option><option value="text">přepis do latinky</option></select> (značky červeně, znaky psané číslem fialově) &nbsp; <label><input id="quartered" type="checkbox" checked> čtvrtiny řady (čárkovaně)</label></p>
<p>myš: <select id="mouse"><option value="turn">točí prstenci a čarami</option><option value="sheet">kreslí, kresba stojí</option><option value="ring">kreslí na prstenec, kresba se točí s ním</option></select>
 barva: <input id="ink" type="color" value="#0a7a2f"> <button id="undo">poslední tah zpět</button> <button id="wipe">smazat kresbu</button>
 &nbsp; čáry: <button id="addRay">přidat</button> <button id="dropRay">ubrat</button></p>
<div id="bench">
<div id="left">
<div id="stage"><div id="wheel" class="labelled">__LAYERS__<svg id="sheet" viewBox="-__OUTER__ -__OUTER__ __WIDTH__ __WIDTH__"><g id="quarters"></g>__SHEETS__</svg><div id="rays"></div></div></div>
<details><summary>co stojí na čarách a krokování prstenců</summary><div id="under"><table id="controls"></table></div></details>
<p><button id="reset">vnitřní kolo zpět</button> červená čára: <input id="ray" type="range" min="0" max="360" step="0.5" value="305" style="width: 20em"></p>
</div>
<div id="side">
<p><textarea id="notes" rows="3" placeholder="poznámky: co zrovna čtu"></textarea></p>
<p><b>List f66r</b>, naproti kolu (<a href="../../site/g/i/images/teorie/f66r_sken_s_prepisem.jpg.html">v galerii</a>): slovo sloupce, znak sloupce, řádek textu. <label><input id="leafScan" type="checkbox"> ukázat i sken</label></p>
<table id="leaf">__LEAF__</table>
<img id="leafPicture" alt="" hidden>
</div>
</div>

<h2>Čti rukopis kolem</h2>
<p>Vstup je text rukopisu (EVA), výstup to, co z nakresleného kola vypadne. Každý znak vstupu se najde na zvoleném prstenci (z jeho čtyř výskytů ten první od paprsku po směru hodin) a vypíše se, co na tom místě stojí v ostatních prstencích, tak jak jsou právě natočené. <b>Nastavení je otáčení:</b> toč prstenci nebo paprskem a výstup se mění. „·“ znamená mezeru mezi kusy, „–“ znak, který na prstenci není.</p>
<p><input id="voynich" value="__VOYNICH__" style="width: min(90vw, 50em); font-size: 1em; font-family: monospace"></p>
<p>řádek rukopisu: <select id="sample"></select>
 hledat: <select id="mode"><option value="glyph">každý znak</option><option value="last">poslední znak slova</option><option value="word">celé slovo</option></select>
 na prstenci: <select id="from"><option value="prstenec2">2 (řada sedmnácti)</option><option value="prstenec1">1</option><option value="prstenec3">3</option><option value="prstenec4">4</option></select></p>
<table id="lines"></table>
<details><summary>po znacích</summary><table id="readout"></table></details>

<details><summary><b>Pomůcka z pokusu: napiš větu</b> (opačný směr, latina dovnitř)</summary>
<p>Tohle <b>není</b> doslova nakreslené kolo, ale pomůcka, kterou jsme podle teorie kola postavily a měřily (FAKTA I39). Z listu si bere jen pořadí řady sedmnácti. Kolo slov nese nejčastější slova rukopisu bez začátku; slabika má na kole místo podle toho, jak je častá v Caesarovi. Vnější kolo je čtvrtina podle stránky, vnitřní se na začátku řádku nastaví na vymyšlený znak a po každém slově na jeho poslední znak (když v řadě je). Začátek slova se doplní podle konce slova před ním (krok 2). Řádek má devět jednotek. Klikni na řádek tabulky a červená čára se postaví na znak nastavení v řadě.</p>
<p><input id="sentence" value="__SENTENCE__"></p>
<p>stránka (čtvrtina): <select id="quarter"><option value="0">1</option><option value="1">2</option><option value="2">3</option><option value="3">4</option></select>
 znak na začátku řádku: <select id="madeUp"></select>
 kola se točí: <select id="turning"><option value="full">naplno</option><option value="small">málo</option></select>
 krok 2: <select id="second"><option value="dealt">volně (jako písař)</option><option value="rule">pevné pravidlo</option><option value="none">vynechat</option></select></p>
<p id="written"></p>
<table id="out"></table>
</details>
<script>__CORE__</script>
<script>
const names = __NAMES__;
const cuts = __CUTS__;
const turn = Object.fromEntries(Object.keys(names).map(key => [key, 0]));
const inks = ["#c80000", "#0a7a2f", "#d07a00", "#00808a", "#8a2be2", "#444444"];
const kept = JSON.parse(localStorage.getItem("f57v_kolo") || "{}");
Object.assign(turn, kept.turn);
const inner = ["prstenec3", "prstenec4", "stred"];
for (const key in turn) turn[key] = inner.includes(key) ? turn.prstenec3 : 0;
const rays = kept.rays || [305];
const across = kept.across || rays.map(() => false);
const strokes = kept.strokes || [];
const stage = document.getElementById("stage");
const wheel = document.getElementById("wheel");
const ray = document.getElementById("ray");
const controls = document.getElementById("controls");
const notes = document.getElementById("notes");
const out = document.getElementById("out");
const quarters = document.getElementById("quarters");
const quartered = document.getElementById("quartered");
let rows = [];
notes.value = kept.notes || "";
quartered.checked = kept.quartered !== false;
quarters.innerHTML = bounds().map(bound => `<line x1="${spot(__HUB__, bound)[0]}" y1="${spot(__HUB__, bound)[1]}" x2="${spot(__OUTER__, bound)[0]}" y2="${spot(__OUTER__, bound)[1]}"/>`).join("");

function layOut() {
  document.getElementById("rays").innerHTML = rays.map((angle, index) => `<div class="ray${across[index] ? " across" : ""}" id="ray-${index}" style="background: ${inks[index % inks.length]}">` +
    `<span class="through" data-index="${index}" style="color: ${inks[index % inks.length]}" title="protáhnout čáru přes střed na druhou stranu">↕</span></div>`).join("");
  controls.innerHTML = "<tr><th>prstenec</th><th>pootočení</th><th></th>" + rays.map((angle, index) => `<th style="color: ${inks[index % inks.length]}">čára ${index + 1}: <span id="at-${index}"></span></th>`).join("") + "</tr>" + Object.keys(names).map(key =>
    `<tr><td>${names[key]}</td><td id="angle-${key}"></td><td>` +
    (inner.includes(key) ? [["− čtvrt", -90], ["− místo", -step], ["+ místo", step], ["+ čtvrt", 90]].map(([label, by]) => `<button data-key="${key}" data-by="${by}">${label}</button>`).join("") : "stojí") +
    "</td>" + rays.map((angle, index) => `<td class="read" id="read-${key}-${index}"></td>`).join("") + "</tr>").join("");
  draw();
}

document.getElementById("madeUp").innerHTML = data.madeUp.map(glyph => `<option>${glyph}</option>`).join("");
document.getElementById("sample").innerHTML = "<option value=''>(vlastní)</option>" + Object.keys(data.samples).map(locus => `<option>${locus}</option>`).join("");

function carried(key) {
  return inner.includes(key) ? inner : [];
}

function draw() {
  for (const key of Object.keys(names)) {
    for (const id of [key, `${key}-labels`]) document.getElementById(id).style.transform = `rotate(${turn[key]}deg)`;
    document.getElementById(`angle-${key}`).textContent = `${norm(turn[key]).toFixed(1)}° (${(turn[key] / step).toFixed(1)} místa)`;
    rays.forEach((angle, index) => { document.getElementById(`read-${key}-${index}`).textContent = standing(key, angle, turn[key]) + (across[index] ? " ↔ " + standing(key, angle + 180, turn[key]) : ""); });
  }
  rays.forEach((angle, index) => {
    document.getElementById(`ray-${index}`).style.transform = `rotate(${angle}deg)`;
    document.getElementById(`at-${index}`).textContent = `${angle.toFixed(1)}°` + (across[index] ? ` a ${norm(angle + 180).toFixed(1)}°` : "");
  });
  ray.value = rays[0];
  quarters.style.display = quartered.checked ? "" : "none";
  for (const key of ["sheet", ...Object.keys(names)]) {
    const layer = document.getElementById(`on-${key}`);
    layer.setAttribute("transform", `rotate(${turn[key] || 0})`);
    layer.innerHTML = strokes.filter(stroke => stroke.key === key).map(stroke =>
      `<polyline stroke="${stroke.ink}" points="${(stroke.points.length > 1 ? stroke.points : [stroke.points[0], stroke.points[0]]).map(point => point.join(",")).join(" ")}"/>`).join("");
  }
  readOut();
}

function keep() {
  localStorage.setItem("f57v_kolo", JSON.stringify({turn, rays, across, strokes, notes: notes.value, quartered: quartered.checked}));
}

function readOut() {
  const from = document.getElementById("from").value;
  const read = reading(document.getElementById("voynich").value, document.getElementById("mode").value, from, turn, rays[0]);
  const others = Object.keys(data.items).filter(key => key !== from);
  const cell = (row, key) => row.angle === null ? "–" : row.read[key];
  const line = key => read.map(row => (row.opens && row.index ? "&nbsp;| " : "") + cell(row, key)).join(" ");
  document.getElementById("lines").innerHTML = `<tr><td>vstup</td><td class="read">${read.map(row => (row.opens && row.index ? "&nbsp;| " : "") + row.token).join(" ")}</td></tr>` +
    others.map(key => `<tr><td>${names[key]}</td><td class="read">${line(key)}</td></tr>`).join("");
  document.getElementById("readout").innerHTML = "<tr><th>slovo</th><th>znak</th><th>úhel</th>" + others.map(key => `<th>${names[key]}</th>`).join("") + "</tr>" +
    read.map(row => `<tr><td>${row.opens ? row.word : ""}</td><td class="read">${row.token}</td><td>${row.angle === null ? "není" : row.angle.toFixed(0) + "°"}</td>` + others.map(key => `<td class="read">${cell(row, key)}</td>`).join("") + "</tr>").join("");
}

function write() {
  const options = {quarter: Number(document.getElementById("quarter").value), madeUp: document.getElementById("madeUp").value, turning: document.getElementById("turning").value, second: document.getElementById("second").value};
  rows = encode(document.getElementById("sentence").value, options);
  rows.forEach(row => { row.quarter = options.quarter; });
  const lines = [];
  rows.forEach(row => { if (row.first) lines.push([]); lines[lines.length - 1].push(row.word); });
  document.getElementById("written").innerHTML = lines.map(line => line.join(" ")).join("<br>");
  out.innerHTML = "<tr><th>jednotka</th><th>vnitřní kolo stojí na</th><th>pootočení kola slov</th><th>z kola</th><th>začátek</th><th>napsáno</th></tr>" + rows.map((row, index) =>
    `<tr data-index="${index}" class="${row.first ? "first" : ""}"><td>${row.unit}</td><td>${row.state} (${row.place + 1}. místo řady)${row.first ? ", vymyšlený znak" : ""}</td><td>${row.turned}</td><td>${row.rest}</td><td>${row.start || "–"}</td><td><b>${row.word}</b></td></tr>`).join("");
}

function place(event) {
  const box = wheel.getBoundingClientRect();
  const x = event.clientX - box.left - box.width / 2;
  const y = event.clientY - box.top - box.height / 2;
  return [Math.hypot(x, y) / (box.width / 2) * __OUTER__, Math.atan2(x, -y) * 180 / Math.PI];
}

function turning(key, from) {
  const before = Object.assign({}, turn);
  return (radius, angle) => { for (const name of carried(key)) turn[name] = before[name] + angle - from; };
}

function swinging(index, from) {
  const before = rays[index];
  return (radius, angle) => { rays[index] = norm(before + angle - from); };
}

function drawing(key, radius, angle) {
  const stroke = {key, ink: document.getElementById("ink").value, points: []};
  const longer = (radius, angle) => { stroke.points.push(spot(radius, angle - (turn[key] || 0))); };
  strokes.push(stroke);
  longer(radius, angle);
  return longer;
}

function taken(radius, angle) {
  const mouse = document.getElementById("mouse").value;
  const key = Object.keys(cuts).find(name => radius >= cuts[name][0] && radius < cuts[name][1]);
  if (mouse !== "turn") return drawing(mouse === "ring" && key ? key : "sheet", radius, angle);
  const ends = rays.flatMap((end, index) => across[index] ? [[end, index], [end + 180, index]] : [[end, index]]);
  return inner.includes(key) ? turning(key, angle) : swinging(ends[nearest(ends.map(end => end[0]), angle)][1], angle);
}

let held = null;
stage.addEventListener("pointerdown", event => {
  const switched = event.target.closest(".through");
  if (switched) {
    across[switched.dataset.index] = !across[switched.dataset.index];
    layOut();
    return;
  }
  held = taken(...place(event));
  stage.setPointerCapture(event.pointerId);
  draw();
});
stage.addEventListener("pointermove", event => {
  if (!held) return;
  held(...place(event));
  draw();
});
stage.addEventListener("pointerup", () => { held = null; });
stage.addEventListener("pointercancel", () => { held = null; });
controls.addEventListener("click", event => {
  const button = event.target.closest("button");
  if (!button) return;
  for (const key of carried(button.dataset.key)) turn[key] += Number(button.dataset.by);
  draw();
});
out.addEventListener("click", event => {
  const line = event.target.closest("tr[data-index]");
  if (!line) return;
  const row = rows[Number(line.dataset.index)];
  const sign = data.items.prstenec2[row.quarter * data.row.length + row.place];
  rays[0] = norm(sign[1] + norm(sign[2] - sign[1]) / 2);
  draw();
  wheel.scrollIntoView({behavior: "smooth"});
});
document.getElementById("reset").addEventListener("click", () => { for (const key in turn) turn[key] = 0; draw(); });
document.getElementById("view").addEventListener("change", event => { wheel.className = event.target.value; });
document.getElementById("mouse").addEventListener("change", event => { stage.className = event.target.value === "turn" ? "" : "draws"; });
document.getElementById("undo").addEventListener("click", () => { strokes.pop(); draw(); });
document.getElementById("wipe").addEventListener("click", () => { strokes.length = 0; draw(); });
document.getElementById("addRay").addEventListener("click", () => { rays.push(norm(rays[rays.length - 1] + 90)); across.push(false); layOut(); });
document.getElementById("dropRay").addEventListener("click", () => { if (rays.length > 1) { rays.pop(); across.pop(); } layOut(); });
document.getElementById("leafScan").addEventListener("change", event => {
  const picture = document.getElementById("leafPicture");
  picture.src = "__LEAF_PICTURE__";
  picture.hidden = !event.target.checked;
});
quartered.addEventListener("change", draw);
ray.addEventListener("input", () => { rays[0] = Number(ray.value); draw(); });
window.addEventListener("pagehide", keep);
for (const id of ["voynich", "mode", "from"]) document.getElementById(id).addEventListener("input", readOut);
document.getElementById("sample").addEventListener("change", event => {
  if (event.target.value) document.getElementById("voynich").value = data.samples[event.target.value];
  readOut();
});
for (const id of ["sentence", "quarter", "madeUp", "turning", "second"]) document.getElementById(id).addEventListener("input", write);
layOut();
write();
</script>
</body>
</html>
"""


def main() -> None:
    FOLDER.mkdir(parents=True, exist_ok=True)
    items = reading.joined(ring_items())
    cut_scan()
    for ring in (1, 2, 3, 4):
        (FOLDER / f"prstenec{ring}.svg").write_text(drawn_ring(f"prstenec{ring}", items[f"prstenec{ring}"]))
    (FOLDER / "stred.svg").write_text(drawn_centre())
    for name in CUTS:
        (FOLDER / f"{name}_popisky.svg").write_text(labels_layer(name, items))

    core = CORE.replace("__DATA__", json.dumps({"items": items, **device_data()}, ensure_ascii=False))
    layers = "".join(f'<div class="ring" id="{name}"><img class="scan" src="{name}.webp" alt=""><img class="drawn" src="{name}.svg" alt=""></div>' for name in CUTS)
    layers += "".join(f'<div class="ring labels" id="{name}-labels"><img src="{name}_popisky.svg" alt=""></div>' for name in CUTS)
    page = PAGE.replace("__LAYERS__", layers).replace("__CORE__", core).replace("__NAMES__", json.dumps(NAMES, ensure_ascii=False))
    page = page.replace("__CUTS__", json.dumps(CUTS)).replace("__OUTER__", str(OUTER)).replace("__SENTENCE__", SENTENCE)
    page = page.replace("__VOYNICH__", next(iter(samples().values())))
    page = page.replace("__WIDTH__", str(2 * OUTER)).replace("__HUB__", str(HUB)).replace("__SHEETS__", "".join(f'<g id="on-{name}"></g>' for name in (*CUTS, "sheet")))
    page = page.replace("__LEAF__", leaf_rows()).replace("__LEAF_PICTURE__", LEAF_PICTURE)
    page = page.replace("__WORD_INK__", WORD_INK).replace("__MARKED_INK__", MARKED_INK).replace("__NUMBERED__", reading.NUMBERED)
    (FOLDER / "index.html").write_text(page)
    try_core(core)
    print(f"written: {FOLDER / 'index.html'}, {len(CUTS)} cuts of the scan and {len(CUTS)} drawings")


def ring_items() -> dict[str, list[tuple[str, float, float]]]:
    with RINGS_TABLE.open() as table:
        rows = list(csv.DictReader(table, delimiter="\t"))
    return {f"prstenec{ring}": [(row["text"], float(row["uhel_zacatku"]), float(row["uhel_konce"])) for row in rows if row["prstenec"] == str(ring)] for ring in (1, 2, 3, 4)}


def cut_scan() -> None:
    scan = Image.open(SCAN).convert("RGBA")
    square = scan.crop((CENTRE[0] - OUTER, CENTRE[1] - OUTER, CENTRE[0] + OUTER, CENTRE[1] + OUTER))
    for name, (inner, outer) in CUTS.items():
        mask = Image.new("L", square.size, 0)
        pen = ImageDraw.Draw(mask)
        pen.ellipse((OUTER - outer, OUTER - outer, OUTER + outer, OUTER + outer), fill=255)
        pen.ellipse((OUTER - inner, OUTER - inner, OUTER + inner, OUTER + inner), fill=0)
        layer = square.copy()
        layer.putalpha(mask)
        layer.resize((SIDE, SIDE), Image.LANCZOS).save(FOLDER / f"{name}.webp", quality=82)


def drawn_ring(name: str, items: list[tuple[str, float, float]]) -> str:
    inner, outer = CUTS[name]
    middle = (inner + outer) / 2
    shapes = [band(inner, outer)]
    for number, (text, start, end) in enumerate(items):
        span = (end - start) % 360
        shapes.append(f'<path id="a{number}" d="{arc(middle - 12, start - 6, start + span + 6)}" fill="none"/>')
        numbered = text.startswith("@")
        marked = is_mark(name, text)
        colour = reading.NUMBERED if numbered else reading.MARKED if marked else "#111111"
        shown = reading.named(text).replace("@", "").replace(";", "")
        size = 14 if numbered else 21 if marked else 19
        shapes.append(f'<text font-family="monospace" font-size="{size}" fill="{colour}"><textPath href="#a{number}" startOffset="50%" text-anchor="middle">{shown}</textPath></text>')
    if name == "prstenec1":
        word, angle, radius = OUTSIDE
        shapes.append(f'<path id="outside" d="{arc(radius, angle - 12, angle + 12)}" fill="none"/>')
        shapes.append(f'<text font-family="monospace" font-size="19" fill="#111111"><textPath href="#outside" startOffset="50%" text-anchor="middle">{word}</textPath></text>')
    return svg(shapes)


def drawn_centre() -> str:
    shapes = [band(0, CUTS["stred"][1]), f'<circle cx="{SIDE / 2}" cy="{SIDE / 2}" r="{60 * SCALE:.1f}" fill="none" stroke="#777"/>']
    for angle, label in f57v_drawing.FIGURES:
        x, y = point(330, angle)
        shapes.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="16" fill="#777" text-anchor="middle">{label}</text>')
    for number, (text, start, end, radius) in enumerate(f57v_drawing.ALONG):
        shapes.append(f'<path id="c{number}" d="{arc(radius, start - 8, end + 8)}" fill="none"/>')
        shapes.append(f'<text font-family="monospace" font-size="19" fill="#111"><textPath href="#c{number}" startOffset="50%" text-anchor="middle">{reading.CENTRE.get(text, text)}</textPath></text>')
    for number, (text, angle, start, end) in enumerate(f57v_drawing.RAYS):
        (x1, y1), (x2, y2) = point(start - 20, angle), point(end + 20, angle)
        shapes.append(f'<path id="r{number}" d="M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}" fill="none"/>')
        shapes.append(f'<text font-family="monospace" font-size="19" fill="#111"><textPath href="#r{number}" startOffset="50%" text-anchor="middle">{reading.CENTRE.get(text, text)}</textPath></text>')
    return svg(shapes)


def labels_layer(name: str, items: dict[str, list[reading.Item]]) -> str:
    """
    The readings of one layer of the wheel on a clear ground, to lie over the scan and turn with the layer:
    the labels of a ring stand in the blank band just outside its ink, those of the centre beside its
    inscriptions, and the word outside the circle goes with the first ring.
    """
    if name == "stred":
        return svg_over_scan(centre_labels())

    shapes = [shape for number, (text, start, end) in enumerate(items[name]) for shape in label_shapes(f"{name}{number}", text, start, end, LABELS[name], is_mark(name, text), reading.doubted(name, (text, start, end)))]
    if name == "prstenec1":
        shapes += label_shapes("outside", OUTSIDE[0], OUTSIDE_ANGLE - 5, OUTSIDE_ANGLE + 5, OUTSIDE_LABEL, False)

    return svg_over_scan(shapes)


def label_shapes(key: str, text: str, start: float, end: float, radius: float, marked: bool, doubted: bool = False) -> list[str]:
    """
    The reading of one item written along the circle of `radius` on the ray of the item, in points of the scan:
    marks red, words blue, signs written by a number in a colour of their own, all with a white edge. A label
    wider than the ink of its item (a letter of the fixed-width face is WIDE of its size) is set smaller, so
    that it does not run into the label next to it. A doubted reading has a green question mark after it.
    """
    span = (end - start) % 360
    (x1, y1), (x2, y2) = at(radius, start - 8), at(radius, start + span + 8)
    numbered = "@" in text
    colour = reading.NUMBERED if numbered else MARKED_INK if marked else WORD_INK
    shown = reading.named(text).replace("@", "").replace(";", "")
    room = math.radians(span) * radius + ROOM
    size = min(LETTER * 0.72 if numbered else LETTER, room / (WIDE * len(shown)))
    path = f'<path id="{key}" d="M {x1:.1f} {y1:.1f} A {radius} {radius} 0 0 1 {x2:.1f} {y2:.1f}" fill="none"/>'
    shapes = [path] + [
        f'<text font-family="DejaVu Sans Mono, monospace" font-weight="bold" font-size="{size:.0f}" {edge}><textPath href="#{key}" startOffset="50%" text-anchor="middle">{shown}</textPath></text>'
        for edge in ('stroke="#ffffff" stroke-width="11" stroke-linejoin="round" fill="#ffffff"', f'fill="{colour}"')
    ]
    if doubted:
        beside = start + span / 2 + math.degrees((WIDE * size * (len(shown) + 1) / 2 + 4) / radius)
        (x1, y1), (x2, y2) = at(radius, beside - 6), at(radius, beside + 6)
        shapes.append(f'<path id="{key}q" d="M {x1:.1f} {y1:.1f} A {radius} {radius} 0 0 1 {x2:.1f} {y2:.1f}" fill="none"/>')
        shapes += [
            f'<text font-family="DejaVu Sans Mono, monospace" font-weight="bold" font-size="{size:.0f}" {edge}><textPath href="#{key}q" startOffset="50%" text-anchor="middle">?</textPath></text>'
            for edge in ('stroke="#ffffff" stroke-width="11" stroke-linejoin="round" fill="#ffffff"', f'fill="{reading.DOUBT}"')
        ]

    return shapes


def centre_labels() -> list[str]:
    shapes = []
    for number, (text, ink, where, apart) in enumerate(CENTRE_INK):
        shapes.append(f'<path id="centre{number}" d="{beside(ink, where, apart)}" fill="none"/>')
        shapes += lettered(f"centre{number}", reading.CENTRE.get(text, text))

    return shapes


def beside(ink: tuple[tuple[float, float], ...], side: str, apart: float) -> str:
    """
    A path beside an inscription of the centre: through three points of its ink (angle and distance from the
    centre, read off the scan in the order of reading), moved `apart` points to the side named (toward the
    centre, away from it, clockwise or anticlockwise) and made a little longer at both ends.
    """
    points = [at(radius, angle) for angle, radius in ink]
    (x1, y1), (x3, y3) = points[0], points[-1]
    length = math.hypot(x3 - x1, y3 - y1)
    along = ((x3 - x1) / length, (y3 - y1) / length)
    best = None
    for sign in (1, -1):
        normal = (-along[1] * sign, along[0] * sign)
        mx, my = points[1][0] + normal[0] * apart, points[1][1] + normal[1] * apart
        radius = math.hypot(mx - OUTER, my - OUTER)
        angle = (math.degrees(math.atan2(mx - OUTER, OUTER - my)) - ink[1][0] + 180) % 360 - 180
        score = {"in": -radius, "out": radius, "cw": angle, "ccw": -angle}[side]
        if best is None or score > best[0]:
            best = (score, normal)

    normal = best[1]
    moved = [(x + normal[0] * apart, y + normal[1] * apart) for x, y in points]
    (sx, sy), (mx, my), (ex, ey) = moved
    sx, sy, ex, ey = sx - along[0] * LONGER, sy - along[1] * LONGER, ex + along[0] * LONGER, ey + along[1] * LONGER
    cx, cy = 2 * mx - (sx + ex) / 2, 2 * my - (sy + ey) / 2
    return f"M {sx:.1f} {sy:.1f} Q {cx:.1f} {cy:.1f} {ex:.1f} {ey:.1f}"


def lettered(path: str, text: str) -> list[str]:
    """
    A word of the centre of the wheel written along a path, blue with a white edge.
    """
    return [
        f'<text font-family="DejaVu Sans Mono, monospace" font-weight="bold" font-size="{INNER}" {edge}><textPath href="#{path}" startOffset="50%" text-anchor="middle">{text}</textPath></text>'
        for edge in ('stroke="#ffffff" stroke-width="11" stroke-linejoin="round" fill="#ffffff"', f'fill="{WORD_INK}"')
    ]


def at(radius: float, angle: float) -> tuple[float, float]:
    turn = math.radians(angle)
    return OUTER + radius * math.sin(turn), OUTER - radius * math.cos(turn)


def svg_over_scan(shapes: list[str]) -> str:
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {2 * OUTER} {2 * OUTER}">' + "".join(shapes) + "</svg>"


def is_mark(name: str, text: str) -> bool:
    return len(corpus.glyphs_of(text, False)) == 1 or (name, text) in reading.RED


def band(inner: float, outer: float) -> str:
    centre = SIDE / 2
    ring = f"M {centre - outer * SCALE:.1f} {centre} a {outer * SCALE:.1f} {outer * SCALE:.1f} 0 1 0 {2 * outer * SCALE:.1f} 0 a {outer * SCALE:.1f} {outer * SCALE:.1f} 0 1 0 {-2 * outer * SCALE:.1f} 0 Z"
    hole = f"M {centre - inner * SCALE:.1f} {centre} a {inner * SCALE:.1f} {inner * SCALE:.1f} 0 1 0 {2 * inner * SCALE:.1f} 0 a {inner * SCALE:.1f} {inner * SCALE:.1f} 0 1 0 {-2 * inner * SCALE:.1f} 0 Z" if inner else ""
    return f'<path d="{ring} {hole}" fill="#fbf7ee" fill-rule="evenodd" stroke="#999" stroke-width="1"/>'


def arc(radius: float, start: float, end: float) -> str:
    (x1, y1), (x2, y2) = point(radius, start), point(radius, end)
    large = 1 if (end - start) % 360 > 180 else 0
    return f"M {x1:.1f} {y1:.1f} A {radius * SCALE:.1f} {radius * SCALE:.1f} 0 {large} 1 {x2:.1f} {y2:.1f}"


def point(radius: float, angle: float) -> tuple[float, float]:
    turn = math.radians(angle)
    return SIDE / 2 + radius * SCALE * math.sin(turn), SIDE / 2 - radius * SCALE * math.cos(turn)


def svg(shapes: list[str]) -> str:
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIDE} {SIDE}">' + "".join(shapes) + "</svg>"


def device_data() -> dict:
    text = corpus.paragraphs(metrics.LAYERS["written"], language="B")
    rests = Counter(device_tables.rest_of(word) for paragraph in text for line in paragraph for word in line if device_tables.rest_of(word))
    units = device_text.units_of(device_text.PLAIN["latin"].read_text().split(), "syllable")
    starts = {f"{end}|{head}": [["".join(start), times] for start, times in cell.most_common()] for (end, head), cell in device_tables.start_table(text).items()}
    return {
        "ring": ["".join(rest) for rest, _ in rests.most_common(RING_WORDS)],
        "places": {unit: place for place, (unit, _) in enumerate(Counter(units).most_common())},
        "starts": starts,
        "row": [reading.READ.get(("prstenec2", sign), sign) for sign in device_text.ROW],
        "madeUp": list(device_text.MADE_UP),
        "line": device_text.LINE,
        "samples": samples(),
    }


def samples() -> dict[str, str]:
    pages = labels.read()
    return {line.locus: " ".join("".join(word) for word in line.words) for name in SAMPLE_PAGES for line in [line for line in pages[name].lines if line.kind.startswith("P")][:SAMPLE_LINES]}


def leaf_rows() -> str:
    """
    The leaf f66r as the rows of a table, from the print of f66r_figure.py: a row of its table has the number
    of the line, the word of the first column, the sign of the second and then the words of the line. A row
    of PARAGRAPH_OPENS opens a paragraph of the leaf.
    """
    printed = LEAF_PRINT.read_text().split("### Přepis listu")[1].split("\n\n")[1].splitlines()[2:]
    rows = []
    for row in printed:
        number, word, sign, *line = [cell.strip().strip("`").replace("\\|", "|") for cell in row.strip().removeprefix("|").removesuffix("|").split(" | ")]
        opens = ' class="opens"' if number in PARAGRAPH_OPENS else ""
        rows.append(f'<tr{opens}><td class="word">{word}</td><td class="{"numbered" if sign.isdigit() else "sign"}">{sign}</td><td>{" ".join(cell for cell in line if cell)}</td></tr>')

    return "".join(rows)


def try_core(core: str) -> None:
    engine = quickjs.Context()
    engine.eval(core)
    assert engine.eval('syllables("gallia").join("-")') == "gal-lia"
    assert engine.eval('standing("prstenec2", 310, 0)') == "o"
    assert engine.eval('standing("prstenec2", 310 + 90, 90)') == "o"
    assert engine.eval('standing("prstenec1", 316, 0)') == "saly"
    assert engine.eval('standing("prstenec1", 276, 0)') == "dydas"
    assert engine.eval('data.items.prstenec2.filter(item => item[0] === "e").length') == 4
    assert engine.eval("nearest([305, 35, 125], 350)") == 0
    assert engine.eval("nearest([305, 35, 125], 5)") == 1
    assert engine.eval('bounds().map(bound => bound.toFixed(1)).join(" ")') == "304.3 44.7 134.1 219.1"
    assert engine.eval('spot(1000, 90).join(" ")') == "1000 0"
    assert engine.eval('spot(1000, 180).join(" ")') == "0 1000"
    for second in ("dealt", "rule", "none"):
        written = engine.eval(f'encode({json.dumps(SENTENCE)}, {{quarter: 1, madeUp: "y", turning: "full", second: "{second}"}}).map(row => row.word).join(" ")')
        print(f"  {second}: {written}")
    turns = "{prstenec1: 0, prstenec2: 0, prstenec3: 0, prstenec4: 0}"
    assert engine.eval(f'reading("daiin", "glyph", "prstenec2", {turns}, 305).map(row => row.token).join(" ")') == "d a ii n"
    assert engine.eval(f'reading("daiin", "glyph", "prstenec2", {turns}, 305)[1].angle') is None
    assert engine.eval(f'reading("okal", "last", "prstenec2", {turns}, 305)[0].token') == "l"
    assert engine.eval(f'reading("daiin", "word", "prstenec3", {turns}, 305)[0].angle') is not None
    assert engine.eval(f'reading("saly saiin", "word", "prstenec1", {turns}, 305).every(row => row.angle !== null)')
    assert engine.eval(f'reading("sh", "glyph", "prstenec3", {turns}, 305)[0].angle') is not None
    still = engine.eval(f'reading("qokal dar", "glyph", "prstenec2", {turns}, 305).map(row => row.read.prstenec1).join("/")')
    turned = engine.eval('reading("qokal dar", "glyph", "prstenec2", {prstenec1: 40, prstenec2: 0, prstenec3: 0, prstenec4: 0}, 305).map(row => row.read.prstenec1).join("/")')
    assert still != turned
    print(f"  reading of qokal dar on ring 1: {still}; with ring 1 turned by 40: {turned}")
    assert engine.eval('encode("", {quarter: 0, madeUp: "y", turning: "small", second: "rule"}).length') == 0
    assert engine.eval('encode("xyzzy qwrtp", {quarter: 3, madeUp: "d", turning: "small", second: "dealt"}).length') > 0


if __name__ == "__main__":
    main()
