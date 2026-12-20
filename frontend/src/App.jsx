
import { useState } from "react";
import Sidebar from "./components/layout/sidebar";
import Header from "./components/layout/Header";
import Dashboard from "./pages/Dashboard";

export default function App() {
  const [activeTab, setActiveTab] = useState("dashboard");

  const pageTitle =
    activeTab === "dashboard" ? "Dashboard" : "AI Chat";

  return (
    <div className="flex min-h-screen bg-zinc-950">
      {/* Sidebar */}
      <Sidebar
        activeTab={activeTab}
        setActiveTab={setActiveTab}
      />

      {/* Main application */}
      <div className="min-w-0 flex-1">
        <Header title={pageTitle} />

        <Dashboard />
      </div>
    </div>
  );
}
