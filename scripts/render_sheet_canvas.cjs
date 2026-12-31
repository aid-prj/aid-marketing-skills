"use strict";
// Optional local drawing backend. The Python entry points validate the run and
// control records first. Only the checked-in templates listed below supply executable code.
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

// The sheets contain Japanese labels or credit, even with English input.
// Canvas may report nonzero text widths while painting spaces or missing-glyph boxes.
function prepareLocalType(createCanvas, data) {
  const { GlobalFonts } = require("@napi-rs/canvas");
  const probe = createCanvas(64, 64).getContext("2d");
  function draws(family, sample) {
    probe.font = "40px " + family;
    const pixels = character => {
      probe.clearRect(0, 0, 64, 64);
      probe.fillText(character, 4, 48);
      return Buffer.from(probe.getImageData(0, 0, 64, 64).data);
    };
    const missing = pixels("\u{10ffff}");
    for (const character of sample) {
      const ink = pixels(character);
      if (!ink.some(Boolean) || ink.equals(missing)) return false;
    }
    return true;
  }
  const sample = "あア図面";
  if (!GlobalFonts.families.some(item => item.family === "system-ui")) {
    const match = require("node:child_process").spawnSync(
      "fc-match", ["-f", "%{family[0]}", ":lang=ja"], {encoding: "utf8", timeout: 3000});
    const candidates = [match.stdout?.trim(), ...GlobalFonts.families.map(item => item.family)];
    const face = candidates.find(name => name && draws(name, sample));
    if (face) GlobalFonts.setAlias(face, "system-ui");
  }
  // Retain the supplied face first. Let the system cover characters it lacks.
  const font = data?.theme?.font;
  if (typeof font === "string" && font.trim() && !draws(font, sample)) {
    data.theme.font += ", system-ui";
  }
  return family => {
    const glyphs = new Set([...sample, ...(JSON.stringify(data).match(/[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}]/gu) || [])]);
    if (!draws(family, glyphs)) {
      throw Error("Japanese glyphs are missing. Install a compatible local font or supply one in the sheet theme.");
    }
  };
}

async function render() {
  const kind = process.argv[2];
  if (!["brand-holotype", "perception-flow", "strategic-syntax-model", "brand-syntax-model", "brand-holotype-loop"].includes(kind)) throw Error("Unknown template");
  const { createCanvas } = require("@napi-rs/canvas");
  const filename = path.join(__dirname, "..", "skills", kind.replace(/-loop$/, ""), "template", kind + "-sheet.html");
  const html = fs.readFileSync(filename, "utf8");
  const scripts = Array.from(html.matchAll(/<script>([\s\S]*?)<\/script>/g));
  if (scripts.length !== 1) throw Error("Expected one drawing script");
  const { data, query } = JSON.parse(fs.readFileSync(0, "utf8"));
  const element = () => ({ style: { setProperty() {} }, textContent: "" });
  const document = {
    body: element(), documentElement: element(), fonts: { ready: Promise.resolve() },
    getElementById: id => id === "data" ? { textContent: JSON.stringify(data) } : element(),
    createElement: tag => tag === "canvas" ? createCanvas(3508, 2480) : element()
  };
  const checkType = prepareLocalType(createCanvas, data);
  let family = "system-ui";
  document.body.style.setProperty = (key, value) => {
    if (key === "--font-primary") family = value;
  };
  const window = {};
  // No surrounding stylesheet in a local file. Use the template's own defaults.
  const env = {
    window, document, location: { search: query || "" }, URLSearchParams,
    getComputedStyle: () => ({ getPropertyValue: () => "" }),
    CSS: { supports: (key, value) => key === "font-family" &&
           typeof value === "string" && Boolean(value.trim()) && !/[;{}()]/.test(value) }
  };
  await vm.runInNewContext(scripts[0][1], env, { filename, timeout: 15000 });
  const result = window.RESULT;
  if (!result || typeof result.ok !== "boolean" ||
      (result.ok && (result.blank !== (data === null || data.blank === true) ||
                     !result.png?.startsWith("data:image/png;base64,")))) {
    throw Error("Invalid template result");
  }
  if (result.ok) checkType(family);
  process.stdout.write(JSON.stringify(result));
}
render().catch(error => {
  console.error(error.message);
  process.exitCode = 2;
});
