document.addEventListener("DOMContentLoaded", () => {
  const cropForm = document.getElementById("cropForm");
  if (cropForm) cropForm.addEventListener("submit", submitCrop);
});

function submitCrop(e) {
  e.preventDefault();

  fetch("/api/add-crop", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      crop: crop.value,
      price: price.value,
      quantity: quantity.value,
      location: location.value
    })
  })
  .then(res => res.json())
  .then(data => {
    document.getElementById("status").innerText = data.message;
  });
}

function detectDisease() {
  fetch("/api/detect-disease", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      image_name: document.getElementById("imageName").value
    })
  })
  .then(res => res.json())
  .then(data => {
    document.getElementById("diseaseResult").innerHTML = `
      <div class="card ai">
        <h4>Disease: ${data.name}</h4>
        <p>Confidence: ${data.confidence}</p>
        <p><strong>Recommended Treatment:</strong></p>
        <ul>
          ${data.treatment.map(t => `<li>${t}</li>`).join("")}
        </ul>
      </div>
    `;
  });
}
