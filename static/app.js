const form = document.querySelector("#resume-form");
const result = document.querySelector("#result");
const statusText = document.querySelector("#status-text");

function tagList(items) {
  if (!items.length) return "<span class='muted'>None found yet</span>";
  return items.map((item) => `<span class="tag">${item}</span>`).join("");
}

function bulletList(items) {
  return `<ul>${items.map((item) => `<li>${item}</li>`).join("")}</ul>`;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  statusText.textContent = "Analyzing resume...";
  result.className = "result-loading";
  result.innerHTML = "<p>Checking skills, sections, and career fit.</p>";

  const formData = new FormData(form);
  const response = await fetch("/analyze", {
    method: "POST",
    body: formData,
  });

  const data = await response.json();

  if (!response.ok) {
    statusText.textContent = "Could not analyze resume.";
    result.className = "result-error";
    result.innerHTML = `<p>${data.error || "Something went wrong."}</p>`;
    return;
  }

  statusText.textContent = "Analysis complete.";
  result.className = "result-ready";
  result.innerHTML = `
    <div class="score-row">
      <div class="score">${data.score}<span>/10</span></div>
      <div>
        <h3>${data.recommended_track}</h3>
        <p>${data.word_count} words detected</p>
      </div>
    </div>
    <h3>Skills Found</h3>
    <div class="tags">${tagList(data.found_skills)}</div>
    <h3>Missing Sections</h3>
    <div class="tags">${tagList(data.missing_sections)}</div>
    <h3>Suggested Skills</h3>
    <div class="tags">${tagList(data.suggested_skills)}</div>
    <h3>Feedback</h3>
    ${bulletList(data.suggestions)}
  `;
});

function loadWatsonAssistant() {
  const rawConfig = window.CAREERBOT_WATSON || {};
  const config = {
    integration_id: (rawConfig.integration_id || "").trim(),
    region: (rawConfig.region || "").trim(),
    service_instance_id: (rawConfig.service_instance_id || "").trim(),
  };

  if (!config.integration_id || !config.region || !config.service_instance_id) {
    console.warn("Watson Assistant web chat is not configured.");
    return;
  }

  window.watsonAssistantChatOptions = {
    integrationID: config.integration_id,
    region: config.region,
    serviceInstanceID: config.service_instance_id,
    onLoad: async (instance) => {
      await instance.render();
    },
  };

  const script = document.createElement("script");
  script.src =
    "https://web-chat.global.assistant.watson.appdomain.cloud/versions/latest/WatsonAssistantChatEntry.js";
  document.head.appendChild(script);
}

loadWatsonAssistant();
