import React, { useState, useRef, useEffect } from "react";
import { askQuestion } from "../services/api";

function ChatBox() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const chatEndRef = useRef(null);

  const scrollToBottom = () => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleAsk = async () => {
    if (!question || loading) return;

    const userMsg = { type: "user", text: question };
    setMessages((prev) => [...prev, userMsg]);

    setLoading(true);

    try {
      const res = await askQuestion(question);
      const aiMsg = { type: "ai", text: res.answer };
      setMessages((prev) => [...prev, aiMsg]);
    } catch {
      setMessages((prev) => [
        ...prev,
        { type: "ai", text: "Error getting response" },
      ]);
    }

    setLoading(false);
    setQuestion("");
  };

  return (
    <>
      <div className="chat-area">

        {/* ✅ CENTERED EMPTY STATE */}
        {messages.length === 0 && (
          <div
            style={{
              textAlign: "center",
              marginTop: "100px",
              opacity: 0.7,
            }}
          >
            <h2>📄 Upload a PDF</h2>
            <p>Ask questions about your document instantly</p>

            <div style={{ marginTop: "20px", fontSize: "14px" }}>
              <p>Try:</p>
              <p>• Summarize this document</p>
              <p>• What are key skills?</p>
              <p>• Give important points</p>
            </div>
          </div>
        )}

        {/* MESSAGES */}
        {messages.map((msg, i) => (
          <div key={i} className={`message ${msg.type}`}>
            <b>{msg.type === "user" ? "You" : "AI"}:</b> {msg.text}
          </div>
        ))}

        {/* LOADING */}
        {loading && (
          <div className="message ai">
            Thinking... <span className="spinner"></span>
          </div>
        )}

        <div ref={chatEndRef} />
      </div>

      {/* INPUT */}
      <div className="input-area">
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Ask anything about your PDF..."
        />
        <button onClick={handleAsk} disabled={loading}>
          {loading ? "..." : "Send"}
        </button>
      </div>
    </>
  );
}

export default ChatBox;