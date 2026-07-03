import { Routes, Route } from "react-router-dom";

import Home from "./pages/Home";
import ResumeAnalyzer from "./pages/ResumeAnalyzer";
import JDAnalyzer from "./pages/JDAnalyzer";
import CompareAnalyzer from "./pages/CompareAnalyzer";

function App() {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/resume" element={<ResumeAnalyzer />} />
      <Route path="/jd" element={<JDAnalyzer />} />
      <Route path="/compare" element={<CompareAnalyzer />} />
    </Routes>
  );
}

export default App;