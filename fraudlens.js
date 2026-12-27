document.getElementById("checkBtn").addEventListener("click", () => {
  const amount = Number(document.getElementById("amount").value || 0);
  const hour = Number(document.getElementById("hour").value || 0);
  const intl = Number(document.getElementById("intl").value || 0);

  let score = 10;
  if (amount > 250) score += 35;
  if (intl === 1) score += 30;
  if (hour < 5) score += 20;
  score = Math.min(score, 99);

  const label = score >= 60 ? "HIGH RISK" : "LOW RISK";
  document.getElementById("output").textContent = `Risk Score: ${score}% (${label})`;
});
