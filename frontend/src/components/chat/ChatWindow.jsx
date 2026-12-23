
import { useEffect, useRef } from "react";
import { Bot, MessageSquare } from "lucide-react";
import ChatMessage from "./ChatMessage";
import ChatInput from "./ChatInput";

export default function ChatWindow({
    messages = [],
    onSend,
    loading = false,
    videoReady = false,
    onTimestampClick,
}) {
    const bottomRef = useRef(null);
    const messagesRef = useRef(null);

    useEffect(() => {
        const container = messagesRef.current;

        if (container) {
            container.scrollTo({
                top: container.scrollHeight,
                behavior: "smooth",
            });
        }
    }, [messages, loading]);

    return (
        <section className="flex h-full min-h-0 flex-col overflow-hidden rounded-2xl border border-zinc-800 bg-[#111114] shadow-xl">

            {/* Chat Header - Fixed */}
            <div className="flex shrink-0 items-center justify-between gap-3 border-b border-zinc-800 px-4 py-3 sm:px-5">
                <div className="flex min-w-0 items-center gap-3">
                    <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl border border-indigo-500/20 bg-indigo-500/10">
                        <Bot size={20} className="text-indigo-400" />
                    </div>

                    <div className="min-w-0">
                        <h2 className="text-sm font-semibold text-zinc-100">
                            AI Video Assistant
                        </h2>
                        <p className="text-[11px] text-zinc-500">
                            Ask anything about your video
                        </p>
                    </div>
                </div>

                <div
                    className={`flex shrink-0 items-center gap-2 rounded-full border px-2.5 py-1.5 text-[10px] font-medium ${videoReady
                            ? "border-emerald-500/20 bg-emerald-500/10 text-emerald-400"
                            : "border-zinc-700 bg-zinc-800/60 text-zinc-400"
                        }`}
                >
                    <span
                        className={`h-1.5 w-1.5 rounded-full ${videoReady
                                ? "bg-emerald-400"
                                : "bg-zinc-500"
                            }`}
                    />
                    {videoReady ? "Video ready" : "No video"}
                </div>
            </div>

            {/* Messages - Only Scrollable Area */}
            <div
                ref={messagesRef}
                className="min-h-0 flex-1 overflow-y-auto overscroll-contain px-4 py-5 sm:px-5"
            >
                {messages.length === 0 ? (
                    <div className="flex min-h-full flex-col items-center justify-center px-3 text-center">
                        <div className="mb-4 flex h-14 w-14 items-center justify-center rounded-2xl border border-indigo-500/20 bg-indigo-500/10">
                            <MessageSquare
                                size={26}
                                className="text-indigo-400"
                            />
                        </div>

                        <h3 className="text-lg font-semibold text-zinc-100">
                            {videoReady
                                ? "Your video is ready"
                                : "Start a conversation"}
                        </h3>

                        <p className="mt-2 max-w-sm text-xs leading-6 text-zinc-500">
                            {videoReady
                                ? "Ask questions about your video. I'll retrieve relevant transcript sections and provide answers with timestamps."
                                : "Process a YouTube video first. Then you can ask questions about its content."}
                        </p>

                        {videoReady && (
                            <div className="mt-5 max-w-sm rounded-xl border border-zinc-800 bg-zinc-900/70 p-3 text-left">
                                <p className="text-[10px] font-semibold tracking-wider text-indigo-400">
                                    TRY ASKING
                                </p>
                                <p className="mt-1 text-xs text-zinc-400">
                                    What are the main topics covered in this video?
                                </p>
                            </div>
                        )}
                    </div>
                ) : (
                    <div className="mx-auto flex w-full max-w-4xl flex-col gap-5">
                        {messages.map((message, index) => (
                            <ChatMessage
                                key={message.id || index}
                                message={message}
                                onTimestampClick={onTimestampClick}
                            />
                        ))}

                        {loading && (
                            <div className="flex items-start gap-3">
                                <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl border border-indigo-500/20 bg-indigo-500/10">
                                    <Bot
                                        size={19}
                                        className="text-indigo-400"
                                    />
                                </div>

                                <div className="rounded-2xl border border-zinc-800 bg-zinc-900/70 px-4 py-3">
                                    <p className="text-sm font-medium text-zinc-200">
                                        Analyzing your video...
                                    </p>
                                    <p className="mt-1 text-xs text-zinc-500">
                                        Retrieving relevant context and generating an answer.
                                    </p>

                                    <div className="mt-3 flex gap-1.5">
                                        <span className="h-1.5 w-1.5 animate-pulse rounded-full bg-indigo-400" />
                                        <span className="h-1.5 w-1.5 animate-pulse rounded-full bg-indigo-400 [animation-delay:150ms]" />
                                        <span className="h-1.5 w-1.5 animate-pulse rounded-full bg-indigo-400 [animation-delay:300ms]" />
                                    </div>
                                </div>
                            </div>
                        )}
                    </div>
                )}

                <div ref={bottomRef} />
            </div>

            {/* Chat Input - Fixed at Bottom */}
            <div className="shrink-0 border-t border-zinc-800 bg-[#111114] px-3 py-3 sm:px-4">
                <ChatInput
                    onSend={onSend}
                    loading={loading}
                    disabled={!videoReady}
                />
            </div>
        </section>
    );
}
