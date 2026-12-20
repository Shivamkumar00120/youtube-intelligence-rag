
import { Bot, User, ExternalLink } from "lucide-react";
import { formatTimestamp } from "../../utils/youtube";

export default function ChatMessage({ message }) {
    const isUser = message.role === "user";

    return (
        <div className={`flex gap-3 ${isUser ? "flex-row-reverse" : ""}`}>
            <div
                className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-full ${isUser ? "bg-indigo-500/20 text-indigo-300" : "bg-zinc-800 text-zinc-300"
                    }`}
            >
                {isUser ? <User size={18} /> : <Bot size={18} />}
            </div>

            <div
                className={`max-w-[85%] rounded-2xl p-4 ${isUser
                        ? "bg-indigo-500 text-white"
                        : "border border-zinc-800 bg-zinc-900 text-zinc-200"
                    }`}
            >
                <p className="whitespace-pre-wrap text-sm leading-7">
                    {message.content}
                </p>

                {!isUser && message.citations?.length > 0 && (
                    <div className="mt-4 border-t border-zinc-700 pt-3">
                        <p className="mb-2 text-xs font-semibold uppercase tracking-wide text-zinc-400">
                            Sources
                        </p>

                        <div className="flex flex-wrap gap-2">
                            {message.citations.map((citation, index) => {
                                const seconds = Number(
                                    citation.timestamp_seconds ?? citation.start ?? 0
                                );
                                const videoUrl =
                                    citation.url ||
                                    (message.videoId
                                        ? `https://www.youtube.com/watch?v=${message.videoId}&t=${Math.floor(seconds)}s`
                                        : null);

                                return (
                                    <a
                                        key={citation.source_id || index}
                                        href={videoUrl || undefined}
                                        target="_blank"
                                        rel="noreferrer"
                                        className="inline-flex items-center gap-2 rounded-lg border border-zinc-700 px-3 py-2 text-xs text-indigo-300 hover:bg-zinc-800"
                                    >
                                        {formatTimestamp(seconds)}
                                        <ExternalLink size={12} />
                                    </a>
                                );
                            })}
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
}
