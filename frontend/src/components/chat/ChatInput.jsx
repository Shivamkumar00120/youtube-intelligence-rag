
import { useState } from "react";
import { ArrowUp, LoaderCircle } from "lucide-react";

export default function ChatInput({
    onSend,
    loading = false,
    disabled = false,
}) {
    const [question, setQuestion] = useState("");

    const handleSend = async () => {
        const value = question.trim();

        if (!value || loading || disabled) return;

        setQuestion("");

        try {
            await onSend(value);
        } catch (error) {
            console.error("Message sending failed:", error);
        }
    };

    const handleSubmit = (event) => {
        event.preventDefault();
        handleSend();
    };

    const handleKeyDown = (event) => {
        if (event.key === "Enter" && !event.shiftKey) {
            event.preventDefault();
            handleSend();
        }
    };

    const isSendDisabled =
        disabled || loading || !question.trim();

    return (
        <form onSubmit={handleSubmit} className="w-full">
            <div
                className={`flex items-center gap-2 rounded-xl border bg-zinc-900/80 px-3 py-1.5 transition ${disabled
                        ? "border-zinc-800 opacity-70"
                        : "border-zinc-700 focus-within:border-indigo-500/70"
                    }`}
            >
                <textarea
                    value={question}
                    onChange={(event) =>
                        setQuestion(event.target.value)
                    }
                    onKeyDown={handleKeyDown}
                    disabled={disabled || loading}
                    placeholder={
                        disabled
                            ? "Process a video before asking questions..."
                            : "Ask anything about this video..."
                    }
                    rows={1}
                    aria-label="Ask a question about the video"
                    className="max-h-24 min-h-[36px] min-w-0 flex-1 resize-y bg-transparent px-2 py-2 text-sm leading-5 text-zinc-100 outline-none placeholder:text-zinc-600 disabled:cursor-not-allowed"
                />

                <button
                    type="submit"
                    disabled={isSendDisabled}
                    aria-label={
                        loading ? "Generating answer" : "Send message"
                    }
                    title="Send message"
                    className="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-indigo-600 text-white transition hover:bg-indigo-500 active:scale-95 disabled:cursor-not-allowed disabled:bg-zinc-700 disabled:text-zinc-500"
                >
                    {loading ? (
                        <LoaderCircle
                            className="animate-spin"
                            size={17}
                        />
                    ) : (
                        <ArrowUp size={19} />
                    )}
                </button>
            </div>
        </form>
    );
}
