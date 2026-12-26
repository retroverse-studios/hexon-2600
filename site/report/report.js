// report.html: the digits after the # become the cartridge's reading, and readings are kept on a shelf in the browser.
import { parse, tell, link, voices } from "./reading.js";
import * as shelf from "./shelf.js";

const KEY = "hexon-2600-readings", $ = (id) => document.getElementById(id);
const valid = (t) => !!parse(t);
let box = null, shown = null;               // shown: { id, code, asked }
try { box = window.localStorage; } catch { /* a browser may refuse */ }

function el(tag, text, props) {             // text is always text: a question may hold anything
  const e = document.createElement(tag);
  if (text) e.textContent = text;
  return Object.assign(e, props);
}
function say(text, label, act) {
  const n = $("notice");
  n.replaceChildren(document.createTextNode(text));
  if (label) n.append(Object.assign(el("button", label, { type: "button" }), { onclick: () => { n.hidden = true; act(); } }));
  n.hidden = false;
}
const end = (s) => s + (/[.?!]$/.test(s) ? "" : ".");
const inside = (r) => { const t = tell(r.code); return `${t.first.name}` + (t.then ? `, turning into ${t.then.name.toLowerCase()}` : ""); };

// ---------------------------------------------------------------- the reading
function picture(f) {                       // the landscape, and the six lines over the same colours as on the cartridge
  const d = el("div", "", { className: "tv" });
  d.setAttribute("role", "img");
  d.setAttribute("aria-label", `${f.halves}. From the bottom: ${f.solid.map((s) => (s ? "solid" : "broken")).join(", ")}`);
  d.append(el("img", "", { src: `img/sky-${f.up}.png`, width: 160, height: 24, alt: "" }), el("img", "", { src: `img/ground-${f.low}.png`, width: 160, height: 24, alt: "" }));
  for (let i = 5; i >= 0; i--) {
    const half = i > 2 ? f.up : f.low;
    d.append(el("i", "", { className: `bar h${half} r${i % 3}${f.solid[i] ? " solid" : ""}${f.moving.includes(i) ? " glow" : ""}` }));
  }
  return d;
}
function card(over, f) {
  const s = el("section", "", { className: "figure" }), d = el("div");
  d.append(el("p", over, { className: "over" }), el("h2", `${f.number}. ${f.name}`), el("p", `${f.chinese}. ${f.halves}.`, { className: "also" }), el("p", end(f.words), { className: "says" }));
  s.append(picture(f), d);
  return s;
}
function draw() {
  const r = shown;
  $("report").hidden = !r;
  $("howto").hidden = !!r;
  if (!r) return;
  const t = tell(r.code);
  $("title").textContent = r.asked || "Your reading";
  document.title = `${r.asked || t.first.name}: HEXON for the Atari 2600`;
  $("asked").value = r.asked || "";
  const parts = [card("How things are", t.first)];
  if (t.then) {
    const s = el("section", "", { className: "moving" }), ol = el("ol");
    s.append(el("h2", t.lines.length > 1 ? "The lines that change" : "The line that changes"));
    t.lines.forEach((l) => { const li = el("li"); li.append(el("p", `Line ${l.line} from the bottom, ${l.from}`, { className: "over" }), el("p", end(l.words), { className: "says" })); ol.append(li); });
    s.append(ol);
    parts.push(s, card("What it is turning into", t.then));
  } else parts.push(el("p", "No line is changing. That is all of it.", { className: "none" }));
  $("parts").replaceChildren(...parts);
  $("voice").value = parse(r.code).voice;
  $("sharing").hidden = $("copying").hidden = false;
  $("copied").textContent = "";
  $("big").href = "https://hexon.retroverse.studio/#" + r.code;
}
voices.forEach((n, k) => $("voice").append(el("option", n, { value: k })));
$("voice").onchange = (e) => {              // the same coins, in other words: the link changes with it
  shown = { ...shown, asked: $("asked").value, code: link(parse(shown.code).lines, +e.target.value) };
  history.replaceState(null, "", "#" + shown.code);
  draw();
};

// ---------------------------------------------------------------- the shelf
function stock() {
  const all = box ? shelf.read(box, KEY).filter((r) => r && valid(r.code)) : [];
  $("none").hidden = all.length > 0;
  $("export").disabled = !all.length;
  $("list").replaceChildren(...all.map((r) => {
    const li = el("li"), d = el("div"), a = el("a", r.asked || inside(r), { href: "#" + r.code });
    a.onclick = (e) => { e.preventDefault(); open(r); };
    d.append(a, el("small", (r.asked ? inside(r) + ". " : "") + "Saved " + new Date(r.saved).toLocaleDateString()));
    const b = el("button", "Delete", { type: "button" });
    b.setAttribute("aria-label", "Delete " + (r.asked || inside(r)));
    b.onclick = () => {
      const gone = shelf.take(box, KEY, r.id);
      if (shown && shown.id === r.id) shown.id = null;
      stock();
      if (gone) say(`Deleted: ${r.asked || inside(r)}`, "Undo", () => { shelf.back(box, KEY, gone); if (shown && !shown.id && shown.code === r.code) shown.id = r.id; stock(); });
    };
    li.append(d, b);
    return li;
  }));
  return all;
}
function open(r) {
  shown = { ...r };
  history.pushState(null, "", "#" + r.code);
  $("notice").hidden = true;
  draw();
  scrollTo(0, 0);
  $("title").focus({ preventScroll: true });
}
function fromLink() {
  const t = location.hash.slice(1);
  shown = null;
  $("notice").hidden = true;
  if (/^\d+$/.test(t)) {
    if (valid(t)) shown = (box && shelf.read(box, KEY).find((r) => r.code === t)) || { id: null, code: t, asked: "" };
    else say("That link does not hold a reading this page knows. Try pointing the camera at the code again.");
  }
  draw();
}

$("keep").onsubmit = (e) => {
  e.preventDefault();
  try {
    shown = shelf.put(box, KEY, { ...shown, asked: $("asked").value });
    draw();
    stock();
    say("Saved on this device.");
  } catch { say("This browser will not store anything for this page, so the reading cannot be saved. You can still print it, or keep the link."); }
};
$("print").onclick = () => print();

// ---------------------------------------------------------------- real coins
const THROWS = [[7, "1 head, 2 tails"], [8, "2 heads, 1 tail"], [9, "3 heads"], [6, "3 tails"]];
["First throw, the bottom line", "Second", "Third", "Fourth", "Fifth", "Sixth, the top line"].forEach((n) => {
  const a = el("label", n), c = el("select");
  THROWS.forEach(([v, t]) => c.append(el("option", t, { value: v })));
  a.append(c);
  $("rows").append(a);
});
$("lay").onsubmit = (e) => {
  e.preventDefault();
  open({ id: null, code: link([...$("rows").querySelectorAll("select")].map((s) => +s.value), +$("voice").value || 0), asked: "" });
};

// ---------------------------------------------------------------- the archive
$("export").onclick = () => {
  const a = el("a", "", { download: `hexon-readings-${new Date().toISOString().slice(0, 10)}.json` });
  a.href = URL.createObjectURL(new Blob([shelf.pack(KEY, stock(), (r) => tell(r.code))], { type: "application/json" }));
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 10000);
};
$("import").onclick = () => $("file").click();
$("file").onchange = async () => {
  const f = $("file").files[0];
  $("file").value = "";
  if (!f) return;
  try {
    const n = shelf.merge(box, KEY, await f.text(), valid);
    stock();
    say(`${n.added} added` + (n.had ? `, ${n.had} already here` : "") + (n.bad ? `, ${n.bad} could not be read` : "") + ".");
  } catch { say("That file is not an archive from this page, or the browser will not store it. Nothing was changed."); }
};
addEventListener("hashchange", fromLink);
addEventListener("popstate", fromLink);
fromLink();
stock();

$("copy").addEventListener("click", () => {
  const link = location.origin + location.pathname + new URL($("big").href).hash;
  const say = (t) => { $("copied").textContent = t; };
  if (!navigator.clipboard) return say("Copy the address at the top of the browser.");
  navigator.clipboard.writeText(link).then(() => say("Copied."), () => say("Copy the address at the top of the browser."));
});
