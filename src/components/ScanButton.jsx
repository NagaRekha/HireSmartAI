function ScanButton() {

  const handleScan = () => {
    alert("🔍 Resume Scanned Successfully!");
  };

  return (
    <div className="text-center mt-10">

      <button
        onClick={handleScan}
        className="bg-purple-700 hover:bg-purple-800 text-white text-xl font-bold px-10 py-4 rounded-xl shadow-lg"
      >
        🚀 Scan Resume
      </button>

    </div>
  );
}

export default ScanButton;