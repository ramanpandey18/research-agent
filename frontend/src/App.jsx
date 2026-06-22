// frontend/src/App.jsx
import { useState } from "react"
import axios from "axios"
import ReactMarkdown from "react-markdown"
import "./App.css"

const API = "http://localhost:8000"

export default function App() {
  const [query, setQuery]     = useState("")
  const [report, setReport]   = useState("")
  const [steps, setSteps]     = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError]     = useState("")
  const [done, setDone]       = useState(false)

  async function handleResearch() {
    if (!query.trim()) return
    setLoading(true)
    setReport("")
    setSteps([])
    setError("")
    setDone(false)

    try {
      const res = await axios.post(`${API}/research`, { query })
      setReport(res.data.report)
      setSteps(res.data.sub_questions)
      setDone(true)
    } catch (e) {
      setError(
        e.response?.data?.detail ||
        "Something went wrong. Is the backend running on port 8000?"
      )
    } finally {
      setLoading(false)
    }
  }

  function handleClear() {
    setQuery("")
    setReport("")
    setSteps([])
    setError("")
    setDone(false)
  }

  return (
    <div className="app">

      {/* Header */}
      <header>
        <div className="header-icon">🔬</div>
        <h1>Multi-Agent Research Assistant</h1>
        <p>Planner Agent → Researcher Agent → Writer Agent</p>
        <div className="badges">
          <span className="badge">LLaMA 3.3 70B</span>
          <span className="badge">LangGraph</span>
          <span className="badge">DuckDuckGo</span>
          <span className="badge">Free & Open Source</span>
        </div>
      </header>

      {/* Search */}
      <div className="search-section">
        <div className="search-box">
          <input
            type="text"
            placeholder="e.g. Impact of AI on software engineering jobs in 2025"
            value={query}
            onChange={e => setQuery(e.target.value)}
            onKeyDown={e => e.key === "Enter" && !loading && handleResearch()}
            disabled={loading}
          />
          <button
            onClick={handleResearch}
            disabled={loading || !query.trim()}
            className="btn-primary"
          >
            {loading ? "Researching..." : "Research →"}
          </button>
          {done && (
            <button onClick={handleClear} className="btn-clear">
              Clear
            </button>
          )}
        </div>
        <p className="hint">Press Enter or click Research. Takes ~30 seconds.</p>
      </div>

      {/* Error */}
      {error && (
        <div className="error-box">
          <span>❌</span> {error}
        </div>
      )}

      {/* Loading State */}
      {loading && (
        <div className="loading-box">
          <div className="spinner" />
          <div className="agent-steps">
            <div className="agent-step active">⚙️  Planner Agent — breaking query into sub-questions...</div>
            <div className="agent-step">🔍  Researcher Agent — searching the web for each question...</div>
            <div className="agent-step">✍️  Writer Agent — synthesizing final report...</div>
          </div>
        </div>
      )}

      {/* Sub Questions */}
      {steps.length > 0 && (
        <div className="card">
          <h3>📋 Research Plan <span className="tag">Planner Agent</span></h3>
          <ol>
            {steps.map((q, i) => (
              <li key={i}>{q}</li>
            ))}
          </ol>
        </div>
      )}

      {/* Report */}
      {report && (
        <div className="card report-card">
          <div className="report-header">
            <h3>📄 Research Report <span className="tag">Writer Agent</span></h3>
            <button
              className="btn-copy"
              onClick={() => navigator.clipboard.writeText(report)}
            >
              Copy Report
            </button>
          </div>
          <div className="report-body">
            <ReactMarkdown>{report}</ReactMarkdown>
          </div>
        </div>
      )}

      {/* Footer */}
      <footer>
        Built with LangGraph · Groq · DuckDuckGo · FastAPI · React
        <br />
        <a href="https://github.com" target="_blank" rel="noreferrer">
          View on GitHub
        </a>
      </footer>

    </div>
  )
}