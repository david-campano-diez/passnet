// Switch every price between monthly and yearly
const toggle = document.getElementById('yearly');

function showPrices() {
  document.querySelectorAll('.price').forEach((price) => {
    price.textContent = toggle.checked ? price.dataset.yearly : price.dataset.monthly;
  });
}

toggle.addEventListener('change', showPrices);
showPrices();
