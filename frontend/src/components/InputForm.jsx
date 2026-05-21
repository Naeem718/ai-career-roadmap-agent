import { useState } from "react"
import axios from "axios"

export default function InputForm({ onResult }) {
  const [form, setForm] = useState({ interest: "AI", level: "beginner", goal: "Get a Job" })
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState("")

  const handleSubmit = async () => {
    setLoading(true)
    setError("")
    try {
      const res = await axios.post("http://localhost:8000/generate", form)
      onResult(res.data)
    } catch (err) {
      setError("Something went wrong. Make sure backend is running!")
    }
    setLoading(false)
  }

  return (
    <div className="min-h-screen bg-gray-900 flex items-center justify-center p-6">
      <div className="bg-gray-800 rounded-2xl p-8 w-full max-w-lg shadow-2xl">
        <h1 className="text-3xl font-bold text-center text-white mb-2">
          AI Career Roadmap Agent 🧠
        </h1>
        <p className="text-gray-400 text-center mb-8">Your personal AI career mentor</p>

        <div className="mb-6">
          <label className="text-gray-300 block mb-2 font-medium">Your Interest</label>
          <select
            className="w-full bg-gray-700 text-white p-3 rounded-lg border border-gray-600"
            value={form.interest}
            onChange={e => setForm({ ...form, interest: e.target.value })}
          >
            <option>AI</option>
            <option>Web Development</option>
            <option>Data Science</option>
            <option>Cybersecurity</option>
            <option>Cloud Computing</option>
          </select>
        </div>

        <div className="mb-6">
          <label className="text-gray-300 block mb-2 font-medium">Your Level</label>
          <div className="flex gap-4">
            {["beginner", "intermediate", "advanced"].map(lvl => (
              <label key={lvl} className="flex items-center gap-2 text-gray-300 cursor-pointer">
                <input
                  type="radio"
                  name="level"
                  value={lvl}
                  checked={form.level === lvl}
                  onChange={e => setForm({ ...form, level: e.target.value })}
                  className="accent-blue-500"
                />
                {lvl.charAt(0).toUpperCase() + lvl.slice(1)}
              </label>
            ))}
          </div>
        </div>

        <div className="mb-8">
          <label className="text-gray-300 block mb-2 font-medium">Your Goal</label>
          <select
            className="w-full bg-gray-700 text-white p-3 rounded-lg border border-gray-600"
            value={form.goal}
            onChange={e => setForm({ ...form, goal: e.target.value })}
          >
            <option>Get a Job</option>
            <option>Start Freelancing</option>
            <option>Build a Startup</option>
            <option>Learn New Skills</option>
          </select>
        </div>

        {error && <p className="text-red-400 text-center mb-4">{error}</p>}

        <button
          onClick={handleSubmit}
          disabled={loading}
          className="w-full bg-blue-600 hover:bg-blue-700 text-white font-bold py-4 rounded-xl text-lg transition disabled:opacity-50"
        >
          {loading ? "🤖 AI Agents are working..." : "Generate My Roadmap 🚀"}
        </button>
      </div>
    </div>
  )
}
