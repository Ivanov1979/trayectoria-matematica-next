export type ActivitySkill =
    | "represent"
    | "model"
    | "solve-problems"
    | "reason-and-communicate";

export type ActivityDifficulty =
    | "easy"
    | "medium"
    | "hard";

export interface LocalizedText {
    es: string;
    en: string;
}

export interface ActivityQuestion {
    id: string;
    prompt: LocalizedText;
    answer: string | number;
    hint?: LocalizedText;
}

export interface MathActivity {
    id: string;
    grade: number;
    subjectArea: string;
    oa: string;

    title: LocalizedText;

    skill: ActivitySkill;
    difficulty: ActivityDifficulty;

    questions: ActivityQuestion[];
}