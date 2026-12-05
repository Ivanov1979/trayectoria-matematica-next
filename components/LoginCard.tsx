"use client";

import { FormEvent, useState } from "react";
import { signIn } from "next-auth/react";

export default function LoginCard() {
    const [message, setMessage] = useState("");
    const [loading, setLoading] = useState(false);

    async function handleSubmit(event: FormEvent<HTMLFormElement>) {
        event.preventDefault();

        const formData = new FormData(event.currentTarget);

        const email = String(formData.get("email") || "").trim();
        const password = String(formData.get("password") || "");

        setMessage("");
        setLoading(true);

        try {
            const result = await signIn("credentials", {
                email,
                password,
                redirect: false,
            });

            if (result?.error) {
                setMessage("Correo o contraseña incorrectos.");
                return;
            }

            window.location.href = "/";
        } catch (error) {
            console.error("Login error:", error);
            setMessage("Ocurrió un error al iniciar sesión.");
        } finally {
            setLoading(false);
        }
    }

    return (
        <div className="mt-8 w-full max-w-[410px] rounded-[20px] bg-white p-7 shadow-xl">
            <h2 className="text-2xl font-bold text-[#10204F]">
                Iniciar sesión
            </h2>

            <form className="mt-6" onSubmit={handleSubmit}>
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
                    required
                    autoComplete="email"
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
                    required
                    autoComplete="current-password"
                    placeholder="Ingresa tu contraseña"
                    className="mb-6 h-[46px] w-full rounded-[10px] border-2 border-[#243B6B] bg-white px-3 text-[#24223A] outline-none"
                />

                <button
                    type="submit"
                    disabled={loading}
                    className="w-full rounded-[10px] bg-[#6730DF] px-4 py-3 font-bold text-white transition hover:bg-[#5724C9] disabled:cursor-not-allowed disabled:opacity-60"
                >
                    {loading ? "Ingresando..." : "Ingresar"}
                </button>
            </form>

            {message && (
                <p className="mt-4 text-center text-red-600">
                    {message}
                </p>
            )}

            <button
                type="button"
                onClick={() => {
                    window.location.href = "/register";
                }}
                className="mt-5 w-full text-center font-semibold text-[#6730DF]"
            >
                Crear una cuenta
            </button>
        </div>
    );
}