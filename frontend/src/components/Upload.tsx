import { uploadDocument } from "../api/chatApi";

export default function Upload() {
  const upload = async (e: any) => {
    const file = e.target.files[0];
    await uploadDocument(file);
    alert("Document uploaded to RAG system");
  };

  return <input type="file" onChange={upload} />;
}
