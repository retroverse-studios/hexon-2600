// The web page's readings against the cartridge's Python, and the shelf that keeps them.
//   node tests/test_report.mjs [HOW MANY READINGS]
import { execFileSync } from "node:child_process";
import { existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { parse, tell, link } from "../site/report/reading.js";
import { put, take, back, read, merge, pack, MOST } from "../site/report/shelf.js";

const root = join(dirname(fileURLToPath(import.meta.url)), ".."), same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
let ok = true;
const say = (good, text) => { ok &&= good; console.log((good ? "  ok    " : "  FAIL  ") + text); };
const flat = (s) => s.toUpperCase();

const cases = JSON.parse(execFileSync("python3", ["tools/web_data.py", "--cases", process.argv[2] || "3000"], { cwd: root, maxBuffer: 1 << 28 }));
const wrong = cases.filter((c) => {
  const t = tell(c.code), r = parse(c.code);
  return !(t.first.number === c.number && flat(t.first.name) === c.name && flat(t.first.words) === c.now && link(r.lines, r.voice) === c.code
    && same(t.lines.map((l) => [l.line, flat(l.words)]), c.lines) && same(t.then && [t.then.number, flat(t.then.name), flat(t.then.words)], c.then));
});
say(!wrong.length, `${cases.length} readings: the figure, its words, the lines that change and what it turns into ${wrong.slice(0, 2).map((c) => c.code)}`);
say([0, 1, 2, 3, 4, 5, 6, 7].every((i) => ["sky", "ground"].every((n) => existsSync(join(root, "site/img", `${n}-${i}.png`)))), "every half has its picture");
say(["", "777777", "7777770", "7777774", "5777771", "77777711", "abc", null, 7777771].every((t) => !parse(t)) && parse("6789783").voice === 2, "readings no cartridge could throw are refused");

const box = { m: {}, getItem(k) { return this.m[k] ?? null; }, setItem(k, v) { this.m[k] = String(v); } }, valid = (t) => !!parse(t);
const a = put(box, "t", { code: "7777771", asked: " Cake? " }), b = put(box, "t", { code: "6789672" });
say(same(read(box, "t").map((r) => r.id), [b.id, a.id]) && a.asked === "Cake?", "saved readings are listed, the newest first");
put(box, "t", { ...a, asked: "More cake?" });
say(read(box, "t").length === 2 && read(box, "t").find((r) => r.id === a.id).asked === "More cake?", "saving again changes the one there");
const file = pack("t", read(box, "t"), (r) => tell(r.code)), gone = take(box, "t", a.id);
say(gone && read(box, "t").length === 1, "one is deleted");
back(box, "t", gone);
say(read(box, "t").length === 2 && read(box, "t")[1].id === a.id, "and put back where it was");
take(box, "t", a.id);
say(same(merge(box, "t", file, valid), { added: 1, had: 1, bad: 0 }) && read(box, "t").length === 2, "the archive brings it back, and nothing twice");
const evil = JSON.stringify({ reports: [{ id: 5, code: a.code }, { id: "x", code: "1111111" }, { id: "y", code: a.code, asked: "n".repeat(500), extra: "<b>" }, { id: "z" }, null] });
const got = merge(box, "t", evil, valid), y = read(box, "t").find((r) => r.id === "y");
say(got.added === 1 && got.bad === 4 && y.asked.length <= MOST && !("extra" in y), "an archive's bad lines are left out");
let threw = 0;
for (const t of ["not a file", "{}", "[]"]) try { merge(box, "t", t, valid); } catch { threw++; }
say(threw === 3, "a file that is not an archive is refused");
box.m.t = "broken{";
say(read(box, "t").length === 0, "storage that cannot be read is an empty shelf");
process.exit(ok ? 0 : 1);
