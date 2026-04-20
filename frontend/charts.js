
// -----------------------------
// Doctor Analytics Metrics
// -----------------------------

fetch("http://127.0.0.1:8000/doctor/1/analytics")
.then(response => response.json())
.then(data => {

document.getElementById("patientLoad").innerText =
data.patient_load_today

document.getElementById("noShowRate").innerText =
data.no_show_rate.toFixed(1)

document.getElementById("avgDuration").innerText =
data.avg_visit_duration.toFixed(1)

})

// -----------------------------
// Outcome Trends Chart
// -----------------------------

fetch("http://127.0.0.1:8000/doctor/1/outcome-trends")
.then(response => response.json())
.then(data => {

new Chart(document.getElementById("outcomeChart"),{

type:"line",

data:{
labels:data.dates,
datasets:[{

label:"Outcome Score",
data:data.scores,
borderColor:"green",
backgroundColor:"rgba(0,200,0,0.2)",
fill:true,
tension:0.4

}]

},

options:{
scales:{
y:{
beginAtZero:true
}
}
}

})

})

// -----------------------------
// Doctor Schedule
// -----------------------------

fetch("http://127.0.0.1:8000/doctor/1/schedule")
.then(response => response.json())
.then(data => {

const scheduleList = document.getElementById("schedule")

data.forEach(item => {

const li = document.createElement("li")

li.innerText = item.time + " - " + item.patient

scheduleList.appendChild(li)

})

})
