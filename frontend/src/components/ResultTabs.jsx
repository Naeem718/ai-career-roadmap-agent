import { useState } from "react"

export default function ResultTabs({ data, onReset }) {
  const [tab, setTab] = useState(0)
  const tabs = ["📍 Roadmap", "📚 Resources", "💻 Projects", "👤 Profile"]
  const phaseColors = ["border-blue-500", "border-purple-500", "border-green-500"]

  return (
    <div className="min-h-screen bg-gray-900 p-6">
      <h1 className="text-2xl font-bold text-white text-center mb-6">
        Your Personalized Career Roadmap 🎯
      </h1>

      <div className="flex gap-2 mb-6 overflow-x-auto justify-center">
        {tabs.map((t, i) => (
          <button
            key={i}
            onClick={() => setTab(i)}
            className={`px-4 py-2 rounded-lg font-medium whitespace-nowrap transition ${
              tab === i ? "bg-blue-600 text-white" : "bg-gray-700 text-gray-300"
            }`}
          >
            {t}
          </button>
        ))}
      </div>

      <div className="max-w-3xl mx-auto">
        {/* Roadmap Tab */}
        {tab === 0 && (
          <div className="space-y-4">
            {data.roadmap?.phases?.map((phase, i) => (
              <div key={i} className={`bg-gray-800 border-l-4 ${phaseColors[i]} rounded-xl p-6`}>
                <div className="flex justify-between items-center mb-3">
                  <h3 className="text-xl font-bold text-white">
                    Phase {phase.phase}: {phase.title}
                  </h3>
                  <span className="text-gray-400 text-sm">{phase.duration}</span>
                </div>
                <div className="flex flex-wrap gap-2 mb-3">
                  {phase.skills?.map((skill, j) => (
                    <span key={j} className="bg-gray-700 text-gray-300 px-3 py-1 rounded-full text-sm">
                      {skill}
                    </span>
                  ))}
                </div>
                <p className="text-gray-400 text-sm">🎯 {phase.milestone}</p>
              </div>
            ))}
          </div>
        )}

        {/* Resources Tab */}
        {tab === 1 && (
          <div className="space-y-6">
            <div>
              <h3 className="text-xl font-bold text-white mb-4">📖 Free Resources</h3>
              <div className="space-y-3">
                {data.resources?.free_resources?.map((res, i) => (
                  <div key={i} className="bg-gray-800 rounded-xl p-4 flex justify-between items-center">
                    <div>
                      <p className="text-white font-medium">{res.name}</p>
                      <p className="text-gray-400 text-sm">{res.platform}</p>
                    </div>
                    <span className="text-blue-400 text-sm">{res.duration}</span>
                  </div>
                ))}
              </div>
            </div>
            <div>
              <h3 className="text-xl font-bold text-white mb-4">🏆 Certifications</h3>
              <div className="space-y-3">
                {data.resources?.certifications?.map((cert, i) => (
                  <div key={i} className="bg-gray-800 rounded-xl p-4 flex justify-between items-center">
                    <div>
                      <p className="text-white font-medium">{cert.name}</p>
                      <p className="text-gray-400 text-sm">{cert.provider}</p>
                    </div>
                    <span className={`text-sm px-3 py-1 rounded-full ${
                      cert.cost === "Free" ? "bg-green-900 text-green-300" : "bg-yellow-900 text-yellow-300"
                    }`}>
                      {cert.cost}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* Projects Tab */}
        {tab === 2 && (
          <div className="space-y-4">
            {data.projects?.projects?.map((project, i) => (
              <div key={i} className="bg-gray-800 rounded-xl p-6">
                <div className="flex justify-between items-center mb-2">
                  <h3 className="text-lg font-bold text-white">{project.title}</h3>
                  <span className={`text-xs px-3 py-1 rounded-full ${
                    project.level === "beginner" ? "bg-green-900 text-green-300" :
                    project.level === "intermediate" ? "bg-yellow-900 text-yellow-300" :
                    "bg-red-900 text-red-300"
                  }`}>
                    {project.level}
                  </span>
                </div>
                <p className="text-gray-400 mb-3">{project.description}</p>
                <div className="flex flex-wrap gap-2 mb-2">
                  {project.skills_used?.map((skill, j) => (
                    <span key={j} className="bg-gray-700 text-gray-300 px-2 py-1 rounded text-xs">
                      {skill}
                    </span>
                  ))}
                </div>
                <p className="text-blue-400 text-sm">⏱️ {project.estimated_time}</p>
              </div>
            ))}
          </div>
        )}

        {/* Profile Tab */}
        {tab === 3 && (
          <div className="bg-gray-800 rounded-xl p-6">
            <h3 className="text-xl font-bold text-white mb-4">Your Profile</h3>
            <div className="space-y-3">
              <div className="flex justify-between">
                <span className="text-gray-400">Interest:</span>
                <span className="text-white font-medium">{data.user_profile?.interest}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-400">Level:</span>
                <span className="text-white font-medium capitalize">{data.user_profile?.level}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-400">Goal:</span>
                <span className="text-white font-medium">{data.user_profile?.goal}</span>
              </div>
              <div>
                <span className="text-gray-400 block mb-2">Focus Areas:</span>
                <div className="flex flex-wrap gap-2">
                  {data.user_profile?.focus_areas?.map((area, i) => (
                    <span key={i} className="bg-blue-900 text-blue-300 px-3 py-1 rounded-full text-sm">
                      {area}
                    </span>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}
      </div>

      <div className="text-center mt-8">
        <button
          onClick={onReset}
          className="bg-gray-700 hover:bg-gray-600 text-white px-6 py-3 rounded-xl transition"
        >
          ← Start Over
        </button>
      </div>
    </div>
  )
}
