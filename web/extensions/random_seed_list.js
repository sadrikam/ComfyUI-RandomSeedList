import { app } from "../../scripts/app.js";

const NODE_NAME = "RandomSeedList";

app.registerExtension({
  name: "ComfyUI.RandomSeedList",
  beforeRegisterNodeDef(nodeType, nodeData) {
    if (nodeData.name !== NODE_NAME) return;

    const onExecuted = nodeType.prototype.onExecuted;
    nodeType.prototype.onExecuted = function (message) {
      if (onExecuted) onExecuted.call(this, message);

      const raw = message?.SEED_LIST ?? message?.STRING ?? message?.output;
      if (typeof raw !== "string") return;

      const values = raw.split(",").map((value) => value.trim()).filter((value) => value !== "");
      const widgets = this.widgets || [];
      let valueIndex = 0;

      for (let index = 0; index < 6; index++) {
        const seedWidget = widgets[index * 2];
        const modeWidget = widgets[index * 2 + 1];
        if (!seedWidget || !modeWidget) continue;

        if (String(modeWidget.value ?? "").toLowerCase() === "none") continue;
        if (valueIndex >= values.length) break;

        const value = values[valueIndex];
        seedWidget.value = value;
        this.widgets_values[index * 2] = value;
        valueIndex++;
      }

      if (typeof this.draw === "function") this.draw();
    };
  },
});
