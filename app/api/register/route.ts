import { NextResponse } from "next/server";
import bcrypt from "bcryptjs";

import clientPromise from "@/lib/mongodb";

export async function POST(request: Request) {
    try {
        const body = await request.json();

        const {
            firstName,
            lastName,
            email,
            password,
            role,
        } = body;

        if (!firstName || !lastName || !email || !password || !role) {
            return NextResponse.json(
                { message: "All fields are required." },
                { status: 400 }
            );
        }

        if (role !== "teacher" && role !== "student") {
            return NextResponse.json(
                { message: "Invalid role." },
                { status: 400 }
            );
        }

        const client = await clientPromise;
        const db = client.db("math_learning_platform");

        const existingUser = await db.collection("users").findOne({
            email: email.toLowerCase(),
        });

        if (existingUser) {
            return NextResponse.json(
                { message: "A user with this email already exists." },
                { status: 409 }
            );
        }

        const passwordHash = await bcrypt.hash(password, 10);

        const result = await db.collection("users").insertOne({
            firstName,
            lastName,
            email: email.toLowerCase(),
            passwordHash,
            role,
            active: true,
            createdAt: new Date(),
        });

        return NextResponse.json(
            {
                message: "User created successfully.",
                userId: result.insertedId.toString(),
            },
            { status: 201 }
        );
    } catch (error) {
        console.error("Registration error:", error);

        return NextResponse.json(
            { message: "Unable to create user." },
            { status: 500 }
        );
    }
}