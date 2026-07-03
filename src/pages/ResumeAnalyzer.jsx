import Header from "../components/Header";

function ResumeAnalyzer() {
  return (
    <div className="min-h-screen bg-slate-100">
      <Header />

      <div className="max-w-5xl mx-auto p-8">

        <h2 className="text-4xl font-bold text-center mb-3">
          📄 Resume Analyzer
        </h2>

        <p className="text-center text-gray-600 mb-10">
          Upload a resume or paste resume content for AI analysis.
        </p>

        <div className="bg-white rounded-2xl shadow-lg p-8">

          <h3 className="text-2xl font-semibold mb-6">
            Upload Resume
          </h3>

          <input
            type="file"
            accept=".pdf,.doc,.docx"
            className="w-full border rounded-lg p-3"
          />

          <div className="text-center my-8 text-gray-500 font-semibold">
            OR
          </div>

          <textarea
            rows="10"
            placeholder="Paste resume text here..."
            className="w-full border rounded-lg p-4"
          ></textarea>

          <div className="text-center mt-8">
            <button className="bg-blue-600 hover:bg-blue-700 text-white px-10 py-3 rounded-lg text-lg">
              Analyze Resume
            </button>
          </div>

        </div>

      </div>
    </div>
  );
}

export default ResumeAnalyzer;