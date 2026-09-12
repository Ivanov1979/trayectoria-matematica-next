export default function LearningPathCard() {
    return (
        <section className="rounded-[28px] bg-white/90 p-8 shadow-xl backdrop-blur-sm md:p-10">
            {/* Section heading */}
            <p className="text-sm font-bold uppercase tracking-[0.18em] text-[#6730DF]">
                Tu camino de aprendizaje
            </p>

            <h2 className="mt-3 text-4xl font-bold leading-tight text-[#10204F]">
                ¿Qué es Trayectoria Matemática?
            </h2>

            <p className="mt-5 leading-7 text-[#10204F]">
                Trayectoria Matemática es una plataforma de aprendizaje que organiza
                actividades matemáticas en una progresión que permite avanzar desde la
                comprensión inicial hasta formas de razonamiento matemático cada vez
                más complejas.
            </p>

            {/* Learning trajectory */}
            <div className="mt-8">
                {/* Representar */}
                <div className="border-b border-dashed border-[#B8A7E8] pb-5">
                    <div className="flex gap-4">
                        <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full bg-[#6730DF] font-bold text-white">
                            R
                        </div>

                        <div>
                            <h3 className="text-xl font-bold text-[#6730DF]">
                                Representar
                            </h3>

                            <p className="mt-1 leading-6 text-[#10204F]">
                                Expresa ideas matemáticas mediante números, diagramas, tablas y
                                otras representaciones.
                            </p>
                        </div>
                    </div>
                </div>

                {/* Modelar */}
                <div className="border-b border-dashed border-[#B8A7E8] py-5">
                    <div className="flex gap-4">
                        <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full bg-[#6730DF] font-bold text-white">
                            M
                        </div>

                        <div>
                            <h3 className="text-xl font-bold text-[#6730DF]">
                                Modelar
                            </h3>

                            <p className="mt-1 leading-6 text-[#10204F]">
                                Relaciona situaciones y fenómenos con representaciones
                                matemáticas.
                            </p>
                        </div>
                    </div>
                </div>

                {/* Resolver problemas */}
                <div className="border-b border-dashed border-[#B8A7E8] py-5">
                    <div className="flex gap-4">
                        <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full bg-[#6730DF] font-bold text-white">
                            P
                        </div>

                        <div>
                            <h3 className="text-xl font-bold text-[#6730DF]">
                                Resolver problemas
                            </h3>

                            <p className="mt-1 leading-6 text-[#10204F]">
                                Utiliza estrategias y conocimientos matemáticos para enfrentar
                                diferentes problemas.
                            </p>
                        </div>
                    </div>
                </div>

                {/* Argumentar y comunicar */}
                <div className="pt-5">
                    <div className="flex gap-4">
                        <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full bg-[#6730DF] font-bold text-white">
                            A
                        </div>

                        <div>
                            <h3 className="text-xl font-bold text-[#6730DF]">
                                Argumentar y comunicar
                            </h3>

                            <p className="mt-1 leading-6 text-[#10204F]">
                                Explica procedimientos, comunica ideas y fundamenta el
                                razonamiento matemático.
                            </p>
                        </div>
                    </div>
                </div>
            </div>

            {/* Final message */}
            <div className="mt-8 rounded-2xl bg-[#F4F0FF] p-5">
                <p className="leading-7 text-[#10204F]">
                    <span className="mr-2 text-xl text-[#6730DF]">★</span>
                    Cada actividad forma parte de una trayectoria. A medida que avanzas,
                    las preguntas aumentan progresivamente en desafío y te ayudan a
                    desarrollar diferentes formas de pensar matemáticamente.
                </p>
            </div>
        </section>
    );
}