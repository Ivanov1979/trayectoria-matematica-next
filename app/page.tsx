import LearningPathCard from "@/components/LearningPathCard";
import LoginCard from "@/components/LoginCard";

export default function Home() {
  return (
    <main className="min-h-screen bg-[#61A8DF] px-6 py-10 text-[#10204F]">
      <div className="mx-auto grid min-h-[calc(100vh-5rem)] max-w-7xl gap-12 lg:grid-cols-2 lg:items-center">

        {/* LEFT SIDE */}
        <section className="flex flex-col justify-center">
          <h1 className="text-5xl font-bold leading-tight md:text-6xl">
            Trayectoria Matemática
          </h1>

          <p className="mt-5 text-2xl font-semibold">
            Construye tu trayectoria de aprendizaje matemático.
          </p>

          <p className="mt-4 max-w-xl text-lg leading-8">
            Aprende, practica y avanza paso a paso desarrollando tus
            habilidades matemáticas.
          </p>

          {/* ROLE BUTTONS */}
          <div className="mt-8 flex flex-wrap gap-4">
            <button
              type="button"
              className="rounded-xl bg-[#FFD447] px-7 py-3 font-bold text-[#10204F] shadow-md transition hover:scale-[1.02]"
            >
              Soy profesor
            </button>

            <button
              type="button"
              className="rounded-xl bg-white px-7 py-3 font-bold text-[#6730DF] shadow-md transition hover:scale-[1.02]"
            >
              Soy estudiante
            </button>
          </div>

          {/* LOGIN */}
          <LoginCard />
        </section>

        {/* RIGHT SIDE */}
        <LearningPathCard />

      </div>
    </main>
  );
}