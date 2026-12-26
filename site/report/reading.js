// A reading from its 7 digits: the six lines as they were thrown, from the
// bottom, each 6 to 9, and whose words they are in, 1 to 3. The cartridge's QR
// code carries the same digits (src/qr.inc, tools/qr.py).
import D from "./data.js";

export const voices = D.voices.map((v) => v.name);

export const link = (lines, voice = 0) => lines.join("") + (voice + 1);

// { lines, voice }, or null if no cartridge could have thrown it
export function parse(t) {
  if (typeof t !== "string" || !/^[6-9]{6}[1-3]$/.test(t)) return null;
  return { lines: [...t.slice(0, 6)].map(Number), voice: +t[6] - 1 };
}

// A figure: its number, its names, its halves, and its lines as solid (true) or broken, from the bottom
function figure(solid) {
  const [low, up] = [0, 3].map((k) => solid[k] + 2 * solid[k + 1] + 4 * solid[k + 2]);
  const at = D.halves.indexOf(`${low}${up}`);
  return { at, number: at + 1, name: D.names[at], chinese: D.chinese[at], low, up, halves: `${D.half[up]} above, ${D.half[low].toLowerCase()} below`, solid: solid.map(Boolean) };
}

// What it says: { first: { ...figure, words }, lines: [{ line, from, words }], then: { ...figure, words } or null }
export function tell(t) {
  const { lines, voice } = parse(t), says = D.voices[voice].says;
  const a = figure(lines.map((v) => v & 1)), moving = lines.map((v, i) => [v, i]).filter(([v]) => v === 6 || v === 9);
  const b = moving.length ? figure(lines.map((v) => (v === 6 ? 1 : v === 9 ? 0 : v & 1))) : null;
  return { first: { ...a, words: says[a.at][0], moving: moving.map(([, i]) => i) },
    lines: moving.map(([v, i]) => ({ line: i + 1, from: v === 9 ? "solid, turning broken" : "broken, turning solid", words: says[a.at][2 + i] })),
    then: b && { ...b, words: says[b.at][1], moving: [] } };
}
