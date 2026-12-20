// import {
//     BrainCircuit,
//     LayoutDashboard,
//     MessageSquare,
//     Youtube,
// } from "lucide-react";

// export default function Sidebar({ activeTab, setActiveTab }) {
//     const menuItems = [
//         {
//             id: "dashboard",
//             label: "Dashboard",
//             icon: LayoutDashboard,
//         },
//         {
//             id: "chat",
//             label: "AI Chat",
//             icon: MessageSquare,
//         },
//     ];

//     return (
//         <aside className="flex min-h-screen w-64 flex-col border-r border-zinc-800 bg-zinc-950 p-5 text-white">
//             <div className="mb-10 flex items-center gap-3">
//                 <div className="rounded-xl bg-indigo-500 p-2">
//                     <BrainCircuit size={25} />
//                 </div>

//                 <div>
//                     <h2 className="font-bold">YouTube</h2>
//                     <p className="text-xs text-zinc-400">Intelligence AI</p>
//                 </div>
//             </div>

//             <nav className="space-y-2">
//                 {menuItems.map((item) => {
//                     const Icon = item.icon;

//                     return (
//                         <button
//                             key={item.id}
//                             onClick={() => setActiveTab(item.id)}
//                             className={`flex w-full items-center gap-3 rounded-lg px-4 py-3 text-sm ${activeTab === item.id
//                                     ? "bg-indigo-500 text-white"
//                                     : "text-zinc-400 hover:bg-zinc-900 hover:text-white"
//                                 }`}
//                         >
//                             <Icon size={19} />
//                             {item.label}
//                         </button>
//                     );
//                 })}
//             </nav>

//             <div className="mt-auto border-t border-zinc-800 pt-5 text-xs text-zinc-500">
//                 YouTube Intelligence RAG
//                 <p className="mt-1">AI-powered video research</p>
//             </div>
//         </aside>
//     );
// }

import {
    BrainCircuit,
    LayoutDashboard,
    MessageSquare,
} from "lucide-react";

export default function Sidebar({ activeTab, setActiveTab }) {
    const menuItems = [
        {
            id: "dashboard",
            label: "Dashboard",
            icon: LayoutDashboard,
        },
        {
            id: "chat",
            label: "AI Chat",
            icon: MessageSquare,
        },
    ];

    return (
        <aside className="flex min-h-screen w-64 flex-col border-r border-zinc-800 bg-zinc-950 p-5 text-white">
            {/* Logo */}
            <div className="mb-10 flex items-center gap-3">
                <div className="rounded-xl bg-indigo-500 p-2">
                    <BrainCircuit size={25} />
                </div>

                <div>
                    <h2 className="font-bold">YouTube</h2>
                    <p className="text-xs text-zinc-400">
                        Intelligence AI
                    </p>
                </div>
            </div>

            {/* Navigation */}
            <nav className="space-y-2">
                {menuItems.map((item) => {
                    const Icon = item.icon;

                    return (
                        <button
                            key={item.id}
                            onClick={() => setActiveTab(item.id)}
                            className={`flex w-full items-center gap-3 rounded-lg px-4 py-3 text-sm transition ${activeTab === item.id
                                    ? "bg-indigo-500 text-white"
                                    : "text-zinc-400 hover:bg-zinc-900 hover:text-white"
                                }`}
                        >
                            <Icon size={19} />
                            {item.label}
                        </button>
                    );
                })}
            </nav>

            {/* Footer */}
            <div className="mt-auto border-t border-zinc-800 pt-5 text-xs text-zinc-500">
                YouTube Intelligence RAG
                <p className="mt-1">AI-powered video research</p>
            </div>
        </aside>
    );
}
