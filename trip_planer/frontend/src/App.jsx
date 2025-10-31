import React, { useState } from 'react'
import MapView from './MapView'
import LogGallery from './LogGallery'


const API = import.meta.env.VITE_API_URL


export default function App() {
  const [form, setForm] = useState({
    current: "33.7490,-84.3880", // Atlanta (lat,lon) — demo requires coords
    pickup: "33.7490,-84.3880",
    dropoff: "32.7767,-96.7970", // Dallas
    currentCycleUsedHours: 42
  })
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const submit = async (e) => {
    e.preventDefault()
    setLoading(true); setError(null)
    try {
      const r = await fetch(`${API}/api/plan-trip`, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(form)
      })
      const data = await r.json()
      if (!r.ok) throw new Error(data.error || 'Failed')
      setResult(data)
    } catch (err) { setError(err.message) }
    finally { setLoading(false) }
  }


  const bind = (k) => ({
    value: form[k],
    onChange: (e) => setForm({ ...form, [k]: e.target.value })
  })


  return (
    <div className="card">
      <h2>Route + ELD Planner</h2>
      <p className="small">Assumptions: Property-carrying, 70/8 cycle, no adverse conditions, 1h pickup & drop-off, fuel ≥ every 950–1000 miles.</p>


      <form onSubmit={submit}>
        <div className="grid">
          <div>
            <label>Current (lat,lon)</label>
            <input placeholder="lat,lon" {...bind('current')} />
          </div>
          <div>
            <label>Pickup (lat,lon)</label>
            <input placeholder="lat,lon" {...bind('pickup')} />
          </div>
          <div>
            <label>Dropoff (lat,lon)</label>
            <input placeholder="lat,lon" {...bind('dropoff')} />
          </div>
          <div>
            <label>Current Cycle Used (hours)</label>
            <input type="number" step="0.5" {...bind('currentCycleUsedHours')} />
          </div>
        </div>
        <div style={{ marginTop: 12, display: 'flex', gap: 8 }}>
          <button type="submit">Plan Trip</button>
          {loading && <span>planning…</span>}
        </div>
      </form>

      {error && <div className="error">{error}</div>}

      {result && (
        <div className="result">
          <h3>Trip Plan</h3>
          <MapView geometry={result.route.geometry} />
          <LogGallery days={result.days} />
        </div>
      )}
    </div>
  )
}