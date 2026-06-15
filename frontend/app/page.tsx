import ChatPanel from "@/components/ChatPanel";

export default function Home() {
  return (
    <main className="flex-1 flex flex-col h-screen overflow-hidden bg-zinc-950 text-white">
      <ChatPanel />
    </main>
  );
}
