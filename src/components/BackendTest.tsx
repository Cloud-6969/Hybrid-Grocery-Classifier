import { useEffect, useState } from "react";
import axios from "axios";

const BackendTest = () => {
  const [message, setMessage] = useState<string>("Loading...");

  useEffect(() => {
    axios
      .get("http://localhost:8000/test")
      .then((res) => {
        setMessage(res.data.status);
      })
      .catch(() => {
        setMessage("Backend not reachable ❌");
      });
  }, []);

  return (
    <div style={{ padding: "20px", fontSize: "20px" }}>
      {message}
    </div>
  );
};

export default BackendTest;
