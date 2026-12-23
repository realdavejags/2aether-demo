export const getIssues = async () => {
  const res = await fetch("http://localhost:8000/issues");
  return res.json();
};