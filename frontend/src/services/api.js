
import axios from "axios";

const api = axios.create({
    baseURL:
        import.meta.env.VITE_API_BASE_URL ||
        "http://127.0.0.1:8000",
    timeout: 180000,
    headers: {
        "Content-Type": "application/json",
    },
});

// Process YouTube video
export const ingestVideo = async (videoUrl) => {
    try {
        const response = await api.post("/api/v1/ingest", {
            video_url: videoUrl,
        });

        return response.data;
    } catch (error) {
        throw new Error(
            error.response?.data?.detail ||
            error.message ||
            "Video ingestion failed."
        );
    }
};

// Ask a question about an ingested video
export const askQuestion = async (videoId, question) => {
    try {
        const response = await api.post("/api/v1/chat", {
            video_id: videoId,
            question: question,
        });

        return response.data;
    } catch (error) {
        throw new Error(
            error.response?.data?.detail ||
            error.message ||
            "Unable to generate an answer."
        );
    }
};

export default api;
