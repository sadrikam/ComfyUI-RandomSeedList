import { app } from "../../scripts/app.js";

function extractOutput(message) {
  if (typeof message === "string") return message;
  if (!message || typeof message !== "object") return "";

  for (const key of ["SEED_LIST", "STRING", "output"]) {
    const value = message[key];
    if (typeof value === "string") return value;
    if (value && typeof value === "object") {
      for (const nested of Object.values(value)) {
        if (typeof nested === "string") return nested;
      }
    }
  }

  if (Array.isArray(message)) {
    for (const value of message) {
      if (typeof value === "string") return value;
    }
  }
  return "";
}

function updateSeedWidgets(node, message) {
  const widgets = node.widgets || [];
  const seeds = new Map();
  const modes = new Map();

  for (const widget of widgets) {
    const name = widget.name || "";
    const seedMatch = /^seed_(\d+)$/.exec(name);
    const modeMatch = /^mode_(\d+)$/.exec(name);
    if (seedMatch) seeds.set(Number(seedMatch[1]), widget);
    if (modeMatch) modes.set(Number(modeMatch[1]), widget);
  }

  if (seeds.size === 0) return;
  const raw = extractOutput(message);
  if (!raw) return;

  const values = raw.split(",").map((value) => value.trim()).filter((value) => value !== "");
  let valueIndex = 0;

  for (let index = 1; index <= 6; index++) {
    const seedWidget = seeds.get(index);
    const modeWidget = modes.get(index);
    if (!seedWidget || !modeWidget) continue;
    if (String(modeWidget.value ?? "").toLowerCase() === "none") continue;
    if (valueIndex >= values.length) break;

    const value = values[valueIndex];
    seedWidget.value = value;
    const widgetIndex = widgets.indexOf(seedWidget);
    if (widgetIndex !== -1 && node.widgets_values) {
      node.widgets_values[widgetIndex] = value;
    }
    valueIndex++;
  }

  if (typeof node.draw === "function") node.draw();
  if (typeof node.setDirtyCanvas === "function") node.setDirtyCanvas(true, true);
  if (app.graph && typeof app.graph.setDirtyCanvas === "function") {
    app.graph.setDirtyCanvas(true, true);
  }
}

app.registerExtension({
  name: "ComfyUI.RandomSeedList",
  beforeRegisterNodeDef(nodeType) {
    const onExecuted = nodeType.prototype.onExecuted;
    nodeType.prototype.onExecuted = function (message) {
      if (onExecuted) onExecuted.call(this, message);
      updateSeedWidgets(this, message);
    };
  },
});
