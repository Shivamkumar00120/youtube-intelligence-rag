import { useState } from "react";
import YouTubePlayer from "../components/video/YouTubePlayer";
import VideoInput from "../components/video/VideoInput";
import ChatWindow from "../components/chat/ChatWindow";
import {
    ingestVideo,
    askQuestion,
} from "../services/api";
export default function Dashboard() {
    const [videoId, setVideoId] = useState(null);
    const [videoInfo, setVideoInfo] = useState(null);

    const [messages, setMessages] = useState([]);

    const [ingesting, setIngesting] = useState(false);
    const [chatLoading, setChatLoading] = useState(false);
    const [error, setError] = useState("");
    const handleIngest = async (videoUrl) => {
        setIngesting(true);
        setError("");
        try {
            const data = await ingestVideo(videoUrl);

            setVideoId(data.video_id);
            setVideoInfo(data);
            setMessages([]);
            console.log("Video ingestion successful:", data);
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
        const userMessage = {
            id: Date.now(),
            role: "user",
            content: question,
        };
        setMessages((previous) => [
            ...previous,
            userMessage,
        ]);
        setChatLoading(true);
        try {
            const data = await askQuestion(videoId, question);
            const assistantMessage = {
                id: Date.now() + 1,
                role: "assistant",
                content: data.answer,
                citations: data.citations || [],
                videoId: data.video_id,
            };
            setMessages((previous) => [
                ...previous,
                assistantMessage,
            ]);
        } catch (err) {
            setError(err.message || "Unable to generate answer.");
        } finally {
            setChatLoading(false);
        }
    };
    return (
        <main className="mx-auto max-w-6xl space-y-8 p-8 text-white">
            {/* Welcome section */}
            <section>
                <h2 className="text-3xl font-bold">
                    Understand videos with AI
                </h2>
                <p className="mt-2 text-zinc-400">
                    Upload a YouTube video and ask questions about its content.
                </p>
            </section>
            {/* Video processing */}
            <section className="rounded-2xl border border-zinc-800 bg-zinc-900/60 p-6">
                <h3 className="mb-5 text-lg font-semibold">
                    Video Processing
                </h3>
                <VideoInput
                    onIngest={handleIngest}
                    loading={ingesting}
                />
                {/* Ingestion status */}
                {ingesting && (
                    <p className="mt-4 text-sm text-indigo-400">
                        Processing transcript and creating FAISS index...
                    </p>
                )}
                {videoInfo && !ingesting && (
                    <div className="mt-5 rounded-xl border border-green-500/20 bg-green-500/5 p-4">
                        <p className="font-medium text-green-400">
                            Video processed successfully!
                        </p>
                        <div className="mt-3 grid grid-cols-1 gap-2 text-sm text-zinc-400 sm:grid-cols-3">
                            <p>
                                Video ID: {videoInfo.video_id}
                            </p>
                            <p>
                                Transcript segments: {videoInfo.total_segments}
                            </p>
                            <p>
                                FAISS chunks: {videoInfo.total_chunks}
                            </p>
                        </div>
                    </div>
                )}

                {videoId && (
                    <div className="mt-6">
                        <h3 className="mb-3 text-lg font-semibold">
                            Video Preview
                        </h3>
                        <YouTubePlayer videoId={videoId} />
                    </div>
                )}
            </section>
            {/* Error message */}
            {error && (
                <div className="rounded-xl border border-red-500/30 bg-red-500/10 p-4 text-sm text-red-400">
                    {error}
                </div>
            )}
            {/* AI chat */}
            <section className="rounded-2xl border border-zinc-800 bg-zinc-900/60 p-6">
                <h3 className="mb-5 text-lg font-semibold">
                    Ask Your Video
                </h3>
                <ChatWindow
                    messages={messages}
                    onSend={handleSendQuestion}
                    loading={chatLoading}
                    videoReady={Boolean(videoId)}
                />
            </section>
        </main>
    );
}
