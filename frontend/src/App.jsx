import { useState } from "react"
import axios from "axios"

export default function App() {
  const [keyword, setKeyword] = useState("")
  const [maxResults, setMaxResults] = useState(10)
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  const handleScrape = async () => {
    if (!keyword.trim()) {
      setError("Please enter a keyword!")
      return
    }

    setLoading(true)
    setError(null)
    setResult(null)

    try {
      const response = await axios.post("http://127.0.0.1:8000/scrape", {
        keyword: keyword,
        max_results: maxResults
      })
      setResult(response.data)
    } catch (err) {
      setError("Something went wrong. Make sure the API is running!")
    } finally {
      setLoading(false)
    }
  }

  const handleDownload = async () => {
    window.open(`http://127.0.0.1:8000/download/${keyword}`, "_blank")
  }

  return (
    <div className="min-h-screen bg-gray-950 text-white flex flex-col items-center justify-start py-16 px-4">
      
      {/* Header */}
      <div className="mb-10 text-center">
        <h1 className="text-4xl font-bold text-white mb-2">
          🎯 Lead Generator
        </h1>
        <p className="text-gray-400 text-lg">
          Find potential clients from Google Maps instantly
        </p>
      </div>

      {/* Input Card */}
      <div className="bg-gray-900 rounded-2xl p-8 w-full max-w-xl shadow-xl border border-gray-800">
        
        {/* Keyword Input */}
        <div className="mb-5">
          <label className="block text-sm text-gray-400 mb-2">
            Business Type + City
          </label>
          <input
            type="text"
            placeholder='e.g. "salons Indore" or "cafes Bhopal"'
            value={keyword}
            onChange={(e) => setKeyword(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && handleScrape()}
            className="w-full bg-gray-800 text-white rounded-xl px-4 py-3 outline-none border border-gray-700 focus:border-blue-500 transition"
          />
        </div>

        {/* Max Results */}
        <div className="mb-6">
          <label className="block text-sm text-gray-400 mb-2">
            Max Results: <span className="text-white font-bold">{maxResults}</span>
          </label>
          <input
            type="range"
            min={5}
            max={20}
            value={maxResults}
            onChange={(e) => setMaxResults(Number(e.target.value))}
            className="w-full accent-blue-500"
          />
          <div className="flex justify-between text-xs text-gray-500 mt-1">
            <span>5</span>
            <span>20</span>
          </div>
        </div>

        {/* Scrape Button */}
        <button
          onClick={handleScrape}
          disabled={loading}
          className="w-full bg-blue-600 hover:bg-blue-500 disabled:bg-gray-700 disabled:cursor-not-allowed text-white font-bold py-3 rounded-xl transition text-lg"
        >
          {loading ? "⏳ Scraping... Please wait" : "🚀 Generate Leads"}
        </button>
      </div>

      {/* Error */}
      {error && (
        <div className="mt-6 bg-red-900 border border-red-700 text-red-300 px-6 py-4 rounded-xl max-w-xl w-full">
          ❌ {error}
        </div>
      )}

      {/* Results Card */}
      {result && (
        <div className="mt-8 bg-gray-900 rounded-2xl p-8 w-full max-w-xl shadow-xl border border-gray-800">
          
          <h2 className="text-2xl font-bold mb-6 text-center">
            ✅ Leads Generated!
          </h2>

          {/* Stats */}
          <div className="grid grid-cols-3 gap-4 mb-8">
            <div className="bg-gray-800 rounded-xl p-4 text-center">
              <p className="text-3xl font-bold text-white">{result.total_leads}</p>
              <p className="text-gray-400 text-sm mt-1">Total Leads</p>
            </div>
            <div className="bg-red-950 border border-red-800 rounded-xl p-4 text-center">
              <p className="text-3xl font-bold text-red-400">{result.hot_leads}</p>
              <p className="text-gray-400 text-sm mt-1">🔥 Hot Leads</p>
            </div>
            <div className="bg-green-950 border border-green-800 rounded-xl p-4 text-center">
              <p className="text-3xl font-bold text-green-400">{result.has_website}</p>
              <p className="text-gray-400 text-sm mt-1">🌐 Has Website</p>
            </div>
          </div>

          {/* Download Button */}
          <button
            onClick={handleDownload}
            className="w-full bg-green-600 hover:bg-green-500 text-white font-bold py-3 rounded-xl transition text-lg"
          >
            📥 Download Excel File
          </button>
        </div>
      )}

      {/* Footer */}
      <p className="mt-12 text-gray-600 text-sm">
        Built for digital marketing lead generation 🚀
      </p>

    </div>
  )
}