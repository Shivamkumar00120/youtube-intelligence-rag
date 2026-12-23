
import { useEffect, useState } from "react";
import { Plus, Database, RefreshCw } from "lucide-react";
import {
    createKnowledgeBase,
    getKnowledgeBases,
} from "../services/api";

export default function KnowledgeBases() {
    const [knowledgeBases, setKnowledgeBases] = useState([]);
    const [name, setName] = useState("");
    const [description, setDescription] = useState("");
    const [loading, setLoading] = useState(true);
    const [creating, setCreating] = useState(false);
    const [error, setError] = useState("");

    const loadKnowledgeBases = async () => {
        setLoading(true);
        setError("");

        try {
            const data = await getKnowledgeBases();
            setKnowledgeBases(data);
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        loadKnowledgeBases();
    }, []);

    const handleCreate = async (event) => {
        event.preventDefault();

        if (!name.trim() || creating) return;

        setCreating(true);
        setError("");

        try {
            await createKnowledgeBase(
                name.trim(),
                description.trim()
            );

            setName("");
            setDescription("");

            await loadKnowledgeBases();
        } catch (err) {
            setError(err.message);
        } finally {
            setCreating(false);
        }
    };

    return (
        <div className="h-full overflow-y-auto p-5 text-white">
            <div className="mx-auto max-w-5xl space-y-6">

                <div className="flex items-center justify-between">
                    <div>
                        <h1 className="text-2xl font-bold">
                            Knowledge Bases
                        </h1>
                        <p className="mt-1 text-sm text-zinc-500">
                            Organize and search multiple YouTube videos.
                        </p>
                    </div>

                    <button
                        onClick={loadKnowledgeBases}
                        disabled={loading}
                        className="rounded-lg border border-zinc-700 p-2 text-zinc-400 hover:bg-zinc-800"
                        title="Refresh"
                    >
                        <RefreshCw size={18} />
                    </button>
                </div>

                {error && (
                    <div className="rounded-lg border border-red-500/30 bg-red-500/10 p-3 text-sm text-red-400">
                        {error}
                    </div>
                )}

                <form
                    onSubmit={handleCreate}
                    className="space-y-3 rounded-2xl border border-zinc-800 bg-[#111114] p-5"
                >
                    <h2 className="font-semibold">
                        Create Knowledge Base
                    </h2>

                    <input
                        value={name}
                        onChange={(event) => setName(event.target.value)}
                        placeholder="Knowledge base name"
                        maxLength={100}
                        required
                        className="w-full rounded-lg border border-zinc-700 bg-zinc-900 px-3 py-3 text-sm outline-none focus:border-indigo-500"
                    />

                    <textarea
                        value={description}
                        onChange={(event) => setDescription(event.target.value)}
                        placeholder="Description (optional)"
                        rows={2}
                        maxLength={500}
                        className="w-full resize-none rounded-lg border border-zinc-700 bg-zinc-900 px-3 py-3 text-sm outline-none focus:border-indigo-500"
                    />

                    <button
                        type="submit"
                        disabled={creating || !name.trim()}
                        className="flex items-center gap-2 rounded-lg bg-indigo-600 px-4 py-2.5 text-sm font-semibold hover:bg-indigo-500 disabled:opacity-50"
                    >
                        <Plus size={17} />
                        {creating ? "Creating..." : "Create Knowledge Base"}
                    </button>
                </form>

                <section>
                    <h2 className="mb-4 text-lg font-semibold">
                        Your Collections
                    </h2>

                    {loading ? (
                        <p className="text-sm text-zinc-500">
                            Loading knowledge bases...
                        </p>
                    ) : knowledgeBases.length === 0 ? (
                        <p className="rounded-xl border border-zinc-800 p-6 text-center text-sm text-zinc-500">
                            No knowledge bases found. Create your first one above.
                        </p>
                    ) : (
                        <div className="grid gap-4 sm:grid-cols-2">
                            {knowledgeBases.map((kb) => (
                                <div
                                    key={kb.knowledge_base_id}
                                    className="rounded-xl border border-zinc-800 bg-[#111114] p-4 transition hover:border-indigo-500/50"
                                >
                                    <div className="flex items-start gap-3">
                                        <div className="rounded-lg bg-indigo-500/10 p-2 text-indigo-400">
                                            <Database size={21} />
                                        </div>

                                        <div className="min-w-0 flex-1">
                                            <h3 className="truncate font-semibold">
                                                {kb.name}
                                            </h3>

                                            <p className="mt-1 text-xs text-zinc-500">
                                                {kb.description || "No description"}
                                            </p>
                                        </div>
                                    </div>

                                    <div className="mt-5 flex items-center justify-between border-t border-zinc-800 pt-3">
                                        <span className="text-xs text-zinc-400">
                                            {kb.total_videos} videos
                                        </span>

                                        <span className="text-xs text-zinc-600">
                                            {kb.status}
                                        </span>
                                    </div>
                                </div>
                            ))}
                        </div>
                    )}
                </section>
            </div>
        </div>
    );
}
