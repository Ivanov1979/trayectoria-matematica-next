import LearningPathCard from "@/components/LearningPathCard";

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

          {/* LOGIN CARD */}
          <div className="mt-8 w-full max-w-[410px] rounded-[20px] bg-white p-7 shadow-xl">
            <h2 className="text-2xl font-bold">
              Iniciar sesión
            </h2>

            <form className="mt-6">
              <label
                htmlFor="email"
                className="mb-2 block font-semibold"
              >
                Correo electrónico
              </label>

              <input
                id="email"
                name="email"
                type="email"
                placeholder="correo@ejemplo.com"
                className="mb-5 h-[46px] w-full rounded-[10px] border-2 border-[#243B6B] bg-white px-3 text-[#24223A] outline-none"
              />

              <label
                htmlFor="password"
                className="mb-2 block font-semibold"
              >
                Contraseña
              </label>

              <input
                id="password"
                name="password"
                type="password"
                placeholder="Ingresa tu contraseña"
                className="mb-6 h-[46px] w-full rounded-[10px] border-2 border-[#243B6B] bg-white px-3 text-[#24223A] outline-none"
              />

              <button
                type="submit"
                className="w-full rounded-[10px] bg-[#6730DF] px-4 py-3 font-bold text-white transition hover:bg-[#5724C9]"
              >
                Ingresar
              </button>
            </form>

            <button
              type="button"
              className="mt-5 w-full text-center font-semibold text-[#6730DF]"
            >
              Crear una cuenta
            </button>
          </div>
        </section>

        {/* RIGHT SIDE */}
        <LearningPathCard />

      </div>
    </main>
  );
}