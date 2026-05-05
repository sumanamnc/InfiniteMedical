const dates = ["Jan","Feb","Mar","Apr","May"]

const weightData = [70,72,71,73,74]
const systolic = [120,130,128,135,132]
const diastolic = [80,85,82,88,84]
const glucose = [95,110,105,100,98]

new Chart(document.getElementById("weightChart"),{

type:"line",

data:{
labels:dates,
datasets:[{
label:"Weight (kg)",
data:weightData,
borderColor:"blue",
backgroundColor:"rgba(0,0,255,0.1)",
fill:true,
tension:0.4
}]
},

options:{
plugins:{
annotation:{
annotations:{
normalRange:{
type:"box",
yMin:50,
yMax:80,
backgroundColor:"rgba(0,255,0,0.1)"
}
}
}
}
}

})

new Chart(document.getElementById("bpChart"),{

type:"line",

data:{
labels:dates,
datasets:[
{
label:"Systolic",
data:systolic,
borderColor:"red",
tension:0.4
},
{
label:"Diastolic",
data:diastolic,
borderColor:"green",
tension:0.4
}
]
}

})

new Chart(document.getElementById("labChart"),{

type:"line",

data:{
labels:dates,
datasets:[{
label:"Glucose",
data:glucose,
borderColor:"purple",
tension:0.4
}]
}

})

