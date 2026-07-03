import { Link } from "react-router-dom";

function AnalyzerCard({ icon, title, description, buttonText, path }) {
  return (
    <div className="bg-white rounded-2xl shadow-lg p-8 hover:shadow-xl transition">

      <div className="text-5xl mb-5">
        {icon}
      </div>

      <h2 className="text-2xl font-bold">
        {title}
      </h2>

      <p className="text-gray-600 mt-3">
        {description}
      </p>

      <Link to={path}>
        <button className="mt-6 bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-lg">
          {buttonText}
        </button>
      </Link>

    </div>
  );
}

export default AnalyzerCard;