
import { PlayCircle } from "lucide-react";

export default function YouTubePlayer({
    videoId,
    playbackRequest,
}) {
    if (!videoId) {
        return (
            <div className="flex aspect-video w-full flex-col items-center justify-center overflow-hidden rounded-2xl border border-zinc-800 bg-zinc-900/60 px-4 text-center">

                <div className="mb-4 flex h-16 w-16 items-center justify-center rounded-2xl border border-indigo-500/20 bg-indigo-500/10">
                    <PlayCircle size={32} className="text-indigo-400" />
                </div>

                <h3 className="text-base font-semibold text-zinc-200">
                    No video selected
                </h3>

                <p className="mt-2 max-w-sm text-sm leading-6 text-zinc-500">
                    Process a YouTube video to preview it here.
                </p>
            </div>
        );
    }

    const startSeconds = playbackRequest?.seconds;

    const playerUrl = playbackRequest
        ? `https://www.youtube.com/embed/${videoId}?start=${Math.floor(startSeconds)}&autoplay=1`
        : `https://www.youtube.com/embed/${videoId}`;

    return (
        <div className="w-full overflow-hidden rounded-2xl border border-zinc-800 bg-black shadow-xl">

            <div className="flex items-center justify-between border-b border-zinc-800 bg-zinc-900/80 px-4 py-3">

                <div className="flex items-center gap-2.5">
                    <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-indigo-500/10">
                        <PlayCircle size={18} className="text-indigo-400" />
                    </div>

                    <div>
                        <p className="text-sm font-medium text-zinc-200">
                            Video Preview
                        </p>
                        <p className="text-[11px] text-zinc-500">
                            YouTube Player
                        </p>
                    </div>
                </div>

                <span className="rounded-full border border-emerald-500/20 bg-emerald-500/10 px-2.5 py-1 text-[10px] font-medium text-emerald-400">
                    Ready
                </span>
            </div>

            <div className="aspect-video w-full bg-black">
                <iframe
                    key={playbackRequest?.id || videoId}
                    className="h-full w-full"
                    src={playerUrl}
                    title="YouTube video player"
                    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
                    referrerPolicy="strict-origin-when-cross-origin"
                    allowFullScreen
                />
            </div>
        </div>
    );
}
