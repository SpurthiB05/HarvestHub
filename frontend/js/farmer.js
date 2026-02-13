async function loadCrops(){
let res = await fetch("/api/all-crops");
let data = await res.json();

let html="";
data.forEach(c=>{
html+=`
<div class="product-card">
<h4>${c.crop}</h4>
<p>₹${c.price}</p>
<p>${c.quantity} kg</p>
<p>${c.location}</p>
</div>`;
});
document.getElementById("cropList").innerHTML=html;
}

async function addCrop(){
await fetch("/api/add-crop",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({
farmer_id:localStorage.getItem("user_id"),
crop:crop.value,
price:price.value,
quantity:quantity.value,
location:location.value
})
});
loadCrops();
}

loadCrops();
