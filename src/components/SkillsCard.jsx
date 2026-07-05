export default function SkillsCard() {
  return (
    <div className="bg-white shadow rounded-xl p-6">

      <h2 className="text-2xl font-bold mb-4">
        🔥 Skills Analysis
      </h2>

      <h3 className="font-semibold">Candidate Strong Skills</h3>

      <ul>
        <li>✔ Liberate</li>
        <li>✔ STA</li>
        <li>✔ HSPICE</li>
        <li>✔ Python</li>
      </ul>

      <br />

      <h3 className="font-semibold">JD Skills Found</h3>

      <ul>
        <li>✔ Liberate</li>
        <li>✔ STA</li>
      </ul>

      <br />

      <h3 className="font-semibold">
        Critical Skills Missing
      </h3>

      <ul>
        <li>✘ PrimeLib</li>
        <li>✘ Perl</li>
      </ul>

    </div>
  );
}