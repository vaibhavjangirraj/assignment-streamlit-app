const utils = await import("file:///C:/Users/Vaibhav/.codex/plugins/cache/openai-primary-runtime/presentations/26.601.10930/skills/presentations/scripts/artifact_tool_utils.mjs");

const workspace = "C:/Users/Vaibhav/Documents/Codex/2026-06-21/https-my-assignment-streamlit-app-codex/outputs/manual-20260621-geo/presentations/geo-roadmap";
await utils.ensureArtifactToolWorkspace(workspace);
const artifact = await utils.importArtifactTool(workspace);
const { Presentation } = artifact;
const presentation = Presentation.create({ slideSize: { width: 1280, height: 720 } });
const slide = presentation.slides.add();

function names(value) {
  if (!value) return [];
  return Object.getOwnPropertyNames(Object.getPrototypeOf(value)).sort();
}

const helpQueries = ["shape.add", "text", "shape.text", "slide.shapes.add", "shape.fill"];
const help = {};
for (const query of helpQueries) {
  try {
    help[query] = presentation.help(query, { include: ["details", "examples", "schema", "tokens"], maxChars: 5000 });
  } catch (error) {
    help[query] = error.message;
  }
}

console.log(JSON.stringify({
  shapes: names(slide.shapes),
  shapeAdd: String(slide.shapes.add).slice(0, 500),
  slideAdd: String(slide.add).slice(0, 500),
  help,
}, null, 2));
