type Props = {
  role: "user" | "bot";
  text: string;
};

export default function Message({ role, text }: Props) {
  return (
    <div className={role === "user" ? "user-msg" : "bot-msg"}>
      {text}
    </div>
  );
}
