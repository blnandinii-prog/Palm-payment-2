(function () {
  const role = document.body.dataset.role || "user";
  const balanceText = document.getElementById("balanceText");
  const palmBadge = document.getElementById("palmBadge");
  const statusBox = document.getElementById("statusBox");
  const statusMessage = document.getElementById("statusMessage");
  const statusTimer = document.getElementById("statusTimer");
  const cancelBtn = document.getElementById("cancelBtn");
  const registerBtn = document.getElementById("registerBtn");
  const payBtn = document.getElementById("payBtn");
  const payAmountInput = document.getElementById("payAmount");
  const historyBtn = document.getElementById("historyBtn");
  const refreshHistoryBtn = document.getElementById("refreshHistoryBtn");
  const historyCard = document.getElementById("historyCard");
  const txList = document.getElementById("txList");
  let localOverrideMsg = null;
  function setStatusStyle(msg, isRunning) {
    if (!statusBox) return;
    statusBox.classList.remove("status-success", "status-error", "status-running");
    if (isRunning) {
      statusBox.classList.add("status-running");
      return;
    }
    const lower = (msg || "").toLowerCase();
    if (lower.startsWith("paid rs") || lower === "palm registered") {
      statusBox.classList.add("status-success");
    } else if (
      lower.includes("not matched") ||
      lower.includes("low balance") ||
