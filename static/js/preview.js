(() => {
  function setupTemplateSelector({ selector, hiddenFieldId, previewImageId }) {
    const inputs = document.querySelectorAll(selector);
    if (!inputs.length) return;

    const hiddenField = document.getElementById(hiddenFieldId);
    const previewImage = document.getElementById(previewImageId);

    const activate = (input) => {
      inputs.forEach((radio) => {
        const label = radio.closest("label");
        if (label) {
          label.classList.remove("ring-2", "ring-primary", "border-primary");
        }
      });

      const targetLabel = input.closest("label");
      if (targetLabel) {
        targetLabel.classList.add("ring-2", "ring-primary", "border-primary");
      }

      if (hiddenField) {
        hiddenField.value = input.value;
      }

      if (previewImage && input.dataset.templateUrl) {
        previewImage.src = input.dataset.templateUrl;
      }
    };

    inputs.forEach((input) => {
      input.addEventListener("change", () => activate(input));
    });

    const defaultInput = Array.from(inputs).find((input) => input.checked) || inputs[0];
    if (defaultInput) {
      activate(defaultInput);
    }
  }

  function setupIntentButtons(formId, intentInputId) {
    const form = document.getElementById(formId);
    if (!form) return;
    const intentInput = document.getElementById(intentInputId);

    form.querySelectorAll("[data-intent]").forEach((button) => {
      button.addEventListener("click", () => {
        if (intentInput) {
          intentInput.value = button.dataset.intent;
        }
        form.submit();
      });
    });
  }

  function setupWinnersManager() {
    const addBtn = document.getElementById("addWinnerBtn");
    const clearBtn = document.getElementById("clearWinnersBtn");
    const tableBody = document.querySelector("#winnersTable tbody");
    const winnersField = document.getElementById("winners_json");

    if (!addBtn || !tableBody || !winnersField) return;

    const winners = [];

    const render = () => {
      tableBody.innerHTML = "";
      winners.forEach((winner, index) => {
        const row = document.createElement("tr");
        row.className = "border-t border-secondary-100";
        row.innerHTML = `
          <td class="px-4 py-2 text-text-primary">${winner.name}</td>
          <td class="px-4 py-2 text-text-secondary">${winner.course}</td>
          <td class="px-4 py-2 text-text-secondary">${winner.rank}</td>
          <td class="px-4 py-2 text-right">
            <button type="button" data-remove-index="${index}" class="text-error text-sm hover:underline">Remove</button>
          </td>
        `;
        tableBody.appendChild(row);
      });
      winnersField.value = JSON.stringify(winners);
    };

    addBtn.addEventListener("click", () => {
      const nameInput = document.getElementById("winnerName");
      const courseInput = document.getElementById("winnerCourse");
      const rankInput = document.getElementById("winnerRank");

      if (!nameInput || !courseInput || !rankInput) return;
      const name = nameInput.value.trim();
      const course = courseInput.value.trim();
      const rank = rankInput.value;

      if (!name) {
        window.alert("Please provide the winner's name.");
        return;
      }

      winners.push({
        name,
        course,
        rank,
        email: `${name.toLowerCase().replace(/\s+/g, ".")}@example.com`,
      });

      nameInput.value = "";
      courseInput.value = "";
      render();
    });

    clearBtn.addEventListener("click", () => {
      winners.length = 0;
      render();
    });

    tableBody.addEventListener("click", (event) => {
      const target = event.target;
      if (target.matches("[data-remove-index]")) {
        const index = Number(target.dataset.removeIndex);
        winners.splice(index, 1);
        render();
      }
    });
  }

  function init() {
    setupTemplateSelector({
      selector: "[data-template-input]",
      hiddenFieldId: "template_filename",
      previewImageId: "templateImage",
    });

    setupTemplateSelector({
      selector: "[data-winner-template-input]",
      hiddenFieldId: "winner_template_filename",
      previewImageId: "winnerTemplateImage",
    });

    setupIntentButtons("certificateForm", "certificateFormIntent");
    setupWinnersManager();
  }

  document.addEventListener("DOMContentLoaded", init);
})();


