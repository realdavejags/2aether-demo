export const getIssues = async () => {
  const res = await fetch(`${import.meta.env.VITE_API_URL || (import.meta.env.DEV ? "http://127.0.0.1:8000" : "")}/issues`);
  return res.json();
};