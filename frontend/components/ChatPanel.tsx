export default function ChatPanel() {
  return (
    <div className="bg-zinc-800 border border-zinc-700 rounded-xl p-2 flex gap-2">
      <input
        type="text"
        placeholder="Message..."
        className="flex-1 bg-transparent px-3 py-2 outline-none text-zinc-100 placeholder:text-zinc-400"
      />
      <button className="bg-zinc-700 hover:bg-zinc-600 px-4 py-2 rounded-lg font-medium transition-colors">
        Send
      </button>
    </div>
  );
}
