import axios from "axios";

export const api = axios.create({
  baseURL: "http://127.0.0.1:8000"
});

export const sendMessage = async (message: string) => {
  const res = await api.post("/chat", { message });
  return res.data.answer;
};

export const uploadDocument = async (file: File) => {
  const form = new FormData();
  form.append("file", file);
  await api.post("/upload", form);
};
