
import { useState } from "react";
import { ArrowUp, LoaderCircle } from "lucide-react";
export default function ChatInput({ onSend, loading, disabled }) {
    const [question, setQuestion] = useState("");
    const handleSubmit = async (event) => {
        event.preventDefault();
        const value = question.trim();
        if (!value || loading || disabled) return;

        setQuestion("");
        await onSend(value);
    };
    return (
        <form onSubmit={handleSubmit} className="flex gap-3">
            <input
                value={question}
                onChange={(event) => setQuestion(event.target.value)}
                disabled={disabled || loading}
                placeholder={
                    disabled
                        ? "Process a video before asking questions..."
                        : "Ask anything about this video..."
                }
                className="min-w-0 flex-1 rounded-xl border border-zinc-700 bg-zinc-900 px-4 py-3 text-sm outline-none placeholder:text-zinc-600 focus:border-indigo-500 disabled:opacity-50"
            />
            <button
                type="submit"
                disabled={disabled || loading || !question.trim()}
                className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-indigo-500 text-white hover:bg-indigo-400 disabled:opacity-40"
            >
                {loading ? (
                    <LoaderCircle className="animate-spin" size={19} />
                ) : (
                    <ArrowUp size={20} />
                )}
            </button>
        </form>
    );
}
