const API_BASE = ""; // Same-origin API: works locally and after Vercel deployment.
const brandEl = document.getElementById("brand");
const modelEl = document.getElementById("model");
const fuelEl = document.getElementById("fuel");
const form = document.getElementById("car-form");
const statusEl = document.getElementById("status");
const resultEl = document.getElementById("result");
const submitEl = document.getElementById("submit");
let choices = {};

function fillSelect(element, values, placeholder) {
  element.innerHTML = "";
  const first = document.createElement("option");
  first.value = "";
  first.textContent = placeholder;
  element.appendChild(first);
  values.forEach(value => {
    const option = document.createElement("option");
    option.value = value;
    option.textContent = value;
    element.appendChild(option);
  });
}

async function loadOptions() {
  try {
    const response = await fetch(`${API_BASE}/options`);
    if (!response.ok) throw new Error("API could not provide the car choices.");
    choices = await response.json();
    fillSelect(brandEl, Object.keys(choices).length ? [...new Set(
      choices.Brand || []
    )] : [], "Select brand");
    fillSelect(fuelEl, choices.Fuel || [], "Select fuel");
    modelEl.innerHTML = '<option value="">Select brand first</option>';
    statusEl.textContent = "";
  } catch (error) {
    statusEl.textContent = `${error.message} Start the API and refresh this page.`;
  }
}

brandEl.addEventListener("change", () => {
  const brand = brandEl.value;
  const models = (choices.Brand_Model && choices.Brand_Model[brand]) || [];
  fillSelect(modelEl, models, "Select model");
});

form.addEventListener("submit", async event => {
  event.preventDefault();
  resultEl.hidden = true;
  statusEl.textContent = "Calculating estimate…";
  submitEl.disabled = true;
  const payload = {
    brand: brandEl.value,
    model: modelEl.value,
    fuel: fuelEl.value,
    year: Number(document.getElementById("year").value),
    km: Number(document.getElementById("km").value)
  };
  try {
    const response = await fetch(`${API_BASE}/predict`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok) {
      const detail = typeof data.detail === "string" ? data.detail : "Please check the entered details.";
      throw new Error(detail);
    }
    document.getElementById("price").textContent =
      `${data.currency} ${data.estimate.toFixed(2)} lakh`;
    document.getElementById("warning").textContent = data.warning;
    resultEl.hidden = false;
    statusEl.textContent = "";
  } catch (error) {
    statusEl.textContent = error.message || "Something went wrong. Please try again.";
  } finally {
    submitEl.disabled = false;
  }
});

loadOptions();
