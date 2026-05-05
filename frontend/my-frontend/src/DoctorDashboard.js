import React, { useEffect, useState } from "react";
import { Line } from "react-chartjs-2";
import {
  Chart as ChartJS,
  LineElement,
  PointElement,
  LinearScale,
  CategoryScale
} from "chart.js";

ChartJS.register(LineElement, PointElement, LinearScale, CategoryScale);

const DoctorDashboard = () => {
  const [metrics, setMetrics] = useState({});
  const [outcomes, setOutcomes] = useState({});
  const [schedule, setSchedule] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/doctor/1/analytics")
      .then(res => res.json())
      .then(data => setMetrics(data));

    fetch("http://127.0.0.1:8000/doctor/1/outcome-trends")
      .then(res => res.json())
      .then(data => setOutcomes(data));

    fetch("http://127.0.0.1:8000/doctor/1/schedule")
      .then(res => res.json())
      .then(data => setSchedule(data));
  }, []);

  const chartData = {
    labels: outcomes.dates || [],
    datasets: [
      {
        label: "Outcome Score",
        data: outcomes.scores || [],
        borderColor: "green",
        backgroundColor: "rgba(0,200,0,0.2)",
        fill: true,
        tension: 0.4
      }
    ]
  };

  return (
    <div style={{ width: "70%", margin: "auto" }}>
      
      <h2 style={{ textAlign: "center" }}>Doctor Analytics Dashboard</h2>

      {/* Metrics */}
      <div style={{ marginBottom: "20px" }}>
        <p><b>Patient Load Today:</b> {metrics.patient_load_today}</p>
        <p><b>No-show Rate:</b> {metrics.no_show_rate?.toFixed(1)}%</p>
        <p><b>Avg Visit Duration:</b> {metrics.avg_visit_duration?.toFixed(1)} mins</p>
      </div>

      {/* Chart */}
      <h3>Outcome Trends</h3>
      <div style={{ height: "300px" }}>
        <Line data={chartData} options={{ responsive: true, maintainAspectRatio: false }} />
      </div>

      {/* Schedule */}
      <h3 style={{ marginTop: "30px" }}>Today's Schedule</h3>
      <ul>
        {schedule.map((s, i) => (
          <li key={i}>
            {s.time} - {s.patient}
          </li>
        ))}
      </ul>

    </div>
  );
};

export default DoctorDashboard;