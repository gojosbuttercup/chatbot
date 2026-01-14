type Props = {
  chats: string[];
  selectChat: (index: number) => void;
};

export default function Sidebar({ chats, selectChat }: Props) {
  return (
    <div className="sidebar">
      <h3>Chats</h3>
      {chats.map((c, i) => (
        <div key={i} className="chat-item" onClick={() => selectChat(i)}>
          {c}
        </div>
      ))}
    </div>
  );
}
