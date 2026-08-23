// Auto-hide alert messages after 3 seconds
document.addEventListener('DOMContentLoaded', function () {
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(function (alert) {
    setTimeout(function () {
      alert.classList.add('alert-fade-out');
      setTimeout(function () {
        alert.remove();
      }, 500); // wait for fade-out animation to finish
    }, 3000); // show for 3 seconds
  });
});