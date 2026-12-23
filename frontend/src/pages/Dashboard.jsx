
import { useState } from "react";
import YouTubePlayer from "../components/video/YouTubePlayer";
import VideoInput from "../components/video/VideoInput";
import ChatWindow from "../components/chat/ChatWindow";
import { ingestVideo, askQuestion } from "../services/api";

export default function Dashboard({
    conversation,
    onUpdateConversation,
}) {
    const videoId = conversation?.videoId || null;
    const videoInfo = conversation?.videoInfo || null;
    const messages = conversation?.messages || [];

    const [ingesting, setIngesting] = useState(false);
    const [chatLoading, setChatLoading] = useState(false);
    const [error, setError] = useState("");
    const [playbackRequest, setPlaybackRequest] = useState(null);

    const handleIngest = async (videoUrl) => {
        setIngesting(true);
        setError("");

        try {
            const data = await ingestVideo(videoUrl);

            onUpdateConversation({
                videoId: data.video_id,
                videoInfo: data,
                messages: [],
            });

            setPlaybackRequest(null);
        } catch (err) {
            setError(err.message || "Video ingestion failed.");
            throw err;
        } finally {
            setIngesting(false);
        }
    };

    const handleSendQuestion = async (question) => {
        if (!videoId || chatLoading) return;

        setError("");
        setChatLoading(true);

        const userMessage = {
            id: Date.now(),
            role: "user",
            content: question,
        };

        const updatedMessages = [
            ...messages,
            userMessage,
        ];

        onUpdateConversation({
            messages: updatedMessages,
            title:
                conversation.title === "New Chat"
                    ? question.slice(0, 45)
                    : conversation.title,
        });

        try {
            const data = await askQuestion(videoId, question);

            const assistantMessage = {
                id: Date.now() + 1,
                role: "assistant",
                content: data.answer,
                citations: data.citations || [],
                videoId: data.video_id,
            };

            onUpdateConversation({
                messages: [
                    ...updatedMessages,
                    assistantMessage,
                ],
            });
        } catch (err) {
            setError(
                err.message || "Unable to generate answer."
            );
        } finally {
            setChatLoading(false);
        }
    };

    const handleTimestampClick = (seconds) => {
        setPlaybackRequest({
            seconds,
            id: Date.now(),
        });
    };

    return (
        <main className="flex h-full min-h-0 flex-col gap-2 overflow-hidden p-3 text-white">

            {/* Compact video URL section */}
            <section className="shrink-0 space-y-2">

                <div className="flex flex-col gap-2 sm:flex-row sm:items-center">
                    <div className="min-w-0 flex-1">
                        <VideoInput
                            onIngest={handleIngest}
                            loading={ingesting}
                        />
                    </div>

                    <div className="flex shrink-0 items-center gap-3 text-xs text-zinc-500">
                        <span>
                            {ingesting
                                ? "Processing..."
                                : videoId
                                    ? "Video ready"
                                    : "No video"}
                        </span>

                        {videoInfo && !ingesting && (
                            <>
                                <span>
                                    Segments:{" "}
                                    <strong className="text-zinc-300">
                                        {videoInfo.total_segments ?? "—"}
                                    </strong>
                                </span>

                                <span>
                                    Chunks:{" "}
                                    <strong className="text-zinc-300">
                                        {videoInfo.total_chunks ?? "—"}
                                    </strong>
                                </span>
                            </>
                        )}
                    </div>
                </div>

                {ingesting && (
                    <div className="rounded-lg border border-indigo-500/20 bg-indigo-500/5 px-3 py-2">
                        <p className="text-xs text-indigo-300">
                            Processing video: extracting transcript and preparing the FAISS index...
                        </p>
                    </div>
                )}

                {error && (
                    <div
                        role="alert"
                        className="rounded-lg border border-red-500/30 bg-red-500/10 px-3 py-2"
                    >
                        <p className="text-xs font-medium text-red-400">
                            {error}
                        </p>
                    </div>
                )}
            </section>

            {/* Main video and chat workspace */}
            <section className="grid min-h-0 flex-1 grid-cols-1 grid-rows-[minmax(150px,0.7fr)_minmax(280px,1.3fr)] gap-3 overflow-hidden lg:grid-cols-[minmax(0,0.7fr)_minmax(0,1.3fr)] lg:grid-rows-1">

                {/* Video panel */}
                <div className="flex min-h-0 flex-col overflow-hidden rounded-2xl border border-zinc-800 bg-[#111114]">

                    <div className="flex min-h-0 flex-1 items-center justify-center overflow-hidden p-2">
                        {videoId ? (
                            <div className="w-full min-w-0">
                                <YouTubePlayer
                                    videoId={videoId}
                                    playbackRequest={playbackRequest}
                                />
                            </div>
                        ) : (
                            <div className="flex h-full flex-col items-center justify-center px-4 text-center">
                                <p className="text-sm font-medium text-zinc-300">
                                    No video selected
                                </p>
                                <p className="mt-2 max-w-xs text-xs leading-5 text-zinc-500">
                                    Paste a YouTube URL above and process it to see your video here.
                                </p>
                            </div>
                        )}
                    </div>
                </div>

                {/* Chat panel */}
                <div className="flex min-h-0 min-w-0 flex-col overflow-hidden">
                    <ChatWindow
                        messages={messages}
                        onSend={handleSendQuestion}
                        loading={chatLoading}
                        videoReady={Boolean(videoId)}
                        onTimestampClick={handleTimestampClick}
                    />
                </div>

            </section>
        </main>
    );
}
