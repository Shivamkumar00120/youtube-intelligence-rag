import KnowledgeBases from "./pages/KnowledgeBases";
import { useEffect, useState } from "react";
import Sidebar from "./components/layout/sidebar";
import Header from "./components/layout/Header";
import Dashboard from "./pages/Dashboard";

const STORAGE_KEY = "youtube-intelligence-conversations";

function createConversation() {
  return {
    id: crypto.randomUUID(),
    title: "New Chat",
    videoId: null,
    videoInfo: null,
    messages: [],
    updatedAt: Date.now(),
  };
}

function loadConversations() {
  try {
    const saved = localStorage.getItem(STORAGE_KEY);

    if (saved) {
      const parsed = JSON.parse(saved);

      if (
        Array.isArray(parsed) &&
        parsed.length > 0 &&
        parsed[0]?.id
      ) {
        return parsed;
      }
    }
  } catch (error) {
    console.error("Unable to load conversations:", error);
  }

  return [createConversation()];
}

export default function App() {
  const [initialState] = useState(() => {
    const savedConversations = loadConversations();

    return {
      conversations: savedConversations,
      activeId: savedConversations[0].id,
    };
  });

  const [conversations, setConversations] = useState(
    initialState.conversations
  );

  const [activeConversationId, setActiveConversationId] = useState(
    initialState.activeId
  );

  const [activeTab, setActiveTab] = useState("chat");
  const [sidebarOpen, setSidebarOpen] = useState(true);

  const activeConversation =
    conversations.find(
      (item) => item.id === activeConversationId
    ) || conversations[0];

  useEffect(() => {
    try {
      localStorage.setItem(
        STORAGE_KEY,
        JSON.stringify(conversations)
      );
    } catch (error) {
      console.error("Unable to save conversations:", error);
    }
  }, [conversations]);

  const handleNewChat = () => {
    const newConversation = createConversation();

    setConversations((previous) => [
      newConversation,
      ...previous,
    ]);

    setActiveConversationId(newConversation.id);
    setActiveTab("chat");
  };

  const handleUpdateConversation = (updates) => {
    setConversations((previous) =>
      previous.map((item) =>
        item.id === activeConversationId
          ? {
            ...item,
            ...updates,
            updatedAt: Date.now(),
          }
          : item
      )
    );
  };

  const handleSelectConversation = (id) => {
    setActiveConversationId(id);
    setActiveTab("chat");
  };

  const handleDeleteConversation = (id) => {
    const remaining = conversations.filter(
      (item) => item.id !== id
    );

    if (remaining.length === 0) {
      const newConversation = createConversation();

      setConversations([newConversation]);
      setActiveConversationId(newConversation.id);
      setActiveTab("chat");
      return;
    }

    setConversations(remaining);

    if (id === activeConversationId) {
      setActiveConversationId(remaining[0].id);
    }
  };

  return (
    <div className="flex h-dvh min-h-0 overflow-hidden bg-zinc-950 text-white">

      {/* Sidebar */}
      {sidebarOpen && (
        <Sidebar
          activeTab={activeTab}
          setActiveTab={setActiveTab}
          onNewChat={handleNewChat}
          conversations={conversations}
          activeConversationId={activeConversationId}
          onSelectConversation={handleSelectConversation}
          onDeleteConversation={handleDeleteConversation}
        />
      )}

      {/* Main Application */}
      <div className="flex min-w-0 min-h-0 flex-1 flex-col overflow-hidden">

        <Header
          title={
            activeTab === "dashboard"
              ? "Dashboard"
              : activeConversation?.title ||
              "YouTube AI Assistant"
          }
          sidebarOpen={sidebarOpen}
          onToggleSidebar={() =>
            setSidebarOpen((previous) => !previous)
          }
        />

        <main className="min-h-0 flex-1 overflow-hidden">

          {activeTab === "knowledge-bases" ? (
            <KnowledgeBases />
          ) : (
            <Dashboard
              key={activeConversation?.id}
              conversation={activeConversation}
              onUpdateConversation={handleUpdateConversation}
            />
          )}

        </main>
      </div>
    </div>
  );
}
