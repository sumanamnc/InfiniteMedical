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

const RiskAndTimeline = () => {
  const [riskData, setRiskData] = useState([]);
  const [appointments, setAppointments] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([
      fetch("http://127.0.0.1:8000/patient/1/risk-scores")
        .then(res => res.json())
        .catch(() => []),

      fetch("http://127.0.0.1:8000/patient/1/appointments")
        .then(res => res.json())
        .catch(() => [])
    ])
      .then(([risk, appts]) => {
        setRiskData(Array.isArray(risk) ? risk : []);
        setAppointments(Array.isArray(appts) ? appts : []);
        setLoading(false);
      });
  }, []);

  if (loading) return <p>Loading...</p>;
  if (!riskData.length) return <p>No Risk Data</p>;

  const chartData = {
    labels: riskData.map(d => d.date),
    datasets: [
      {
        label: "Risk Score",
        data: riskData.map(d => d.score),
        borderColor: "orange",
        backgroundColor: "rgba(255,165,0,0.2)",
        tension: 0.4,
        fill: true
      }
    ]
  };

  return (
    <div style={{ width: "70%", margin: "auto" }}>
      
      <h2 style={{ textAlign: "center" }}>
        Risk Score Progression
      </h2>

      <div style={{ height: "300px" }}>
        <Line data={chartData} options={{ responsive: true, maintainAspectRatio: false }} />
      </div>

      <h2 style={{ marginTop: "40px" }}>
        Appointments Timeline
      </h2>

      {appointments.length === 0 ? (
        <p>No appointments found</p>
      ) : (
        <ul>
          {appointments.map((a, i) => (
            <li key={i}>
              {a.date} - {a.status} - {a.notes}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};

export default RiskAndTimeline;
