const $ = (id) => document.getElementById(id);
const form = $("estimateForm");
const button = $("submitBtn");
const result = $("result");
const errorBox = $("errorBox");
const apiStatus = $("apiStatus");

function showError(message) {
  errorBox.textContent = message;
  errorBox.hidden = false;
}
function clearMessages() {
  errorBox.hidden = true;
  errorBox.textContent = "";
  result.hidden = true;
}
async function api(path, options = {}) {
  const response = await fetch(path, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options
  });
  let body;
  try { body = await response.json(); } catch { throw new Error("The server returned an unreadable response."); }
  if (!response.ok) {
    const detail = body.detail;
    throw new Error(Array.isArray(detail) ? detail.map(x => x.msg).join(", ") : (detail || `Request failed (${response.status}).`));
  }
  return body;
}
async function initialize() {
  try {
    const [choices, health] = await Promise.all([api("/options"), api("/health")]);
    $("model").innerHTML = '<option value="">Select car model</option>' +
      choices.models.map(name => `<option value="${name}">${name}</option>`).join("");
    $("fuel").innerHTML = '<option value="">Select fuel type</option>' +
      choices.fuel_choices.map(name => `<option value="${name}">${name}</option>`).join("");
    const years = [];
    for (let year = choices.year_max; year >= choices.year_min; year--) years.push(year);
    $("year").innerHTML = '<option value="">Select year</option>' +
      years.map(year => `<option value="${year}">${year}</option>`).join("");
    apiStatus.textContent = health.model_loaded ? "API connected" : "Model unavailable";
    document.querySelector(".api-pill").classList.toggle("online", !!health.model_loaded);
  } catch (error) {
    apiStatus.textContent = "API unavailable";
    showError("Cannot connect to the prediction service. Start the FastAPI server and refresh this page. " + error.message);
  }
}
form.addEventListener("submit", async (event) => {
  event.preventDefault();
  clearMessages();
  const payload = {
    model: $("model").value,
    year: Number($("year").value),
    km: Number($("km").value),
    fuel: $("fuel").value
  };
  if (!payload.model || !payload.year || !payload.fuel || !Number.isFinite(payload.km)) {
    showError("Please complete all four car details.");
    return;
  }
  button.disabled = true;
  button.innerHTML = "Calculating… <span>◌</span>";
  try {
    const data = await api("/predict", { method: "POST", body: JSON.stringify(payload) });
    $("priceLakh").textContent = data.estimate_lakh.toFixed(2);
    $("priceExact").textContent = "Approximately PKR " + data.estimate_pkr.toLocaleString("en-PK");
    $("warning").textContent = data.warning;
    result.hidden = false;
    result.scrollIntoView({ behavior: "smooth", block: "nearest" });
  } catch (error) {
    showError(error.message || "Something went wrong. Please try again.");
  } finally {
    button.disabled = false;
    button.innerHTML = 'Calculate estimate <span>↗</span>';
  }
});
$("resetBtn").addEventListener("click", () => {
  form.reset(); clearMessages();
  $("estimator").scrollIntoView({ behavior: "smooth" });
});
initialize();
