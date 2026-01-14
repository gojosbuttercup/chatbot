import { useState } from "react";
import { sendMessage } from "../api/chatApi";
import Message from "./Message";

type ChatMessage = {
  role: "user" | "bot";
  text: string;
};

export default function ChatWindow() {
  const [input, setInput] = useState<string>("");
  const [messages, setMessages] = useState<ChatMessage[]>([]);

  const send = async () => {
    if (!input.trim()) return;

    const userMsg: ChatMessage = { role: "user", text: input };
    setMessages(prev => [...prev, userMsg]);

    const reply = await sendMessage(input);
    const botMsg: ChatMessage = { role: "bot", text: reply };

    setMessages(prev => [...prev, botMsg]);
    setInput("");
  };

  return (
    <div className="chat-window">
      <div className="messages">
        {messages.map((m, i) => (
          <Message key={i} role={m.role} text={m.text} />
        ))}
      </div>

      <div className="input-bar">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Send a message..."
        />
        <button onClick={send}>Send</button>
      </div>
    </div>
  );
}
