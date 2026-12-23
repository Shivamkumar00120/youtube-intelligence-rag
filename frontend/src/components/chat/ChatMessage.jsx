
import { Bot, User, PlayCircle } from "lucide-react";
import { formatTimestamp } from "../../utils/youtube";

export default function ChatMessage({
    message,
    onTimestampClick,
}) {
    const isUser = message.role === "user";

    const citations = Array.isArray(message.citations)
        ? message.citations
        : [];

    return (
        <div
            className={`flex w-full items-start gap-3 ${isUser ? "flex-row-reverse" : "flex-row"
                }`}
        >
            {/* Avatar */}
            <div
                className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-xl border ${isUser
                        ? "border-indigo-400/20 bg-indigo-500/15 text-indigo-300"
                        : "border-zinc-700 bg-zinc-800 text-zinc-300"
                    }`}
            >
                {isUser ? (
                    <User size={18} />
                ) : (
                    <Bot size={18} />
                )}
            </div>

            {/* Message Content */}
            <div
                className={`flex min-w-0 max-w-[85%] flex-col ${isUser ? "items-end" : "items-start"
                    }`}
            >
                {/* Role Label */}
                <span className="mb-1.5 px-1 text-[11px] font-medium text-zinc-500">
                    {isUser ? "You" : "AI Assistant"}
                </span>

                {/* Message Bubble */}
                <div
                    className={`min-w-0 rounded-2xl px-4 py-3.5 ${isUser
                            ? "rounded-tr-md bg-indigo-600 text-white shadow-lg shadow-indigo-950/20"
                            : "rounded-tl-md border border-zinc-800 bg-zinc-900/80 text-zinc-200"
                        }`}
                >
                    <p className="whitespace-pre-wrap break-words text-sm leading-7">
                        {message.content}
                    </p>

                    {/* Source Citations */}
                    {!isUser && citations.length > 0 && (
                        <div className="mt-4 border-t border-zinc-700/70 pt-3">

                            <div className="mb-3 flex items-center gap-2">
                                <span className="text-xs font-semibold uppercase tracking-wider text-zinc-400">
                                    Video Sources
                                </span>

                                <span className="rounded-full bg-indigo-500/10 px-2 py-0.5 text-[10px] font-medium text-indigo-300">
                                    {citations.length}
                                </span>
                            </div>

                            <div className="flex flex-wrap gap-2">
                                {citations.map((citation, index) => {
                                    const seconds = Number(
                                        citation.timestamp_seconds ??
                                        citation.start ??
                                        0
                                    );

                                    if (
                                        !Number.isFinite(seconds) ||
                                        seconds < 0
                                    ) {
                                        return null;
                                    }

                                    return (
                                        <button
                                            key={`${citation.source_id || "source"}-${index}`}
                                            type="button"
                                            onClick={() =>
                                                onTimestampClick?.(seconds)
                                            }
                                            className="inline-flex items-center gap-2 rounded-lg border border-zinc-700 bg-zinc-800/60 px-3 py-2 text-xs font-medium text-indigo-300 transition-colors duration-200 hover:border-indigo-500/50 hover:bg-indigo-500/10 hover:text-indigo-200 focus:outline-none focus:ring-2 focus:ring-indigo-500/50"
                                            title="Jump to this moment in the video"
                                        >
                                            <PlayCircle size={14} />

                                            {formatTimestamp(seconds)}
                                        </button>
                                    );
                                })}
                            </div>

                            <p className="mt-2 text-[10px] text-zinc-500">
                                Click a timestamp to jump to that moment in the video.
                            </p>
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
}
