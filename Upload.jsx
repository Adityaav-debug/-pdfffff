import React, { useState } from "react";
import { uploadPDF } from "../services/api";

function Upload() {
  const [files, setFiles] = useState([]);
  const [fileName, setFileName] = useState("");

  const handleChange = (e) => {
    setFiles(e.target.files);
    setFileName(e.target.files[0]?.name || "");
  };

  const handleUpload = async () => {
    if (!files.length) return alert("Select file first");
    await uploadPDF(files);
    alert("Upload successful");
  };

  return (
    <div className="upload-bar">
      <input type="file" multiple onChange={handleChange} />
      <button onClick={handleUpload}>Upload</button>
      {fileName && <span className="file-name">📄 {fileName}</span>}
    </div>
  );
}

export default Upload;