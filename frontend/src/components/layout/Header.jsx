
import { CircleHelp, Sparkles, PanelLeft } from "lucide-react";

export default function Header({
    title = "YouTube AI Assistant",
    onToggleSidebar,
    sidebarOpen = true,
}) {
    return (
        <header className="flex h-[48px] shrink-0 items-center justify-between border-b border-zinc-800 bg-[#111114] px-3 sm:px-4">

            <div className="flex min-w-0 items-center gap-2">
                <button
                    type="button"
                    onClick={onToggleSidebar}
                    title={sidebarOpen ? "Hide sidebar" : "Show sidebar"}
                    aria-label={sidebarOpen ? "Hide sidebar" : "Show sidebar"}
                    className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg text-zinc-400 transition hover:bg-zinc-800 hover:text-white"
                >
                    <PanelLeft size={18} />
                </button>

                <h1 className="truncate text-sm font-semibold text-white">
                    {title}
                </h1>
            </div>

            <div className="flex shrink-0 items-center gap-2">
                <div className="hidden items-center gap-2 rounded-full border border-indigo-500/20 bg-indigo-500/10 px-3 py-1 sm:flex">
                    <Sparkles size={13} className="text-indigo-400" />
                    <span className="text-[10px] font-medium text-indigo-300">
                        AI Powered
                    </span>
                </div>

                <button
                    type="button"
                    title="Help"
                    aria-label="Help"
                    className="rounded-lg p-1.5 text-zinc-400 transition hover:bg-zinc-800 hover:text-white"
                >
                    <CircleHelp size={17} />
                </button>
            </div>
        </header>
    );
}
