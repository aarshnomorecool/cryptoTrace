import { useState } from "react";
import api, { setAuthToken } from "../api";

export default function LoginPage() {
  const [registerForm, setRegisterForm] = useState({
    name: "",
    email: "",
    password: "",
    country: "",
    role: "exchange",
    exchange_id: "EXCHANGE-1",
  });
  const [loginForm, setLoginForm] = useState({ email: "", password: "" });
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [registering, setRegistering] = useState(false);
  const [loggingIn, setLoggingIn] = useState(false);

  const updateRegisterField = (field, value) => {
    setRegisterForm((prev) => ({ ...prev, [field]: value }));
  };

  const updateLoginField = (field, value) => {
    setLoginForm((prev) => ({ ...prev, [field]: value }));
  };

  const parseApiError = (err) => {
    const detail = err?.response?.data?.detail;
    if (Array.isArray(detail)) {
      return detail.map((d) => d.msg).join(", ");
    }
    if (typeof detail === "string") {
      return detail;
    }
    return "Request failed. Please check your input and try again.";
  };

  const register = async (event) => {
    event.preventDefault();
    setMessage("");
    setError("");
    setRegistering(true);
    try {
      const payload = {
        ...registerForm,
        name: registerForm.name.trim(),
        email: registerForm.email.trim(),
        country: registerForm.country.trim(),
        exchange_id: registerForm.exchange_id.trim(),
      };
      await api.post("/auth/register", payload);
      setMessage("Registered successfully. You can login now.");
      setLoginForm((prev) => ({ ...prev, email: payload.email }));
    } catch (err) {
      setError(parseApiError(err));
    } finally {
      setRegistering(false);
    }
  };

  const login = async (event) => {
    event.preventDefault();
    setMessage("");
    setError("");
    setLoggingIn(true);
    try {
      const { data } = await api.post("/auth/login", {
        email: loginForm.email.trim(),
        password: loginForm.password,
      });
      setAuthToken(data.access_token);
      setMessage("Logged in. Open Dashboard.");
    } catch (err) {
      setError(parseApiError(err));
    } finally {
      setLoggingIn(false);
    }
  };

  return (
    <section className="grid gap-6 lg:grid-cols-2">
      <div className="panel h-full">
        <h2 className="text-lg font-semibold">Register</h2>
        <p className="mb-4 mt-1 text-sm text-slate-600">Create a compliance account and map it to your exchange.</p>
        <form className="grid gap-3" onSubmit={register}>
          <input className="field" placeholder="Name" value={registerForm.name} onChange={(e) => updateRegisterField("name", e.target.value)} required autoComplete="name" />
          <input className="field" placeholder="Email" type="email" value={registerForm.email} onChange={(e) => updateRegisterField("email", e.target.value)} required autoComplete="email" />
          <input className="field" type="password" placeholder="Password (min 8 chars)" value={registerForm.password} onChange={(e) => updateRegisterField("password", e.target.value)} required minLength={8} autoComplete="new-password" />
          <input className="field" placeholder="Country" value={registerForm.country} onChange={(e) => updateRegisterField("country", e.target.value)} required />
          <select className="field" value={registerForm.role} onChange={(e) => updateRegisterField("role", e.target.value)}>
            <option value="exchange">Exchange</option>
            <option value="admin">Admin</option>
            <option value="investigator">Investigator</option>
          </select>
          <input className="field" placeholder="Exchange ID" value={registerForm.exchange_id} onChange={(e) => updateRegisterField("exchange_id", e.target.value)} required />
          <button className="btn" type="submit" disabled={registering}>{registering ? "Creating account..." : "Create account"}</button>
        </form>
      </div>

      <div className="panel h-full">
        <h2 className="text-lg font-semibold">Login</h2>
        <p className="mb-4 mt-1 text-sm text-slate-600">Sign in with your registered compliance account.</p>
        <form className="grid gap-3" onSubmit={login}>
          <input className="field" placeholder="Email" type="email" value={loginForm.email} onChange={(e) => updateLoginField("email", e.target.value)} required autoComplete="email" />
          <input className="field" type="password" placeholder="Password" value={loginForm.password} onChange={(e) => updateLoginField("password", e.target.value)} required autoComplete="current-password" />
          <button className="btn" type="submit" disabled={loggingIn}>{loggingIn ? "Signing in..." : "Sign in"}</button>
        </form>
        {message ? <p className="mt-3 text-sm text-brand-900">{message}</p> : null}
        {error ? <p className="mt-2 text-sm text-red-600">{error}</p> : null}
      </div>
    </section>
  );
}
