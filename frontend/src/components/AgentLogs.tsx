import type { AgentLog } from "../types/plan";

interface Props {
  logs: AgentLog[];
}

export default function AgentLogs({ logs }: Props) {
  console.log("[AgentLogs] logs:", logs);

  return (
    <div>
      <h3>Agent Reasoning</h3>
      {logs.map((log, i) => (
        <div key={i}>
          <strong>{log.agent}</strong>
          <pre>{log.content}</pre>
        </div>
      ))}
    </div>
  );
}
