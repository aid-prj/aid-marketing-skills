"use strict";
// Optional local drawing backend. The Python entry points validate the run and
// control records first. Only the two checked-in templates supply executable code.
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

async function render() {
  const kind = process.argv[2];
  if (!["brand-holotype", "perception-flow"].includes(kind)) throw Error("Unknown template");
  const { createCanvas } = require("@napi-rs/canvas");
  const filename = path.join(__dirname, "..", "skills", kind, "template", kind + "-sheet.html");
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
      (result.ok && (result.blank !== (data === null) ||
                     !result.png?.startsWith("data:image/png;base64,")))) {
    throw Error("Invalid template result");
  }
  process.stdout.write(JSON.stringify(result));
}
render().catch(error => {
  console.error(error.message);
  process.exitCode = 2;
});
