export type ActivitySkill =
    | "Representar"
    | "Modelar"
    | "Resolver problemas"
    | "Argumentar y comunicar";

export type ActivityDifficulty =
    | "Fácil"
    | "Medio"
    | "Difícil";

export type ActivityStatus =
    | "planned"
    | "active"
    | "completed";

export interface LocalizedText {
    es: string;
    en: string;
}

export interface SequenceItem {
    value: number | null;
    input?: boolean;
}

export interface CorrectFeedback {
    message: LocalizedText;
    continueTo?: string;
}

export interface IncorrectFeedback {
    message: LocalizedText;
    hint: LocalizedText;
    revealAnswer: boolean;
}

export interface ActivityFeedback {
    correct: CorrectFeedback;
    incorrect: IncorrectFeedback;
}

export interface FollowUpQuestion {
    id: string;
    question: LocalizedText;
    type: "number-input";
    correctAnswer: number;

    feedback: ActivityFeedback;
}

export interface ExplanationVisualItem {
    from: number;
    to: number;
    change: string;
}

export interface ActivityExplanation {
    showAfterCompletion: boolean;
    text: LocalizedText;
    visual: ExplanationVisualItem[];
}

export interface ActivityCompletion {
    requiresSequenceAnswer?: boolean;
    requiresIncreaseAnswer?: boolean;
}

export interface LearningActivity {
    id: string;
    order: number;

    title: LocalizedText;

    type:
    | "sequence-completion"
    | "input-output"
    | "variable-discovery"
    | "input-output-machine"
    | "relationship-discovery";

    skill?: ActivitySkill;
    difficulty: ActivityDifficulty;

    instructions?: LocalizedText;

    sequence?: SequenceItem[];

    correctAnswer?: number;

    feedback?: ActivityFeedback;

    followUp?: FollowUpQuestion;

    explanation?: ActivityExplanation;

    completion?: ActivityCompletion;

    nextActivity?: string;

    status?: ActivityStatus;
}

export interface LearningChapter {
    id: string;

    title: LocalizedText;

    description: LocalizedText;

    activities: LearningActivity[];
}

export interface LearningObjective {
    code: string;

    title: LocalizedText;
}

export interface OAActivityCollection {
    id: string;
    gradeLevel: number;

    field: LocalizedText;

    oa: LearningObjective;

    chapters: LearningChapter[];
}