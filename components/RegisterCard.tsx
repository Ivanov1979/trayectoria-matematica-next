"use client";

import { FormEvent, useState } from "react";

export default function RegisterCard() {
    const [message, setMessage] = useState("");

    async function handleSubmit(event: FormEvent<HTMLFormElement>) {
        event.preventDefault();

        const formData = new FormData(event.currentTarget);

        const user = {
            firstName: formData.get("firstName"),
            lastName: formData.get("lastName"),
            email: formData.get("email"),
            password: formData.get("password"),
            role: formData.get("role"),
        };

        const response = await fetch("/api/register", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify(user),
        });

        const data = await response.json();

        setMessage(data.message);

        if (response.ok) {
            event.currentTarget.reset();
        }
    }

    return (
        <section className="max-w-md mx-auto p-6 border rounded-lg shadow">
            <h2 className="text-2xl font-bold mb-6">
                Create Account
            </h2>

            <form onSubmit={handleSubmit} className="space-y-4">

                <div>
                    <label
                        htmlFor="firstName"
                        className="block font-medium mb-1"
                    >
                        First Name
                    </label>

                    <input
                        id="firstName"
                        name="firstName"
                        type="text"
                        required
                        className="w-full border rounded px-3 py-2"
                    />
                </div>

                <div>
                    <label
                        htmlFor="lastName"
                        className="block font-medium mb-1"
                    >
                        Last Name
                    </label>

                    <input
                        id="lastName"
                        name="lastName"
                        type="text"
                        required
                        className="w-full border rounded px-3 py-2"
                    />
                </div>

                <div>
                    <label
                        htmlFor="email"
                        className="block font-medium mb-1"
                    >
                        Email
                    </label>

                    <input
                        id="email"
                        name="email"
                        type="email"
                        required
                        className="w-full border rounded px-3 py-2"
                    />
                </div>

                <div>
                    <label
                        htmlFor="password"
                        className="block font-medium mb-1"
                    >
                        Password
                    </label>

                    <input
                        id="password"
                        name="password"
                        type="password"
                        required
                        className="w-full border rounded px-3 py-2"
                    />
                </div>

                <div>
                    <label
                        htmlFor="role"
                        className="block font-medium mb-1"
                    >
                        Role
                    </label>

                    <select
                        id="role"
                        name="role"
                        required
                        className="w-full border rounded px-3 py-2"
                    >
                        <option value="">Select a role</option>
                        <option value="teacher">Teacher</option>
                        <option value="student">Student</option>
                    </select>
                </div>

                <button
                    type="submit"
                    className="w-full bg-blue-600 text-white rounded px-4 py-2"
                >
                    Create Account
                </button>
            </form>

            {message && (
                <p className="mt-4 text-center">
                    {message}
                </p>
            )}
        </section>
    );
}