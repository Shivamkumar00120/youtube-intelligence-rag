
export function extractYouTubeVideoId(url) {
    try {
        const parsedUrl = new URL(url.trim());

        let videoId = null;

        if (parsedUrl.hostname === "youtu.be") {
            videoId = parsedUrl.pathname.split("/")[1];
        } else if (
            ["youtube.com", "www.youtube.com", "m.youtube.com"].includes(
                parsedUrl.hostname
            )
        ) {
            if (parsedUrl.pathname === "/watch") {
                videoId = parsedUrl.searchParams.get("v");
            } else {
                const match = parsedUrl.pathname.match(
                    /^\/(shorts|embed|live)\/([^/?]+)/
                );
                videoId = match?.[2] || null;
            }
        }

        return videoId && /^[a-zA-Z0-9_-]{11}$/.test(videoId)
            ? videoId
            : null;
    } catch {
        return null;
    }
}

export function formatTimestamp(seconds = 0) {
    const total = Math.max(0, Math.floor(Number(seconds) || 0));
    const minutes = Math.floor(total / 60);
    const remainingSeconds = total % 60;

    return `${minutes}:${String(remainingSeconds).padStart(2, "0")}`;
}
