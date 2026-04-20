const API = "http://127.0.0.1:8000"

async function loadAdminDashboard(){

const response = await fetch(API + "/admin/clinic-dashboard")
const data = await response.json()

document.getElementById("totalPatients").innerText =
data.total_patients

document.getElementById("revenue").innerText =
"$" + data.revenue


/* Appointment Volume Chart */

new Chart(document.getElementById("appointmentsChart"),{

type:"line",

data:{
labels:data.appointment_volume.months,
datasets:[{
label:"Appointments",
data:data.appointment_volume.counts,
borderColor:"blue",
backgroundColor:"rgba(0,0,255,0.2)",
fill:true,
tension:0.3
}]
}

})


/* Staff Performance */

const doctors = data.staff_performance.map(d=>d.doctor)
const visits = data.staff_performance.map(d=>d.visits)

new Chart(document.getElementById("staffChart"),{

type:"bar",

data:{
labels:doctors,
datasets:[{
label:"Visits",
data:visits,
backgroundColor:"green"
}]
}

})


/* Demographics */

const genders = data.demographics.map(d=>d.gender)
const counts = data.demographics.map(d=>d.count)

new Chart(document.getElementById("demographicsChart"),{

type:"pie",

data:{
labels:genders,
datasets:[{
data:counts,
backgroundColor:["#3498db","#e74c3c","#2ecc71"]
}]
}

})

}