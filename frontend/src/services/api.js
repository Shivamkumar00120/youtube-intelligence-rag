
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

// Process a single YouTube video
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

// Ask a question about a single ingested video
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

// Create a knowledge base
export const createKnowledgeBase = async (name, description = "") => {
    try {
        const response = await api.post(
            "/api/v1/knowledge-bases",
            {
                name,
                description,
            }
        );

        return response.data;
    } catch (error) {
        throw new Error(
            error.response?.data?.detail ||
            error.message ||
            "Knowledge base creation failed."
        );
    }
};
// Get all knowledge bases
export const getKnowledgeBases = async () => {
    try {
        const response = await api.get(
            "/api/v1/knowledge-bases"
        );

        return response.data;
    } catch (error) {
        throw new Error(
            error.response?.data?.detail ||
            error.message ||
            "Unable to fetch knowledge bases."
        );
    }
};

// Add a YouTube video to a knowledge base
export const addVideoToKnowledgeBase = async (
    knowledgeBaseId,
    videoUrl
) => {
    try {
        const response = await api.post(
            `/api/v1/knowledge-bases/${knowledgeBaseId}/videos`,
            {
                video_url: videoUrl,
            }
        );

        return response.data;
    } catch (error) {
        throw new Error(
            error.response?.data?.detail ||
            error.message ||
            "Unable to add video to knowledge base."
        );
    }
};

// Get videos belonging to a knowledge base
export const getKnowledgeBaseVideos = async (knowledgeBaseId) => {
    try {
        const response = await api.get(
            `/api/v1/knowledge-bases/${knowledgeBaseId}/videos`
        );

        return response.data;
    } catch (error) {
        throw new Error(
            error.response?.data?.detail ||
            error.message ||
            "Unable to fetch knowledge-base videos."
        );
    }
};

// Delete a video from a knowledge base
export const deleteVideoFromKnowledgeBase = async (
    knowledgeBaseId,
    videoId
) => {
    try {
        const response = await api.delete(
            `/api/v1/knowledge-bases/${knowledgeBaseId}/videos/${videoId}`
        );

        return response.data;
    } catch (error) {
        throw new Error(
            error.response?.data?.detail ||
            error.message ||
            "Unable to delete video."
        );
    }
};

// Ask a question across all videos in a knowledge base
export const askKnowledgeBaseQuestion = async (
    knowledgeBaseId,
    question
) => {
    try {
        const response = await api.post(
            `/api/v1/knowledge-bases/${knowledgeBaseId}/chat`,
            {
                question,
            }
        );

        return response.data;
    } catch (error) {
        throw new Error(
            error.response?.data?.detail ||
            error.message ||
            "Unable to generate a knowledge-base answer."
        );
    }
};

export default api;
