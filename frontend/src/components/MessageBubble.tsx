interface Props {
  role: "user" | "system";
  content: string;
}

export default function MessageBubble({ role, content }: Props) {
  return (
    <div className={`message ${role}`}>
      <pre style={{ whiteSpace: "pre-wrap", margin: 0 }}>
        {content}
      </pre>
    </div>
  );
}
