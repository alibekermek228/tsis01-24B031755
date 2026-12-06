import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/(\w:)/, '$1')), '..');
const skill = 'C:/Users/alibe/.codex/plugins/cache/openai-primary-runtime/presentations/26.1205.10035/skills/presentations';
const python = 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1205-35-0_26.1205.35.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe';
process.env.RUNTIME_NODE_MODULES = 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1205-35-0_26.1205.35.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules';
const { finalizePresentation } = await import(pathToFileURL(path.join(skill, 'container_tools/artifact_tool_utils.mjs')).href);
const staging = path.join(root, 'tmp', 'presentation');
await fs.mkdir(staging, { recursive: true });
const result = await finalizePresentation({
  workspaceDir: root,
  candidatePath: path.join(staging, 'candidate.pptx'),
  finalPath: path.join(root, 'submission', '05_presentation.pptx'),
  pythonExecutable: python,
  integrityValidatorPath: path.join(skill, 'container_tools/inspect_presentation_package_integrity.py'),
  layoutValidatorPath: path.join(skill, 'container_tools/inspect_presentation_layout_geometry.py'),
  layoutArgs: ['--expected-slide-size-emu', '12192000,6858000', '--validate-bullet-geometry'],
  requiredNativeTableOwnerSlides: [],
  explicitTotalSlideCount: 6,
  fontPolicy: { basis: 'default' },
  verifyArtifactToolImport: true,
  receiptPath: path.join(staging, 'validation.json'),
});
console.log(JSON.stringify(result, null, 2));
