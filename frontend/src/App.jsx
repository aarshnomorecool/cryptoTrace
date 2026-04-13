import { NavLink, Route, Routes } from "react-router-dom";
import DashboardPage from "./pages/DashboardPage";
import LoginPage from "./pages/LoginPage";
import MonitorPage from "./pages/MonitorPage";
import GraphPage from "./pages/GraphPage";
import AlertsPage from "./pages/AlertsPage";

const links = [
  { to: "/", label: "Login" },
  { to: "/dashboard", label: "Dashboard" },
  { to: "/monitor", label: "Transactions" },
  { to: "/graph", label: "Graph" },
  { to: "/alerts", label: "Alerts" },
];

export default function App() {
  return (
    <div className="min-h-screen bg-grid">
      <header className="border-b border-slate-200 bg-white/85 backdrop-blur">
        <div className="mx-auto flex max-w-6xl flex-col gap-3 px-4 py-3 sm:flex-row sm:items-center sm:justify-between">
          <h1 className="text-xl font-bold tracking-tight text-brand-900">CryptoTrace</h1>
          <nav className="flex w-full gap-2 overflow-x-auto pb-1 text-sm sm:w-auto sm:gap-3 sm:overflow-visible sm:pb-0">
            {links.map((link) => (
              <NavLink
                key={link.to}
                to={link.to}
                className={({ isActive }) =>
                  `whitespace-nowrap rounded px-3 py-2 transition ${isActive ? "bg-brand-700 text-white" : "text-slate-700 hover:bg-brand-100"}`
                }
              >
                {link.label}
              </NavLink>
            ))}
          </nav>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-4 py-6">
        <Routes>
          <Route path="/" element={<LoginPage />} />
          <Route path="/dashboard" element={<DashboardPage />} />
          <Route path="/monitor" element={<MonitorPage />} />
          <Route path="/graph" element={<GraphPage />} />
          <Route path="/alerts" element={<AlertsPage />} />
        </Routes>
      </main>
    </div>
  );
}
