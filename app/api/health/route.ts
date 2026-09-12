import clientPromise from "@/lib/mongodb";

export async function GET() {
    try {
        const client = await clientPromise;

        const db = client.db("math_learning_platform");

        await db.command({ ping: 1 });

        return Response.json({
            success: true,
            message: "MongoDB connection successful",
            database: "math_learning_platform",
        });
    } catch (error) {
        console.error("MongoDB connection error:", error);

        return Response.json(
            {
                success: false,
                message: "MongoDB connection failed",
            },
            {
                status: 500,
            }
        );
    }
}