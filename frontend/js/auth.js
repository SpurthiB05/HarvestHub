async function login(){
    let roleSelected = document.getElementById("role").value;

    let res = await fetch("/api/login",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({
            email:document.getElementById("email").value,
            password:document.getElementById("password").value
        })
    });

    let data = await res.json();

    if(data.role === roleSelected){
        localStorage.setItem("user_id", data.user_id);
        localStorage.setItem("userRole", data.role);

        if(data.role === "farmer"){
            window.location.href="/farmer/dashboard.html";
        } else {
            window.location.href="/buyer/dashboard.html";
        }
    } else {
        alert("Invalid credentials or wrong role selected.");
    }
}
