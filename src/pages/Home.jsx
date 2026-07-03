import Header from "../components/Header";
import AnalyzerCard from "../components/AnalyzerCard";

function Home() {
  return (
    <div className="min-h-screen bg-slate-100">

      <Header />

      <div className="max-w-6xl mx-auto py-12 px-6">

        <h2 className="text-4xl font-bold text-center">
          Choose an Analyzer
        </h2>

        <p className="text-center text-gray-600 mt-3 mb-10">
          Select the option based on what information you have.
        </p>

        <div className="grid md:grid-cols-3 gap-8">

          <AnalyzerCard
            icon="📄"
            title="Resume Analyzer"
            description="Upload or paste a resume to extract candidate information."
            buttonText="Open"
            path="/resume"
          />

          <AnalyzerCard
            icon="📋"
            title="JD Analyzer"
            description="Upload or paste a Job Description to analyze hiring requirements."
            buttonText="Open"
            path="/jd"
          />

          <AnalyzerCard
            icon="🔄"
            title="JD vs Resume"
            description="Compare a resume against a Job Description."
            buttonText="Open"
            path="/compare"
          />

        </div>

      </div>

    </div>
  );
}

export default Home;