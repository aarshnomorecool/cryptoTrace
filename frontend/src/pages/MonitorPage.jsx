import { useState } from "react";
import api from "../api";

export default function MonitorPage() {
  const [form, setForm] = useState({
    tx_hash: "",
    sender_wallet: "",
    receiver_wallet: "",
    amount: 0,
    crypto_type: "ETH",
    exchange_id: "EXCHANGE-1",
    cross_border: false,
  });
  const [result, setResult] = useState(null);
  const [queryHash, setQueryHash] = useState("");

  const record = async () => {
    const { data } = await api.post("/transaction/record", form);
    setResult(data);
  };

  const lookup = async () => {
    const { data } = await api.get(`/transaction/${queryHash}`);
    setResult(data);
  };

  return (
    <section className="grid gap-5 md:grid-cols-2">
      <div className="panel">
        <h2 className="mb-3 text-lg font-semibold">Record Transaction</h2>
        <div className="grid gap-2">
          <input className="field" placeholder="Tx Hash" onChange={(e) => setForm({ ...form, tx_hash: e.target.value })} />
          <input className="field" placeholder="Sender Wallet" onChange={(e) => setForm({ ...form, sender_wallet: e.target.value })} />
          <input className="field" placeholder="Receiver Wallet" onChange={(e) => setForm({ ...form, receiver_wallet: e.target.value })} />
          <input className="field" placeholder="Amount" type="number" onChange={(e) => setForm({ ...form, amount: Number(e.target.value) })} />
          <input className="field" placeholder="Crypto" value={form.crypto_type} onChange={(e) => setForm({ ...form, crypto_type: e.target.value })} />
          <label className="text-sm text-slate-700">
            <input type="checkbox" className="mr-2" onChange={(e) => setForm({ ...form, cross_border: e.target.checked })} />
            Cross-border transfer
          </label>
          <button className="btn" onClick={record}>Record + Risk Score</button>
        </div>
      </div>

      <div className="panel">
        <h2 className="mb-3 text-lg font-semibold">Search Transaction</h2>
        <div className="grid gap-2">
          <input className="field" placeholder="Tx Hash" onChange={(e) => setQueryHash(e.target.value)} />
          <button className="btn-secondary" onClick={lookup}>Find Transaction</button>
        </div>
        {result && (
          <div className="mt-4 rounded bg-slate-900 p-3 text-xs text-slate-100">
            <pre>{JSON.stringify(result, null, 2)}</pre>
          </div>
        )}
      </div>
    </section>
  );
}
