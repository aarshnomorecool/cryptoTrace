import { useEffect, useState } from "react";
import api from "../api";

export default function DashboardPage() {
  const [alerts, setAlerts] = useState([]);
  const [intel, setIntel] = useState([]);

  useEffect(() => {
    api.get("/alerts").then((res) => setAlerts(res.data)).catch(() => setAlerts([]));
    api.get("/consortium/intel").then((res) => setIntel(res.data)).catch(() => setIntel([]));
  }, []);

  const high = alerts.filter((a) => a.risk_level === "High").length;
  const medium = alerts.filter((a) => a.risk_level === "Medium").length;

  return (
    <section className="grid gap-4">
      <div className="grid gap-4 md:grid-cols-3">
        <div className="panel"><h3 className="label">High Risk Alerts</h3><p className="metric text-danger">{high}</p></div>
        <div className="panel"><h3 className="label">Medium Risk Alerts</h3><p className="metric text-amber-700">{medium}</p></div>
        <div className="panel"><h3 className="label">Consortium Signals</h3><p className="metric text-brand-700">{intel.length}</p></div>
      </div>
      <div className="panel">
        <h3 className="mb-3 text-lg font-semibold">Recent Alerts</h3>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead><tr className="text-left text-slate-500"><th>TX</th><th>Wallet</th><th>Risk</th><th>Message</th></tr></thead>
            <tbody>
              {alerts.slice(0, 10).map((item) => (
                <tr key={item.tx_hash + item.wallet_address} className="border-t border-slate-200">
                  <td className="py-2">{item.tx_hash.slice(0, 12)}...</td>
                  <td>{item.wallet_address.slice(0, 10)}...</td>
                  <td>{item.risk_level}</td>
                  <td>{item.message}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  );
}
