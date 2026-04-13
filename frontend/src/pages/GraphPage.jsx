import { useEffect, useRef, useState } from "react";
import cytoscape from "cytoscape";
import api from "../api";

export default function GraphPage() {
  const [wallet, setWallet] = useState("");
  const [prediction, setPrediction] = useState([]);
  const graphRef = useRef(null);
  const cyRef = useRef(null);

  useEffect(() => () => cyRef.current?.destroy(), []);

  const runGraph = async () => {
    const { data } = await api.get(`/graph/${wallet}`);
    setPrediction(data.predictions || []);

    const elements = [
      ...data.nodes.map((n) => ({ data: { id: n.id, label: n.id.slice(0, 8) } })),
      ...data.edges.map((e) => ({
        data: {
          id: e.tx_hash,
          source: e.source,
          target: e.target,
          label: `${e.amount} ${e.risk_level}`,
        },
      })),
    ];

    cyRef.current?.destroy();
    cyRef.current = cytoscape({
      container: graphRef.current,
      elements,
      style: [
        { selector: "node", style: { "background-color": "#0f766e", label: "data(label)", color: "#042f2e", "font-size": 10 } },
        { selector: "edge", style: { width: 2, "line-color": "#64748b", "target-arrow-shape": "triangle", "target-arrow-color": "#64748b", label: "data(label)", "font-size": 9 } },
      ],
      layout: { name: "cose", animate: true },
    });
  };

  return (
    <section className="grid gap-4">
      <div className="panel flex flex-wrap items-center gap-2">
        <input className="field w-full sm:min-w-80 sm:w-auto sm:flex-1" placeholder="Seed wallet address" onChange={(e) => setWallet(e.target.value)} />
        <button className="btn" onClick={runGraph}>Trace Fund Flow</button>
      </div>
      <div ref={graphRef} className="h-[460px] rounded-xl border border-slate-200 bg-white shadow-panel" />
      <div className="panel">
        <h3 className="mb-2 font-semibold">Predictive Laundering Path (Experimental)</h3>
        <pre className="text-xs">{JSON.stringify(prediction.slice(0, 10), null, 2)}</pre>
      </div>
    </section>
  );
}
