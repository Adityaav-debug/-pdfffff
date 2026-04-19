import React from "react";
import Upload from "./components/Upload";
import ChatBox from "./components/ChatBox";
import "./styles/main.css";

function App() {
  return (
    <div className="container">
      <div className="header">
        📄 PDF QA Tool
        <span
          style={{
            fontSize: "12px",
            marginLeft: "10px",
            color: "#94a3b8",
          }}
        >
          AI-powered document assistant
        </span>
      </div>

      <Upload />
      <ChatBox />
    </div>
  );
}

export default App;