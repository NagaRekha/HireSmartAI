function DashboardCards() {
  const cards = [
    {
      title: "Resumes Scanned",
      value: "0",
      color: "bg-blue-500",
    },
    {
      title: "Average Match",
      value: "0%",
      color: "bg-green-500",
    },
    {
      title: "Strong Candidates",
      value: "0",
      color: "bg-purple-500",
    },
    {
      title: "Job Descriptions",
      value: "0",
      color: "bg-orange-500",
    },
  ];

  return (
    <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mt-10">
      {cards.map((card) => (
        <div
          key={card.title}
          className="bg-white rounded-xl shadow-md p-6 text-center"
        >
          <div
            className={`${card.color} w-14 h-14 rounded-full mx-auto mb-4`}
          ></div>

          <h3 className="text-gray-500">{card.title}</h3>

          <h1 className="text-3xl font-bold mt-2">
            {card.value}
          </h1>
        </div>
      ))}
    </div>
  );
}

export default DashboardCards;