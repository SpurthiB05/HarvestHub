async function loadProducts(){
let res = await fetch("/api/all-crops");
let data = await res.json();

let html="";
data.forEach(p=>{
html+=`
<div class="product-card">
<h4>${p.crop}</h4>
<p>₹${p.price}</p>
<p>${p.quantity} kg</p>
<p>${p.location}</p>
<button onclick="order(${p.id})">Buy</button>
</div>`;
});
products.innerHTML=html;
}

async function order(id){
await fetch("/api/add-order",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({
buyer_id:localStorage.getItem("user_id"),
crop_id:id,
location:"Hyderabad"
})
});
alert("Order placed");
}

loadProducts();
