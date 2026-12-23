
// // // import { useState } from "react";
// // // import { Link2, LoaderCircle, Youtube } from "lucide-react";
// // // import { extractYouTubeVideoId } from "../../utils/youtube";

// // // export default function VideoInput({ onIngest, loading }) {
// // //     const [url, setUrl] = useState("");
// // //     const [error, setError] = useState("");

// // //     const handleSubmit = async (event) => {
// // //         event.preventDefault();

// // //         const videoId = extractYouTubeVideoId(url);

// // //         if (!videoId) {
// // //             setError("Please enter a valid YouTube video URL.");
// // //             return;
// // //         }

// // //         setError("");
// // //         await onIngest(url.trim(), videoId);
// // //     };

// // //     return (
// // //         <form onSubmit={handleSubmit} className="w-full">
// // //             <div className="mb-3 flex items-center gap-2 text-sm text-zinc-300">
// // //                 <Youtube size={19} className="text-red-400" />
// // //                 Add a YouTube video
// // //             </div>

// // //             <div className="flex flex-col gap-3 sm:flex-row">
// // //                 <div className="flex flex-1 items-center gap-3 rounded-xl border border-zinc-700 bg-zinc-900 px-4 focus-within:border-indigo-500">
// // //                     <Link2 size={18} className="shrink-0 text-zinc-500" />
// // //                     <input
// // //                         value={url}
// // //                         onChange={(event) => setUrl(event.target.value)}
// // //                         placeholder="Paste YouTube video URL here..."
// // //                         className="w-full bg-transparent py-4 text-sm text-white outline-none placeholder:text-zinc-600"
// // //                     />
// // //                 </div>

// // //                 <button
// // //                     type="submit"
// // //                     disabled={loading}
// // //                     className="flex items-center justify-center gap-2 rounded-xl bg-indigo-500 px-6 py-3 font-medium text-white transition hover:bg-indigo-400 disabled:cursor-not-allowed disabled:opacity-60"
// // //                 >
// // //                     {loading ? (
// // //                         <>
// // //                             <LoaderCircle size={18} className="animate-spin" />
// // //                             Processing
// // //                         </>
// // //                     ) : (
// // //                         "Process Video"
// // //                     )}
// // //                 </button>
// // //             </div>

// // //             {error && <p className="mt-2 text-sm text-red-400">{error}</p>}
// // //         </form>
// // //     );
// // // }
// // // export default function VideoInput() {
// // //     return (
// // //         <div
// // //             style={{
// // //                 background: "#18181b",
// // //                 padding: "25px",
// // //                 borderRadius: "12px",
// // //                 color: "white",
// // //             }}
// // //         >
// // //             <h2>Add a YouTube Video</h2>

// // //             <input
// // //                 type="text"
// // //                 placeholder="Paste YouTube URL"
// // //                 style={{
// // //                     padding: "12px",
// // //                     marginTop: "15px",
// // //                     width: "100%",
// // //                     color: "black",
// // //                 }}
// // //             />

// // //             <button
// // //                 style={{
// // //                     background: "#6366f1",
// // //                     padding: "12px",
// // //                     marginTop: "15px",
// // //                 }}
// // //             >
// // //                 Process Video
// // //             </button>
// // //         </div>
// // //     );
// // // }

// // import { useState } from "react";
// // import { Link2, LoaderCircle, Youtube } from "lucide-react";

// // export default function VideoInput({ onIngest, loading = false }) {
// //     const [url, setUrl] = useState("");

// //     return (
// //         <div style={{ color: "white", padding: "20px" }}>
// //             <h2>Add a YouTube video</h2>

// //             <div style={{ display: "flex", gap: "10px", marginTop: "15px" }}>
// //                 <Youtube size={24} />
// //                 <Link2 size={24} />

// //                 <input
// //                     value={url}
// //                     onChange={(e) => setUrl(e.target.value)}
// //                     placeholder="Paste YouTube URL"
// //                     style={{ padding: "10px", flex: 1 }}
// //                 />

// //                 <button
// //                     onClick={() => onIngest?.(url, "test1234567")}
// //                     disabled={loading}
// //                 >
// //                     <LoaderCircle size={18} />
// //                     Process Video
// //                 </button>
// //             </div>
// //         </div>
// //     );
// // }


// // import { useState } from "react";

// // export default function VideoInput({ onIngest, loading = false }) {
// //     const [url, setUrl] = useState("");

// //     return (
// //         <div style={{ color: "white", padding: "20px" }}>
// //             <h2>Add a YouTube Video</h2>

// //             <input
// //                 value={url}
// //                 onChange={(e) => setUrl(e.target.value)}
// //                 placeholder="Paste YouTube URL"
// //                 style={{ padding: "12px", marginTop: "15px" }}
// //             />

// //             <button
// //                 disabled={loading}
// //                 onClick={() => onIngest?.(url, "test1234567")}
// //                 style={{
// //                     padding: "12px",
// //                     marginLeft: "10px",
// //                     background: "#6366f1",
// //                     color: "white",
// //                 }}
// //             >
// //                 Process Video
// //             </button>
// //         </div>
// //     );
// // }
// import { useState } from "react";
// import { Link2, LoaderCircle, Video } from "lucide-react";
// import { extractYouTubeVideoId } from "../../utils/youtube";

// export default function VideoInput({ onIngest, loading = false }) {
//     const [url, setUrl] = useState("");
//     const [error, setError] = useState("");

//     const handleSubmit = async (event) => {
//         event.preventDefault();

//         const videoId = extractYouTubeVideoId(url);

//         if (!videoId) {
//             setError("Please enter a valid YouTube video URL.");
//             return;
//         }

//         setError("");

//         try {
//             await onIngest(url.trim(), videoId);
//         } catch (err) {
//             setError(err.message || "Unable to process video.");
//         }
//     };

//     return (
//         <form onSubmit={handleSubmit} className="w-full">
//             <div className="mb-3 flex items-center gap-2 text-sm text-zinc-300">
//                 <Video size={19} className="text-red-400" />
//                 Add a YouTube video
//             </div>

//             <div className="flex flex-col gap-3 sm:flex-row">
//                 <div className="flex flex-1 items-center gap-3 rounded-xl border border-zinc-700 bg-zinc-900 px-4">
//                     <Link2 size={18} className="shrink-0 text-zinc-500" />

//                     <input
//                         value={url}
//                         onChange={(event) => setUrl(event.target.value)}
//                         placeholder="Paste YouTube video URL here..."
//                         className="w-full bg-transparent py-4 text-sm text-white outline-none placeholder:text-zinc-600"
//                     />
//                 </div>

//                 <button
//                     type="submit"
//                     disabled={loading}
//                     className="flex items-center justify-center gap-2 rounded-xl bg-indigo-500 px-6 py-3 font-medium text-white hover:bg-indigo-400 disabled:opacity-60"
//                 >
//                     {loading ? (
//                         <>
//                             <LoaderCircle size={18} className="animate-spin" />
//                             Processing
//                         </>
//                     ) : (
//                         "Process Video"
//                     )}
//                 </button>
//             </div>

//             {error && (
//                 <p className="mt-2 text-sm text-red-400">{error}</p>
//             )}
//         </form>
//     );
// }

import { useState } from "react";
import { Link2, LoaderCircle } from "lucide-react";
import { extractYouTubeVideoId } from "../../utils/youtube";

export default function VideoInput({ onIngest, loading = false }) {
    const [url, setUrl] = useState("");
    const [error, setError] = useState("");

    const handleSubmit = async (event) => {
        event.preventDefault();

        const videoId = extractYouTubeVideoId(url);

        if (!videoId) {
            setError("Please enter a valid YouTube video URL.");
            return;
        }

        setError("");

        try {
            await onIngest(url.trim(), videoId);
        } catch (err) {
            setError(err.message || "Unable to process video.");
        }
    };

    return (
        <form onSubmit={handleSubmit} className="w-full">
            <div className="flex w-full flex-col gap-2 sm:flex-row">

                {/* URL Input */}
                <div className="flex min-w-0 flex-1 items-center gap-2 rounded-xl border border-zinc-700 bg-zinc-900 px-3 transition focus-within:border-indigo-500">
                    <Link2
                        size={17}
                        className="shrink-0 text-zinc-500"
                    />

                    <input
                        type="text"
                        value={url}
                        onChange={(event) => {
                            setUrl(event.target.value);
                            setError("");
                        }}
                        placeholder="Paste YouTube video URL..."
                        disabled={loading}
                        aria-label="YouTube video URL"
                        className="w-full min-w-0 bg-transparent py-2.5 text-sm text-white outline-none placeholder:text-zinc-600 disabled:opacity-60"
                    />
                </div>

                {/* Process Button */}
                <button
                    type="submit"
                    disabled={loading || !url.trim()}
                    className="flex shrink-0 items-center justify-center gap-2 rounded-xl bg-indigo-600 px-5 py-2.5 text-sm font-medium text-white transition hover:bg-indigo-500 active:scale-[0.98] disabled:cursor-not-allowed disabled:opacity-50"
                >
                    {loading ? (
                        <>
                            <LoaderCircle
                                size={16}
                                className="animate-spin"
                            />
                            Processing
                        </>
                    ) : (
                        "Process Video"
                    )}
                </button>
            </div>

            {error && (
                <p className="mt-2 text-xs text-red-400">
                    {error}
                </p>
            )}
        </form>
    );
}
