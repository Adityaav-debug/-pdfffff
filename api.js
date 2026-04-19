const API = "http://127.0.0.1:8000";

export async function uploadPDF(files) {
  const formData = new FormData();

  for (let file of files) {
    formData.append("files", file);
  }

  const res = await fetch(`${API}/upload/`, {
    method: "POST",
    body: formData,
  });

  return res.json();
}

export async function askQuestion(question) {
  const formData = new FormData();
  formData.append("question", question);

  const res = await fetch(`${API}/ask/`, {
    method: "POST",
    body: formData,
  });

  return res.json();
}