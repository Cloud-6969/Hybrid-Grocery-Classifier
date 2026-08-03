import { useEffect, useState } from "react";
import axios from "axios";
import { apiUrl } from "../lib/api";

const BackendTest = () => {
  const [message, setMessage] = useState<string>("Loading...");

  useEffect(() => {
    axios
      .get(apiUrl("/test"))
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
