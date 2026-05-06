import { useState } from "react"
import API from "../services/api"

const UploadBox = () => {

  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)

  const handleUpload = async () => {
    console.log("BUTTON CLICKED")

    if (!file) return

    const formData = new FormData()
    formData.append("file", file)

    try {

      setLoading(true)

      const response = await API.post(
        "upload/",
        formData
      )

      setResult(response.data)
      console.log(response.data)

    } catch (error) {
      console.log("UPLOAD ERROR:", error.response || error)
    } finally {
      setLoading(false)
    }
  }

    return (
    <div className="bg-white/5 backdrop-blur-lg border border-white/10 shadow-2xl rounded-2xl p-8 w-full max-w-2xl">

        <div className="flex flex-col gap-6">

        <input
            type="file"
            accept=".pdf,.png,.jpg,.jpeg"
            onChange={(e) => {
            console.log(e.target.files[0])
            setFile(e.target.files[0])
            }}
            className="block w-full text-sm text-gray-300
            file:mr-4 file:py-2 file:px-4
            file:rounded-lg file:border-0
            file:text-sm file:font-semibold
            file:bg-white file:text-black
            hover:file:bg-gray-200"
        />

        <button
            type="button"
            onClick={handleUpload}
            className="bg-white text-black px-6 py-3 rounded-xl font-semibold hover:scale-105 transition"
        >
            {loading ? "Analyzing..." : "Upload & Analyze"}
        </button>

        </div>

        {result && (

            <div className="mt-8 text-left">

            <div className="mb-8">

            <h2 className="text-3xl font-bold">
                AI Analysis Result
            </h2>

            <p className="text-gray-400 mt-2">
                OCR + LLM powered medical report analysis
            </p>

            </div>

            {/* Metrics */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-5 mb-10">

            {result.metrics?.map((metric, index) => (

                <div
                key={index}
                className="
                bg-zinc-900/80
                border border-zinc-800
                p-5
                rounded-2xl
                hover:border-purple-500/40
                transition
                shadow-lg
                ">
                <div className="flex items-center justify-between mb-3">

                    <h3 className="text-lg font-semibold text-white">
                        {metric.name}
                    </h3>

                    <span className="bg-green-500/20 text-green-400 text-xs px-3 py-1 rounded-full">
                        Normal
                    </span>

                </div>

                <p className="text-gray-400">
                    Value: {metric.value}
                </p>

                <p className="text-gray-500 text-sm">
                    {metric.unit}
                </p>
                </div>

            ))}

            </div>

            {/* Explanation */}
            <div className="
            bg-zinc-900/80
            border border-zinc-800
            p-8
            rounded-2xl
            max-h-[500px]
            overflow-y-auto
            shadow-lg
            ">

            <h3 className="text-xl font-bold mb-4">
                AI Explanation
            </h3>

            <p className="text-gray-300 whitespace-pre-line leading-8 text-[15px]">
                {result.explanation}
            </p>

            </div>

        </div>

        )}

    </div>
    )
}

export default UploadBox