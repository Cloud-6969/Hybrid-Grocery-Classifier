import { useEffect, useState } from "react";
import axios from "axios";

const BackendTest = () => {
  const [message, setMessage] = useState<string>("Loading...");

  useEffect(() => {
    axios
      .get("http://localhost:8000/test")
      .then((res) => {
        setMessage(res.data?.message ?? "Backend responded without a message");
      })
      .catch((err) => {
        console.error("Backend health check failed", err);
        setMessage(`Backend not reachable ❌ (${err.message})`);
      });
  }, []);

  return (
    <div style={{ padding: "20px", fontSize: "20px" }}>
      {message}
    </div>
  );
};

export default BackendTest;
