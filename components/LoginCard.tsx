export default function LoginCard() {
    return (
        <div className="mt-8 w-full max-w-[410px] rounded-[20px] bg-white p-7 shadow-xl">
            <h2 className="text-2xl font-bold text-[#10204F]">
                Iniciar sesión
            </h2>

            <form className="mt-6">
                <label
                    htmlFor="email"
                    className="mb-2 block font-semibold text-[#10204F]"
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
                    className="mb-2 block font-semibold text-[#10204F]"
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
    );
}