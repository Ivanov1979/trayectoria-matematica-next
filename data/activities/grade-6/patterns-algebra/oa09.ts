import type { OAActivityCollection } from "@/types/activity";

export const oa09: OAActivityCollection = {
    id: "6B-PA-OA09",

    gradeLevel: 6,

    field: {
        es: "Patrones y Álgebra",
        en: "Patterns and Algebra",
    },

    oa: {
        code: "OA09",

        title: {
            es: "Relaciones entre variables",
            en: "Relationships between variables",
        },
    },

    chapters: [
        {
            id: "oa09-chapter-01",

            title: {
                es: "Relaciones entre variables",
                en: "Relationships between variables",
            },

            description: {
                es: "Descubrir patrones y relaciones entre valores antes de expresar la relación mediante variables.",
                en: "Discover patterns and relationships between values before expressing the relationship using variables.",
            },

            activities: [
                {
                    id: "oa09-pattern-001",

                    order: 1,

                    title: {
                        es: "Descubre el patrón",
                        en: "Discover the pattern",
                    },

                    type: "sequence-completion",

                    skill: "Representar",

                    difficulty: "Fácil",

                    instructions: {
                        es: "Observa la secuencia y completa el número que falta.",
                        en: "Look at the sequence and complete the missing number.",
                    },

                    sequence: [
                        {
                            value: 5,
                        },
                        {
                            value: 8,
                        },
                        {
                            value: 11,
                        },
                        {
                            value: null,
                            input: true,
                        },
                        {
                            value: 17,
                        },
                        {
                            value: 20,
                        },
                    ],

                    correctAnswer: 14,

                    feedback: {
                        correct: {
                            message: {
                                es: "¡Muy bien! Completaste correctamente la secuencia.",
                                en: "Great job! You completed the sequence correctly.",
                            },

                            continueTo: "increase-question",
                        },

                        incorrect: {
                            message: {
                                es: "Observa nuevamente los números.",
                                en: "Look at the numbers again.",
                            },

                            hint: {
                                es: "Compara cuánto cambia un número respecto del anterior.",
                                en: "Compare how much each number changes from the previous one.",
                            },

                            revealAnswer: false,
                        },
                    },

                    followUp: {
                        id: "increase-question",

                        question: {
                            es: "¿Cuál es su aumento?",
                            en: "What is the increase?",
                        },

                        type: "number-input",

                        correctAnswer: 3,

                        feedback: {
                            correct: {
                                message: {
                                    es: "¡Excelente! Cada número aumenta en 3.",
                                    en: "Excellent! Each number increases by 3.",
                                },
                            },

                            incorrect: {
                                message: {
                                    es: "Observa los primeros dos números.",
                                    en: "Look at the first two numbers.",
                                },

                                hint: {
                                    es: "¿Cuánto debes sumar a 5 para obtener 8?",
                                    en: "How much do you need to add to 5 to get 8?",
                                },

                                revealAnswer: false,
                            },
                        },
                    },

                    explanation: {
                        showAfterCompletion: true,

                        text: {
                            es: "Cada término aumenta en 3.",
                            en: "Each term increases by 3.",
                        },

                        visual: [
                            {
                                from: 5,
                                to: 8,
                                change: "+3",
                            },
                            {
                                from: 8,
                                to: 11,
                                change: "+3",
                            },
                            {
                                from: 11,
                                to: 14,
                                change: "+3",
                            },
                            {
                                from: 14,
                                to: 17,
                                change: "+3",
                            },
                            {
                                from: 17,
                                to: 20,
                                change: "+3",
                            },
                        ],
                    },

                    completion: {
                        requiresSequenceAnswer: true,
                        requiresIncreaseAnswer: true,
                    },

                    nextActivity: "oa09-input-output-001",
                },

                {
                    id: "oa09-input-output-001",

                    order: 2,

                    title: {
                        es: "Número de entrada y número de salida",
                        en: "Input and output number",
                    },

                    type: "input-output",

                    skill: "Representar",

                    difficulty: "Fácil",

                    status: "planned",
                },

                {
                    id: "oa09-variable-x-001",

                    order: 3,

                    title: {
                        es: "¿Qué representa x?",
                        en: "What does x represent?",
                    },

                    type: "variable-discovery",

                    difficulty: "Fácil",

                    status: "planned",
                },

                {
                    id: "oa09-machine-001",

                    order: 4,

                    title: {
                        es: "La máquina",
                        en: "The machine",
                    },

                    type: "input-output-machine",

                    difficulty: "Medio",

                    status: "planned",
                },

                {
                    id: "oa09-relationship-001",

                    order: 5,

                    title: {
                        es: "Descubre la relación entre x e y",
                        en: "Discover the relationship between x and y",
                    },

                    type: "relationship-discovery",

                    difficulty: "Difícil",

                    status: "planned",
                },
            ],
        },
    ],
};