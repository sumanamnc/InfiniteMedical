import React, { useState } from "react";
import { Bar } from "react-chartjs-2";
import {
  Chart as ChartJS,
  BarElement,
  CategoryScale,
  LinearScale
} from "chart.js";

ChartJS.register(BarElement, CategoryScale, LinearScale);

const AnalyticsDashboard = () => {
  const [data, setData] = useState(null);

  const [filters, setFilters] = useState({
    start_date: "",
    end_date: "",
    doctor: ""
  });

  const applyFilters = () => {
    let query = "?";

    if (filters.start_date) query += `start_date=${filters.start_date}&`;
    if (filters.end_date) query += `end_date=${filters.end_date}&`;
    if (filters.doctor) query += `doctor=${filters.doctor}&`;

    fetch("http://127.0.0.1:8000/analytics/hospital-metrics" + query)
      .then(res => res.json())
      .then(data => setData(data));
  };

  const exportCSV = () => {
    if (!data) return;

    let csv = "Month,Patients\n";

    Object.entries(data.monthly_new_patients).forEach(([m, v]) => {
      csv += `${m},${v}\n`;
    });

    const blob = new Blob([csv], { type: "text/csv" });
    const url = window.URL.createObjectURL(blob);

    const a = document.createElement("a");
    a.href = url;
    a.download = "metrics.csv";
    a.click();
  };

  const chartData = data && {
    labels: Object.keys(data.monthly_new_patients),
    datasets: [
      {
        label: "Monthly Patients",
        data: Object.values(data.monthly_new_patients),
        backgroundColor: "skyblue"
      }
    ]
  };

  return (
    <div style={{ width: "70%", margin: "auto" }}>
      <h2>Medical Analytics Dashboard</h2>

      {/* Filters */}
      <div style={{ marginBottom: "20px" }}>
        <input
          type="date"
          onChange={e => setFilters({ ...filters, start_date: e.target.value })}
        />
        <input
          type="date"
          onChange={e => setFilters({ ...filters, end_date: e.target.value })}
        />
        <select
          onChange={e => setFilters({ ...filters, doctor: e.target.value })}
        >
          <option value="">All Doctors</option>
          <option value="Dr Smith">Dr Smith</option>
          <option value="Dr John">Dr John</option>
        </select>

        <button onClick={applyFilters}>Apply</button>
        <button onClick={exportCSV}>Export CSV</button>
      </div>

      {/* Metrics */}
      {data && (
        <div>
          <p>Cancellation Rate: {data.cancellation_rate}%</p>
          <p>Avg Follow-up Days: {data.average_followup_days}</p>
        </div>
      )}

      {/* Chart */}
      {data && <Bar data={chartData} />}
    </div>
  );
};

export default AnalyticsDashboard;