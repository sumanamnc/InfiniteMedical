import React, { useEffect, useState } from "react";
import { Line } from "react-chartjs-2";
import {
  Chart as ChartJS,
  LineElement,
  PointElement,
  LinearScale,
  CategoryScale
} from "chart.js";
import annotationPlugin from "chartjs-plugin-annotation";

ChartJS.register(
  LineElement,
  PointElement,
  LinearScale,
  CategoryScale,
  annotationPlugin
);

const HealthCharts = () => {
  const [data, setData] = useState(null);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/health/trends")
      .then(res => res.json())
      .then(data => setData(data));
  }, []);

  if (!data) return <p>Loading...</p>;

  const weightData = {
    labels: data.weight.map(d => d.date),
    datasets: [
      {
        label: "Weight",
        data: data.weight.map(d => d.value),
        borderColor: "blue",
        tension: 0.4,
        pointRadius: 5
      }
    ]
  };

  const bpData = {
    labels: data.bp.map(d => d.date),
    datasets: [
      {
        label: "Systolic",
        data: data.bp.map(d => d.systolic),
        borderColor: "red",
        tension: 0.4
      },
      {
        label: "Diastolic",
        data: data.bp.map(d => d.diastolic),
        borderColor: "orange",
        tension: 0.4
      }
    ]
  };

  return (
    <div style={{ width: "70%", margin: "auto" }}>
      <h2 style={{ textAlign: "center" }}>Weight Trend</h2>
      <div style={{ height: "300px" }}>
        <Line data={weightData} options={{ responsive: true, maintainAspectRatio: false }} />
      </div>

      <h2 style={{ textAlign: "center" }}>Blood Pressure</h2>
      <div style={{ height: "300px" }}>
        <Line data={bpData} options={{ responsive: true, maintainAspectRatio: false }} />
      </div>
    </div>
  );
};

export default HealthCharts;
