"use strict";
// Draw the slide that a slide.html link would show, without opening the page.
//   node scripts/render_slide_link.cjs "TI-004/title/why/name/next/..." out.png [theme.json]
// It runs slide.html's own drawing code on a local canvas, so the picture is the same slide.
// Japanese slides that the page holds itself need no network. Needs @napi-rs/canvas.
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { createCanvas } = require("@napi-rs/canvas");

async function main() {
  const [link, out, themeFile] = process.argv.slice(2);
  if (!link || !out) throw Error("Use: render_slide_link.cjs <text after #> out.png [theme.json]");
  if (fs.existsSync(out)) throw Error(out + " exists already. Choose a new name.");
  const theme = themeFile ? JSON.parse(fs.readFileSync(themeFile, "utf8")) : null;
  const html = fs.readFileSync(path.join(__dirname, "..", "slide.html"), "utf8");
  const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
  const made = [];
  const node = () => ({ style: { setProperty() {} }, textContent: "", className: "", children: [],
    after() {}, replaceChildren() {}, appendChild() {} });
  const els = {};
  const document = {
    documentElement: {}, body: node(), title: "",
    getElementById: id => id === "slide-context" ? null : (els[id] ||= node()),
    createElement: tag => {
      if (tag !== "canvas") return node();
      const c = createCanvas(1, 1);
      made.push(c);
      return c;
    },
  };
  const hash = "#" + encodeURI(link) + (theme ? "#theme=" + encodeURIComponent(JSON.stringify(theme)) : "");
  const env = { document, window: {}, location: { hash }, Intl, Math, Date, console,
    CSS: { supports: () => true }, getComputedStyle: () => ({ getPropertyValue: () => "" }),
    navigator: {}, fetch: async () => { throw Error("This slide needs the page: it is not held in slide.html"); } };
  env.globalThis = env;
  vm.runInNewContext(script, env, { timeout: 15000 });
  await new Promise(r => setTimeout(r, 200));
  const src = els.i && els.i.src;
  if (!src || !src.startsWith("data:image/png")) throw Error("No slide drawn: " + (els.p?.textContent || "unknown"));
  fs.writeFileSync(out, Buffer.from(src.split(",")[1], "base64"));
  console.log((els.p?.textContent || "") + "\nsaved " + out);
}
main().catch(e => { console.error(String(e.message || e)); process.exit(1); });
