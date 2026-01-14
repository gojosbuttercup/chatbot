import { useState } from "react";
import { generatePlan, modifyPlan } from "../api/plannerApi";
import type { PlanResponse } from "../types/plan";

import MessageBubble from "./MessageBubble";
import ModifyPanel from "./ModifyPanel";
import AgentLogs from "./AgentLogs";

export default function Chat() {
  const [messages, setMessages] = useState<
    { role: "user" | "system"; content: string }[]
  >([]);
  const [data, setData] = useState<PlanResponse | null>(null);
  const [showLogs, setShowLogs] = useState(false);
  const [showModify, setShowModify] = useState(false);
  const [input, setInput] = useState("");

  async function sendPrompt() {
    if (!input.trim()) return;

    console.log("[UI] Sending prompt:", input);

    const userMessage = input;
    setInput("");

    setMessages((m) => [...m, { role: "user", content: userMessage }]);

    const res = await generatePlan(userMessage);

    setData(res);
    setMessages((m) => [...m, { role: "system", content: res.plan }]);
  }

  async function applyModify(text: string) {
    if (!data) return;

    console.log("[UI] Modifying plan:", text);

    const res = await modifyPlan(data.plan, text);
    setData(res);
    setMessages((m) => [...m, { role: "system", content: res.plan }]);
  }

  return (
    <div className="chat-wrapper">
      <div className="chat-messages">
        {messages.map((m, i) => (
          <MessageBubble key={i} role={m.role} content={m.content} />
        ))}

        {data && (
          <>
            <button onClick={() => setShowModify(!showModify)}>
              Modify Plan
            </button>
            <button onClick={() => setShowLogs(!showLogs)}>
              How was this done?
            </button>

            {showModify && (
              <div className="panel">
                <ModifyPanel onSubmit={applyModify} />
              </div>
            )}

            {showLogs && (
              <div className="panel">
                <AgentLogs logs={data.logs} />
              </div>
            )}
          </>
        )}
      </div>

      <div className="chat-input">
        <div className="chat-input-inner">
          <textarea
            rows={2}
            placeholder="Send a message..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                sendPrompt();
              }
            }}
          />
          <button className="primary" onClick={sendPrompt}>
            Send
          </button>
        </div>
      </div>
    </div>
  );
}
