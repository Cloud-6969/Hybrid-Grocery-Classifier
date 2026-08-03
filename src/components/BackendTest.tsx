import { useEffect, useState } from "react";
import axios from "axios";
import { API_BASE_URL, apiHeaders } from "../config";

const BackendTest = () => {
  const [message, setMessage] = useState<string>("Loading...");

  useEffect(() => {
    axios
      .get(`${API_BASE_URL}/`, { headers: apiHeaders() })
      .then((res) => {
        setMessage(res.data.message);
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
