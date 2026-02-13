async function loadStats(){

    const res = await fetch("http://127.0.0.1:5000/api/admin/stats");
    const data = await res.json();

    const ctx = document.getElementById("chart");

    new Chart(ctx,{
        type:"bar",
        data:{
            labels:["Users","Crops","Orders"],
            datasets:[{
                label:"HarvestHub Stats",
                data:[
                    data.total_users,
                    data.total_crops,
                    data.total_orders
                ],
                backgroundColor:[
                    "#2ecc71",
                    "#27ae60",
                    "#145a32"
                ]
            }]
        }
    });
}

loadStats();
