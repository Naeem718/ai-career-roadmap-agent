import { useState } from "react"
import InputForm from "./components/InputForm"
import ResultTabs from "./components/ResultTabs"

export default function App() {
  const [roadmapData, setRoadmapData] = useState(null)

  return (
    <div className="min-h-screen bg-gray-900 text-white">
      {!roadmapData ? (
        <InputForm onResult={setRoadmapData} />
      ) : (
        <ResultTabs data={roadmapData} onReset={() => setRoadmapData(null)} />
      )}
    </div>
  )
}
