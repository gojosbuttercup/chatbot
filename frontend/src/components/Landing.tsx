interface Props {
  onStart: () => void;
}

export default function Landing({ onStart }: Props) {
  return (
    <div className="landing">
      <h1>MULTI-AGENT PLANNER SYSTEM</h1>
      <p>Collaborative AI agents that plan, revise, and explain.</p>
      <button className="primary" onClick={onStart}>
        Let’s Go
      </button>
    </div>
  );
}
