export default function ModifyPanel({
  onSubmit,
}: {
  onSubmit: (text: string) => void;
}) {
  let value = "";

  return (
    <div>
      <textarea
        rows={3}
        placeholder="e.g. Focus more on Chemistry"
        onChange={(e) => (value = e.target.value)}
      />
      <button className="secondary" onClick={() => onSubmit(value)}>
        Apply Modification
      </button>
    </div>
  );
}
