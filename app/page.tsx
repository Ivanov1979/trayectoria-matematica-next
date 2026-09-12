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
        <section className="rounded-[28px] bg-white/90 p-8 shadow-xl backdrop-blur-sm md:p-10">
          <p className="text-sm font-bold uppercase tracking-[0.18em] text-[#6730DF]">
            Tu camino de aprendizaje
          </p>

          <h2 className="mt-3 text-4xl font-bold leading-tight">
            ¿Qué es Trayectoria Matemática?
          </h2>

          <p className="mt-5 leading-7">
            Trayectoria Matemática es una plataforma de aprendizaje que
            organiza actividades matemáticas en una progresión que permite
            avanzar desde la comprensión inicial hasta formas de razonamiento
            matemático cada vez más complejas.
          </p>

          {/* LEARNING TRAJECTORY */}
          <div className="mt-8">

            <div className="border-b border-dashed border-[#B8A7E8] pb-5">
              <div className="flex gap-4">
                <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full bg-[#6730DF] font-bold text-white">
                  R
                </div>

                <div>
                  <h3 className="text-xl font-bold text-[#6730DF]">
                    Representar
                  </h3>

                  <p className="mt-1 leading-6">
                    Expresa ideas matemáticas mediante números, diagramas,
                    tablas y otras representaciones.
                  </p>
                </div>
              </div>
            </div>

            <div className="border-b border-dashed border-[#B8A7E8] py-5">
              <div className="flex gap-4">
                <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full bg-[#6730DF] font-bold text-white">
                  M
                </div>

                <div>
                  <h3 className="text-xl font-bold text-[#6730DF]">
                    Modelar
                  </h3>

                  <p className="mt-1 leading-6">
                    Relaciona situaciones y fenómenos con representaciones
                    matemáticas.
                  </p>
                </div>
              </div>
            </div>

            <div className="border-b border-dashed border-[#B8A7E8] py-5">
              <div className="flex gap-4">
                <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full bg-[#6730DF] font-bold text-white">
                  P
                </div>

                <div>
                  <h3 className="text-xl font-bold text-[#6730DF]">
                    Resolver problemas
                  </h3>

                  <p className="mt-1 leading-6">
                    Utiliza estrategias y conocimientos matemáticos para
                    enfrentar diferentes problemas.
                  </p>
                </div>
              </div>
            </div>

            <div className="pt-5">
              <div className="flex gap-4">
                <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full bg-[#6730DF] font-bold text-white">
                  A
                </div>

                <div>
                  <h3 className="text-xl font-bold text-[#6730DF]">
                    Argumentar y comunicar
                  </h3>

                  <p className="mt-1 leading-6">
                    Explica procedimientos, comunica ideas y fundamenta el
                    razonamiento matemático.
                  </p>
                </div>
              </div>
            </div>

          </div>

          {/* FINAL MESSAGE */}
          <div className="mt-8 rounded-2xl bg-[#F4F0FF] p-5">
            <p className="leading-7">
              <span className="mr-2 text-xl">★</span>
              Cada actividad forma parte de una trayectoria. A medida que
              avanzas, las preguntas aumentan progresivamente en desafío y te
              ayudan a desarrollar diferentes formas de pensar matemáticamente.
            </p>
          </div>
        </section>

      </div>
    </main>
  );
}