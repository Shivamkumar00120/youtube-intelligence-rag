
import {
    BrainCircuit,
    LayoutDashboard,
    MessageSquare,
    Plus,
    Clock3,
    Trash2,
    Database,
} from "lucide-react";

export default function Sidebar({
    activeTab,
    setActiveTab,
    onNewChat,
    conversations = [],
    activeConversationId,
    onSelectConversation,
    onDeleteConversation,
}) {
    return (
        <aside className="flex h-full w-56 shrink-0 flex-col overflow-hidden border-r border-zinc-800 bg-[#111114] p-3 text-white">

            <div className="mb-6 flex items-center gap-2.5 px-2 py-1">
                <div className="shrink-0 rounded-xl bg-gradient-to-br from-indigo-500 to-purple-600 p-2">
                    <BrainCircuit size={22} />
                </div>
                <div className="min-w-0">
                    <h2 className="truncate text-sm font-bold">YouTube AI</h2>
                    <p className="text-[11px] text-zinc-500">Intelligence RAG</p>
                </div>
            </div>

            <button
                type="button"
                onClick={onNewChat}
                className="mb-5 flex w-full shrink-0 items-center gap-2.5 rounded-xl bg-indigo-600 px-3 py-3 text-sm font-semibold transition hover:bg-indigo-500"
            >
                <Plus size={19} />
                New Chat
            </button>

            <p className="mb-2 px-3 text-[10px] font-semibold uppercase tracking-wider text-zinc-500">
                Workspace
            </p>

            <nav className="shrink-0 space-y-1">
                <button
                    type="button"
                    onClick={() => setActiveTab("dashboard")}
                    className={`flex w-full items-center gap-3 rounded-lg px-3 py-2.5 text-sm transition ${activeTab === "dashboard"
                            ? "bg-zinc-800 text-white"
                            : "text-zinc-400 hover:bg-zinc-900 hover:text-white"
                        }`}
                >
                    <LayoutDashboard size={18} />
                    Dashboard
                </button>

                <button
                    type="button"
                    onClick={() => setActiveTab("chat")}
                    className={`flex w-full items-center gap-3 rounded-lg px-3 py-2.5 text-sm transition ${activeTab === "chat"
                            ? "bg-zinc-800 text-white"
                            : "text-zinc-400 hover:bg-zinc-900 hover:text-white"
                        }`}
                >
                    <MessageSquare size={18} />
                    AI Assistant
                </button>
                <button
                    type="button"
                    onClick={() => setActiveTab("knowledge-bases")}
                    className={`flex w-full items-center gap-3 rounded-lg px-3 py-2.5 text-sm transition ${activeTab === "knowledge-bases"
                            ? "bg-zinc-800 text-white"
                            : "text-zinc-400 hover:bg-zinc-900 hover:text-white"
                        }`}
                >
                    <Database size={18} />
                    Knowledge Bases
                </button>
            </nav>

            <div className="mt-6 min-h-0 flex-1 overflow-y-auto">
                <div className="mb-3 flex items-center gap-2 px-3">
                    <Clock3 size={13} className="shrink-0 text-zinc-500" />
                    <p className="truncate text-[10px] font-semibold uppercase tracking-wider text-zinc-500">
                        Recent conversations
                    </p>
                </div>

                <div className="space-y-1">
                    {conversations.map((conversation) => (
                        <div
                            key={conversation.id}
                            className={`group flex min-w-0 items-center rounded-lg ${activeConversationId === conversation.id
                                    ? "bg-zinc-800"
                                    : "hover:bg-zinc-900"
                                }`}
                        >
                            <button
                                type="button"
                                onClick={() => onSelectConversation(conversation.id)}
                                className="flex min-w-0 flex-1 items-center gap-2 px-3 py-2.5 text-left text-sm text-zinc-300"
                            >
                                <MessageSquare size={14} className="shrink-0 text-zinc-500" />
                                <span className="truncate">
                                    {conversation.title || "New Chat"}
                                </span>
                            </button>

                            <button
                                type="button"
                                onClick={() => onDeleteConversation(conversation.id)}
                                title="Delete conversation"
                                aria-label="Delete conversation"
                                className="mr-1 shrink-0 rounded p-1 text-zinc-500 opacity-0 transition hover:bg-red-500/10 hover:text-red-400 group-hover:opacity-100 focus:opacity-100"
                            >
                                <Trash2 size={14} />
                            </button>
                        </div>
                    ))}

                    {conversations.length === 0 && (
                        <p className="px-3 py-4 text-xs text-zinc-600">
                            No conversations yet.
                        </p>
                    )}
                </div>
            </div>

            <div className="mt-3 shrink-0 border-t border-zinc-800 pt-3">
                <div className="flex items-center gap-2.5 px-2 py-2">
                    <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-gradient-to-br from-indigo-500 to-purple-600">
                        <BrainCircuit size={17} />
                    </div>
                    <div className="min-w-0">
                        <p className="truncate text-xs font-medium">
                            YouTube Intelligence
                        </p>
                        <p className="truncate text-[10px] text-zinc-500">
                            AI Research Workspace
                        </p>
                    </div>
                </div>
            </div>
        </aside>
    );
}
