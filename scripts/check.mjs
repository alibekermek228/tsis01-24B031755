import fs from "node:fs";
import assert from "node:assert/strict";
import { content } from "../src/content.js";

const html = fs.readFileSync(new URL("../src/index.html", import.meta.url), "utf8");
const css = fs.readFileSync(new URL("../src/style.css", import.meta.url), "utf8");
const app = fs.readFileSync(new URL("../src/app.js", import.meta.url), "utf8");
const sections = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"];
const keys = [...html.matchAll(/data-i18n(?:-placeholder|-aria-label|-alt)?="([^"]+)"/g)].map(match => match[1]);
const baseKeys = Object.keys(content.en).sort();

for (const lang of ["kk", "ru", "en"]) {
  assert.deepEqual(Object.keys(content[lang]).sort(), baseKeys, `${lang} has different dictionary keys`);
  for (const key of keys) assert.ok(content[lang][key]?.trim(), `${lang} is missing ${key}`);
}
for (const section of sections) assert.ok(html.includes(`data-section="${section}"`), `missing ${section}`);
for (const lang of ["kk", "ru", "en"]) assert.ok(html.includes(`data-testid="lang-${lang}"`));
assert.ok(html.includes('data-testid="menu"'));
assert.ok(html.includes('<meta charset="utf-8">'));
assert.ok(html.includes('name="viewport"'));
assert.ok(!/<img\b/i.test(html), "No portrait image should be published");
assert.ok(!/portrait|bank centercredit|activity4/i.test(`${html}\n${css}\n${app}\n${JSON.stringify(content)}`), "Removed private content must not remain in source");
assert.ok(css.includes(":focus-visible"));
assert.ok(css.includes("@media(max-width:650px)"));
assert.ok(app.includes("document.documentElement.lang = next"));
assert.ok(!/https?:\/\//.test(css), "CSS must not fetch external assets");
assert.ok(!/http:\/\//.test(html), "public HTML must not include insecure assets");
console.log(`PASS: 3 languages, ${keys.length} translation references, 8 sections, selectors, metadata and source checks`);
