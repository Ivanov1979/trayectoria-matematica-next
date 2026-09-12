import type { MathActivity } from "@/types/activity";

export const oa09Activities: MathActivity[] = [
    {
        id: "oa09-represent-easy-01",
        grade: 6,
        subjectArea: "patterns-algebra",
        oa: "OA09",

        title: {
            es: "Completa la secuencia",
            en: "Complete the sequence",
        },

        skill: "represent",
        difficulty: "easy",

        questions: [
            {
                id: "sequence-01",
                prompt: {
                    es: "Observa la secuencia: 5, 8, 11, __, 17, 20. ¿Qué número falta?",
                    en: "Look at the sequence: 5, 8, 11, __, 17, 20. What number is missing?",
                },
                answer: 14,
                hint: {
                    es: "Observa cuánto aumenta cada número respecto del anterior.",
                    en: "Look at how much each number increases from the previous one.",
                },
            },
            {
                id: "sequence-increase-01",
                prompt: {
                    es: "¿Cuál es el aumento de la secuencia?",
                    en: "What is the increase in the sequence?",
                },
                answer: 3,
                hint: {
                    es: "Compara 5 con 8, luego 8 con 11.",
                    en: "Compare 5 with 8, then 8 with 11.",
                },
            },
        ],
    },
];