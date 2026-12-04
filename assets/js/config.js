// Picks the backend automatically:
//  - local development  -> Flask on http://127.0.0.1:5000
//  - anywhere else      -> the deployed backend on Render
// If you rename/redeploy the backend, change the Render URL below.
window.XYZ_API_URL = ["localhost", "127.0.0.1"].includes(location.hostname)
  ? "http://127.0.0.1:5000/api"
  : "https://algorythm26-teamalpha.onrender.com/api";
