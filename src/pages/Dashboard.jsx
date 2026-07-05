import CandidateCard from "../components/CandidateCard";
import ExperienceCard from "../components/ExperienceCard";
import SkillsCard from "../components/SkillsCard";
import ScoreCard from "../components/ScoreCard";

export default function Dashboard() {
  return (
    <div className="min-h-screen bg-gray-100 p-8">

      <h1 className="text-4xl font-bold text-center mb-8">
        HireSmart AI
      </h1>

      <div className="grid gap-6">

        <CandidateCard />

        <ExperienceCard />

        <SkillsCard />

        <ScoreCard />

      </div>

    </div>
  );
}