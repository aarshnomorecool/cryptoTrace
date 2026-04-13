import { useEffect, useState } from "react";
import api from "../api";

export default function AlertsPage() {
  const [alerts, setAlerts] = useState([]);
  const [blacklistWallet, setBlacklistWallet] = useState("");
  const [reason, setReason] = useState("Fraud signal");

  useEffect(() => {
    api.get("/alerts").then((res) => setAlerts(res.data)).catch(() => setAlerts([]));
  }, []);

  const addBlacklist = async () => {
    await api.post("/blacklist/add", { wallet_address: blacklistWallet, reason });
    alert("Wallet added to blacklist");
  };

  const download = (path) => {
    window.open(`${import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api/v1"}${path}`, "_blank");
  };

  return (
    <section className="grid gap-4 md:grid-cols-2">
      <div className="panel">
        <h2 className="mb-3 text-lg font-semibold">Blacklist Wallet</h2>
        <div className="grid gap-2">
          <input className="field" placeholder="Wallet address" onChange={(e) => setBlacklistWallet(e.target.value)} />
          <input className="field" value={reason} onChange={(e) => setReason(e.target.value)} />
          <button className="btn" onClick={addBlacklist}>Add to blacklist</button>
        </div>
      </div>

      <div className="panel">
        <h2 className="mb-3 text-lg font-semibold">Export Reports</h2>
        <div className="flex gap-2">
          <button className="btn" onClick={() => download("/reports/transactions.csv")}>CSV</button>
          <button className="btn-secondary" onClick={() => download("/reports/transactions.pdf")}>PDF</button>
        </div>
      </div>

      <div className="panel md:col-span-2">
        <h2 className="mb-3 text-lg font-semibold">Suspicious Activity Alerts</h2>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead><tr className="text-left text-slate-500"><th>Tx Hash</th><th>Wallet</th><th>Risk</th><th>Message</th></tr></thead>
            <tbody>
              {alerts.map((a) => (
                <tr key={a.tx_hash + a.created_at} className="border-t border-slate-200">
                  <td className="py-2">{a.tx_hash.slice(0, 16)}...</td>
                  <td>{a.wallet_address.slice(0, 16)}...</td>
                  <td>{a.risk_level}</td>
                  <td>{a.message}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  );
}
