
import { useEffect, useRef } from "react";
import { Bot, MessageSquare } from "lucide-react";
import ChatMessage from "./ChatMessage";
import ChatInput from "./ChatInput";

export default function ChatWindow({
    messages,
    onSend,
    loading,
    videoReady,
}) {
    const bottomRef = useRef(null);

    useEffect(() => {
        bottomRef.current?.scrollIntoView({ behavior: "smooth" });
    }, [messages, loading]);

    return (
        <section className="flex min-h-[500px] flex-1 flex-col overflow-hidden rounded-2xl border border-zinc-800 bg-zinc-950">
            <div className="flex items-center gap-3 border-b border-zinc-800 p-4">
                <div className="rounded-lg bg-indigo-500/15 p-2">
                    <Bot className="text-indigo-400" size={20} />
                </div>
                <div>
                    <h2 className="text-sm font-semibold">AI Video Assistant</h2>
                    <p className="text-xs text-zinc-500">
                        Answers grounded in your video transcript
                    </p>
                </div>
                <span className="ml-auto rounded-full bg-green-500/10 px-3 py-1 text-xs text-green-400">
                    {videoReady ? "Video ready" : "Waiting for video"}
                </span>
            </div>

            <div className="flex-1 space-y-5 overflow-y-auto p-4 md:p-6">
                {messages.length === 0 && (
                    <div className="flex h-full min-h-[300px] flex-col items-center justify-center text-center">
                        <MessageSquare size={35} className="mb-4 text-zinc-600" />
                        <h3 className="font-semibold">Start a conversation</h3>
                        <p className="mt-2 max-w-sm text-sm text-zinc-500">
                            Process a YouTube video, then ask questions about its content.
                            Your answers will include timestamp references.
                        </p>
                    </div>
                )}

                {messages.map((message, index) => (
                    <ChatMessage key={message.id || index} message={message} />
                ))}

                {loading && (
                    <div className="text-sm text-zinc-400">
                        AI is analyzing the transcript...
                    </div>
                )}

                <div ref={bottomRef} />
            </div>

            <div className="border-t border-zinc-800 p-4">
                <ChatInput
                    onSend={onSend}
                    loading={loading}
                    disabled={!videoReady}
                />
                <p className="mt-2 text-center text-xs text-zinc-600">
                    AI responses may contain mistakes. Verify important details using the sources.
                </p>
            </div>
        </section>
    );
}
