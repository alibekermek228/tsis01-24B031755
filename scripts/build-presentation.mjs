import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/(\w:)/, '$1')), '..');
const runtimeModules = 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1205-35-0_26.1205.35.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules';
const { Presentation, PresentationFile } = await import(pathToFileURL(path.join(runtimeModules, '@oai/artifact-tool/dist/artifact_tool.mjs')).href);
const presentation = Presentation.create({ slideSize: { width: 1280, height: 720 } });
const dark = '#090909';
const white = '#FFFFFF';
const gray = '#A9A9A9';

function text(slide, name, value, x, y, w, h, size, color, bold = false) {
  const shape = slide.shapes.add({
    name,
    geometry: 'textbox',
    position: { left: x, top: y, width: w, height: h },
    fill: 'none',
    line: { style: 'solid', fill: 'none', width: 0 },
  });
  shape.text = value;
  shape.text.style = { fontFamily: 'Arial', fontSize: size, color, bold };
  return shape;
}

function rule(slide, x, y, w, color = '#484848') {
  slide.shapes.add({ geometry: 'rect', position: { left: x, top: y, width: w, height: 2 }, fill: color, line: { style: 'solid', fill: 'none', width: 0 } });
}

function body(title, subtitle, number) {
  const slide = presentation.slides.add();
  slide.background.fill = dark;
  text(slide, 'Title', title, 72, 68, 1120, 74, '34pt', white, true);
  text(slide, 'Subtitle', subtitle, 74, 154, 1100, 50, '17pt', gray);
  text(slide, 'Slide number', String(number).padStart(2, '0'), 1154, 654, 54, 30, '13pt', '#777777');
  return slide;
}

let slide = presentation.slides.add();
slide.background.fill = dark;
text(slide, 'Kicker', 'TSIS 01  /  SOFTWARE ENGINEERING', 72, 70, 1000, 30, '14pt', '#929292');
rule(slide, 72, 185, 1136, '#555555');
text(slide, 'Title', 'ALIBEK\nYERMEKULY', 72, 215, 1050, 190, '58pt', white, true);
text(slide, 'Subtitle', 'Personal portfolio website', 74, 430, 850, 50, '23pt', '#D0D0D0');
text(slide, 'Student details', '24B031755    Tue, 16 - 19', 74, 600, 800, 40, '17pt', '#929292');
slide.speakerNotes.text = 'Personal portfolio for TSIS 01. Student: Yermekuly Alibek, 24B031755.';

slide = body('The portfolio', 'One page, eight sections, three complete languages', 2);
text(slide, 'Profile heading', 'PROFILE', 74, 265, 440, 40, '15pt', gray, true);
text(slide, 'Profile', 'Third-year Information Systems student at KBTU\nGymnasium No. 35, Almaty\nAlgorithms, databases, networks and OOP', 74, 318, 530, 220, '20pt', '#F1F1F1');
text(slide, 'Sections heading', 'SITE SECTIONS', 670, 265, 460, 40, '15pt', gray, true);
text(slide, 'Sections', 'Intro  /  Education  /  Subjects  /  Activities\nProjects  /  Plans  /  Contact  /  Privacy', 670, 318, 520, 170, '20pt', '#F1F1F1');
text(slide, 'Selected projects', 'Download Service  /  NomadTrips  /  Dexis', 670, 472, 520, 45, '17pt', '#C8C8C8');
text(slide, 'Language note', 'Kazakh, Russian and English content changes in place.', 74, 574, 1060, 45, '18pt', '#C8C8C8');
slide.speakerNotes.text = 'Source: src/content.js, docs/01_requirements.md and project links in README.md.';

slide = body('Technical design', 'Static files keep deployment simple and the source easy to inspect', 3);
const components = [
  ['HTML', 'Semantic sections and links'],
  ['CSS', 'Responsive monochrome layout'],
  ['Content', 'One dictionary for kk, ru, en'],
  ['JavaScript', 'Language, menu and form'],
];
components.forEach(([name, detail], i) => {
  const x = 74 + i * 286;
  rule(slide, x, 294, 254, white);
  text(slide, `Component ${i}`, name, x, 326, 250, 45, '22pt', white, true);
  text(slide, `Component detail ${i}`, detail, x, 390, 250, 116, '18pt', '#C9C9C9');
});
text(slide, 'Design note', "The form validates locally and opens the visitor's email application.", 74, 582, 1060, 46, '18pt', '#AFAFAF');
slide.speakerNotes.text = 'Source: src/index.html, src/style.css, src/content.js and src/app.js.';

slide = body('Two development iterations', 'Requirements and prototype first, then review and testing', 4);
text(slide, 'Iteration one', '01  STRUCTURE', 74, 275, 500, 52, '22pt', white, true);
text(slide, 'Iteration one detail', 'Requirements, privacy inventory, design diagrams, three-language content, navigation and project links.', 74, 342, 500, 210, '19pt', '#D0D0D0');
text(slide, 'Iteration two', '02  QUALITY', 666, 275, 500, 52, '22pt', white, true);
text(slide, 'Iteration two detail', 'Fixed a Kazakh mobile heading that overflowed. Added translated labels, visible focus and form validation. Checked links and logged results.', 666, 342, 500, 210, '19pt', '#D0D0D0');
slide.speakerNotes.text = 'Source: docs/01_requirements.md, docs/03_design.md and Git commit history.';

slide = body('Test results', 'Observed local and hosted results as of 6 December 2026', 5);
text(slide, 'Pass count', '19', 74, 282, 320, 144, '76pt', white, true);
text(slide, 'Pass label', 'PASS', 74, 426, 320, 46, '19pt', '#CFCFCF', true);
text(slide, 'Open count', '2', 490, 282, 320, 144, '76pt', white, true);
text(slide, 'Open label', 'OPEN OR BLOCKED', 490, 426, 400, 46, '19pt', '#CFCFCF', true);
text(slide, 'Open detail', 'Valid mailto draft and independent phone test remain open.', 74, 540, 1060, 92, '18pt', '#B8B8B8');
slide.speakerNotes.text = 'Source: docs/tests.csv, 21 test rows. FAIL means an unmet or unverified criterion.';

slide = body('Release status', 'Public source is available; production hosting still needs the account', 6);
text(slide, 'Repository heading', 'PUBLIC REPOSITORY', 74, 278, 1060, 42, '17pt', gray, true);
text(slide, 'Repository URL', 'github.com/alibekermek228/tsis01-24B031755', 74, 328, 1080, 65, '24pt', white);
  rule(slide, 74, 422, 1130);
text(slide, 'Next heading', 'BEFORE FINAL SUBMISSION', 74, 452, 1050, 42, '17pt', gray, true);
text(slide, 'Next steps', 'Collect the independent phone-test result, verify the mailto draft in a normal browser, and enter the v1.0 SHA in Microsoft Forms.', 74, 505, 1080, 126, '19pt', '#E0E0E0');
slide.speakerNotes.text = 'Source: docs/04_testing.md, docs/06_deployment.md and TSIS Submission Guide. Hosting and hosted checks are complete; these two tests remain open.';

const tmp = path.join(root, 'tmp', 'presentation');
await fs.mkdir(tmp, { recursive: true });
for (const [i, item] of presentation.slides.items.entries()) {
  const png = await presentation.export({ slide: item, format: 'png', scale: 1 });
  await fs.writeFile(path.join(tmp, `slide-${i + 1}.png`), new Uint8Array(await png.arrayBuffer()));
}
await (await PresentationFile.exportPptx(presentation)).save(path.join(tmp, 'candidate.pptx'));
console.log(path.join(tmp, 'candidate.pptx'));
