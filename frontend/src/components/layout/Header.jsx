
import { CircleHelp, Sparkles } from "lucide-react";

export default function Header({ title = "Dashboard" }) {
    return (
        <header className="flex h-20 items-center justify-between border-b border-zinc-800 bg-zinc-950 px-8 text-white">
            <div>
                <h1 className="text-xl font-semibold">
                    {title}
                </h1>
                <p className="mt-1 text-xs text-zinc-500">
                    Your AI-powered YouTube research assistant
                </p>
            </div>

            <div className="flex items-center gap-4">
                <button
                    type="button"
                    className="rounded-lg p-2 text-zinc-400 hover:bg-zinc-800 hover:text-white"
                    title="Help"
                >
                    <CircleHelp size={20} />
                </button>

                <div className="flex items-center gap-2 rounded-full border border-indigo-500/30 bg-indigo-500/10 px-4 py-2">
                    <Sparkles size={16} className="text-indigo-400" />
                    <span className="text-sm text-indigo-300">
                        AI Assistant
                    </span>
                </div>
            </div>
        </header>
    );
}
