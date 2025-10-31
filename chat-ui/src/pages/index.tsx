import DefaultLayout from "@/layouts/default";
import { Input } from "@heroui/input";
import { api } from "@/api";
import { useState, useRef, useEffect } from "react";

type Message = {
  role: "user" | "assistant";
  text: string;
};

type Reply = {
  reply: string;
};

export default function IndexPage() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState<Message[]>([]);
  const [loading, setLoading] = useState(false);
  const listRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    // scroll to bottom when messages change
    if (listRef.current) {
      listRef.current.scrollTop = listRef.current.scrollHeight;
    }
  }, [messages, loading]);

  const handleSend = async () => {
    const trimmed = message.trim();
    if (!trimmed) return;

    // append user's message immediately
    setMessages((m) => [...m, { role: "user", text: trimmed }]);
    setMessage("");
    setLoading(true);

    try {
      const response = await api.post<Reply>("/chat", { message: trimmed });
      const assistantMessage = response.data.reply;
      setMessages((m) => [...m, { role: "assistant", text: assistantMessage }]);
      console.log(response.data);
    } catch (error) {
      console.error("Error calling /chat:", error);
      setMessages((m) => [...m, { role: "assistant", text: "Error: failed to get a response" }]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyDown = async (event: React.KeyboardEvent<HTMLInputElement>) => {
    if (event.key === "Enter") {
      await handleSend();
    }
  };

  return (
    <DefaultLayout>
      <section className="flex flex-col items-center justify-center gap-4 py-8 md:py-10">
        <div className="w-full h-[60vh] rounded-lg overflow-hidden flex flex-col">
          <div ref={listRef} className="p-4 h-full flex-1 overflow-auto bg-slate-900">
            <div className="flex flex-col gap-3">
              {messages.map((m, i) => (
                <div
                  key={i}
                  className={`flex ${m.role === "user" ? "justify-end" : "justify-start"}`}
                >
                  <div
                    className={`max-w-[80%] px-4 py-2 rounded-lg text-sm whitespace-pre-wrap ${
                      m.role === "user"
                        ? "bg-blue-600 text-white rounded-br-none"
                        : "bg-gray-100 text-gray-900 rounded-bl-none"
                    }`}
                  >
                    {m.text}
                  </div>
                </div>
              ))}

              {loading && (
                <div className="flex justify-start">
                  <div className="max-w-[80%] px-4 py-2 rounded-lg text-sm bg-gray-100 text-gray-900">
                    ...
                  </div>
                </div>
              )}
            </div>
          </div>

          <div className="p-4 bg-slate-900">
            <Input
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Type a message and press Enter"
            />
          </div>
        </div>
      </section>
    </DefaultLayout>
  );
}
