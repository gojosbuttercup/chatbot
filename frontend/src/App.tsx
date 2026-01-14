import { useState } from "react";
import Sidebar from "./components/Sidebar";
import ChatWindow from "./components/ChatWindow";
import Upload from "./components/Upload";
import "./index.css";

export default function App() {
  const [chats, setChats] = useState(["Chat 1"]);

  return (
    <div className="app">
      <Sidebar chats={chats} selectChat={() => {}} />

      <div className="main">
        <Upload />
        <ChatWindow />
      </div>
    </div>
  );
}
