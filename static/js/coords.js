(() => {
  class CoordinateMapper {
    constructor(options) {
      this.fields = options.fields || [];
      this.activeField = this.fields.length ? this.fields[0].key : null;
      this.mapping = {};
      this.defaultFontSize = options.defaultFontSize || 42;

      this.fieldSelector = document.getElementById(options.fieldSelectorId);
      this.canvas = document.getElementById(options.canvasId);
      this.image = document.getElementById(options.imageId);
      this.markersLayer = document.getElementById(options.markersId);
      this.hiddenInput = document.getElementById(options.hiddenInputId);
      this.fontSizeInput = document.getElementById(options.fontSizeInputId);
      this.colorInput = document.getElementById(options.colorInputId);
      this.alignmentInput = document.getElementById(options.alignmentInputId);

      if (!this.canvas || !this.image || !this.hiddenInput || !this.fieldSelector) {
        return;
      }

      this.bindEvents();
      this.renderFieldChips();
      this.updateControls();
      this.updateHiddenInput();
    }

    bindEvents() {
      this.fieldSelector.querySelectorAll("[data-field]").forEach((chip) => {
        chip.addEventListener("click", () => {
          this.setActiveField(chip.dataset.field);
        });
      });

      this.canvas.addEventListener("click", (event) => this.handleCanvasClick(event));

      if (this.fontSizeInput) {
        this.fontSizeInput.addEventListener("input", (event) => {
          const value = Number(event.target.value) || this.defaultFontSize;
          this.updateFieldConfig(this.activeField, { font_size: value });
        });
      }

      if (this.colorInput) {
        this.colorInput.addEventListener("input", (event) => {
          this.updateFieldConfig(this.activeField, { color: event.target.value });
        });
      }

      if (this.alignmentInput) {
        this.alignmentInput.addEventListener("change", (event) => {
          this.updateFieldConfig(this.activeField, { alignment: event.target.value });
        });
      }
    }

    setActiveField(field) {
      this.activeField = field;
      this.renderFieldChips();
      this.updateControls();
    }

    renderFieldChips() {
      this.fieldSelector.querySelectorAll("[data-field]").forEach((chip) => {
        if (chip.dataset.field === this.activeField) {
          chip.classList.add("bg-primary-50", "border-primary", "text-primary");
        } else {
          chip.classList.remove("bg-primary-50", "border-primary", "text-primary");
        }
      });
    }

    handleCanvasClick(event) {
      if (!this.image || !this.activeField) return;

      const rect = this.image.getBoundingClientRect();
      if (!rect.width || !rect.height) return;

      const xPct = (event.clientX - rect.left) / rect.width;
      const yPct = (event.clientY - rect.top) / rect.height;

      this.updateFieldConfig(this.activeField, {
        x_pct: Number(xPct.toFixed(4)),
        y_pct: Number(yPct.toFixed(4)),
      });
    }

    updateControls() {
      const config = this.getFieldConfig(this.activeField);
      if (!config) return;

      if (this.fontSizeInput) {
        this.fontSizeInput.value = config.font_size || this.defaultFontSize;
      }

      if (this.colorInput) {
        this.colorInput.value = config.color || "#1E293B";
      }

      if (this.alignmentInput) {
        this.alignmentInput.value = config.alignment || "center";
      }
    }

    getFieldConfig(field) {
      if (!field) return null;
      if (!this.mapping[field]) {
        this.mapping[field] = {
          x_pct: 0.5,
          y_pct: 0.5,
          font_size: this.defaultFontSize,
          color: "#1E293B",
          alignment: "center",
        };
      }
      return this.mapping[field];
    }

    updateFieldConfig(field, partial) {
      if (!field) return;
      const current = this.getFieldConfig(field);
      this.mapping[field] = { ...current, ...partial };
      this.updateHiddenInput();
      this.updateControls();
      this.renderMarkers();
    }

    updateHiddenInput() {
      if (!this.hiddenInput) return;
      this.hiddenInput.value = JSON.stringify(this.mapping);
    }

    renderMarkers() {
      if (!this.markersLayer) return;
      this.markersLayer.innerHTML = "";

      Object.entries(this.mapping).forEach(([field, config]) => {
        if (typeof config.x_pct === "undefined" || typeof config.y_pct === "undefined") return;
        const marker = document.createElement("div");
        marker.className =
          "absolute -translate-x-1/2 -translate-y-1/2 bg-primary text-white text-xs px-2 py-1 rounded-full shadow-custom-sm";
        marker.style.left = `${config.x_pct * 100}%`;
        marker.style.top = `${config.y_pct * 100}%`;
        marker.textContent = field;
        this.markersLayer.appendChild(marker);
      });
    }
  }

  function initCoordinateMappers() {
    if (window.meritoMapperConfig) {
      new CoordinateMapper({
        fields: window.meritoMapperConfig.fields,
        fieldSelectorId: "fieldSelector",
        canvasId: "templateCanvas",
        imageId: "templateImage",
        markersId: "templateMarkers",
        hiddenInputId: "mapping_json",
        fontSizeInputId: "fontSizeInput",
        colorInputId: "fontColorInput",
        alignmentInputId: "alignmentInput",
        defaultFontSize: window.meritoMapperConfig.defaultFontSize,
      });
    }

    if (window.meritoWinnerConfig) {
      new CoordinateMapper({
        fields: window.meritoWinnerConfig.fields,
        fieldSelectorId: "winnerFieldSelector",
        canvasId: "winnerTemplateCanvas",
        imageId: "winnerTemplateImage",
        markersId: "winnerTemplateMarkers",
        hiddenInputId: "winner_mapping_json",
        fontSizeInputId: "winnerFontSizeInput",
        colorInputId: "winnerFontColorInput",
        alignmentInputId: "winnerAlignmentInput",
        defaultFontSize: window.meritoWinnerConfig.defaultFontSize,
      });
    }
  }

  document.addEventListener("DOMContentLoaded", initCoordinateMappers);
})();

