import ChatPanel from "@/components/ChatPanel";
import IndexModal from "@/components/IndexModal";

export default function Home() {
  return (
    <main className="flex-1 flex flex-col h-screen overflow-hidden">
      <div className="flex-1 overflow-y-auto">
        {/* Messages area */}
        <div className="max-w-3xl mx-auto px-4 py-8">
          {/* Messages will be rendered here */}
        </div>
      </div>
      
      <div className="flex-none p-4 w-full max-w-3xl mx-auto">
        <ChatPanel />
        <div className="mt-4 flex justify-center">
          <IndexModal />
        </div>
      </div>
    </main>
  );
}
