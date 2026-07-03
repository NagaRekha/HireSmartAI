import { useState } from "react";
import { FaFileUpload, FaUserTie } from "react-icons/fa";

function UploadCards() {
    const [resumeName, setResumeName] = useState("");
  return (
    <div className="grid md:grid-cols-2 gap-8 mt-10">

      {/* Job Description */}

      <div className="bg-white rounded-2xl shadow-lg p-8 text-center">

        <FaFileUpload
          className="text-blue-600 mx-auto mb-4"
          size={50}
        />

        <h2 className="text-2xl font-bold">
          Upload Job Description
        </h2>

        <p className="text-gray-500 mt-2">
          Upload or paste your JD
        </p>

        <button className="mt-6 bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700">
          Upload JD
        </button>

      </div>

      {/* Resume */}

      <div className="bg-white rounded-2xl shadow-lg p-8 text-center">

        <FaUserTie
          className="text-green-600 mx-auto mb-4"
          size={50}
        />

        <h2 className="text-2xl font-bold">
          Upload Resume
        </h2>

        <p className="text-gray-500 mt-2">
          PDF or DOCX files
        </p>

        <label className="mt-6 inline-block bg-green-600 hover:bg-green-700 text-white px-6 py-3 rounded-lg cursor-pointer">
  Upload Resume

  <input
    type="file"
    accept=".pdf,.doc,.docx"
    className="hidden"
    onChange={(e) => {
  const file = e.target.files[0];

  if (file) {
    setResumeName(file.name);
  }
}}
  />
</label>
{resumeName && (
  <p className="mt-4 text-green-600 font-semibold">
    ✅ {resumeName}
  </p>
)}
      </div>

    </div>
  );
}

export default UploadCards;