window.onload = () => {
  const alertBox = document.getElementById("recent-alert");
  if (alertBox) {
    setTimeout(() => alertBox.style.display = "none", 5000);
  }
};
