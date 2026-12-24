const form = document.getElementById("contact-form");
const statusText = document.getElementById("form-status");

form.addEventListener("submit", (event) => {
  event.preventDefault(); // There is no backend: nothing is sent

  // Remove spaces so a field with only blanks counts as empty
  form.querySelectorAll("input:not([type=checkbox]), textarea").forEach((field) => {
    field.value = field.value.trim();
  });

  if (!form.checkValidity()) {
    form.reportValidity(); // The browser shows the error next to the field
    statusText.textContent = "Please check the highlighted field.";
    return;
  }

  statusText.textContent = "Form checked. This is a demo, so your message was not sent or saved.";
  form.reset();
});