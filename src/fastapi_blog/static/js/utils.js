// Extract useful messages from FastAPI validation and HTTP errors.
export function getErrorMessage(error) {
  if (typeof error.detail === "string") {
    return error.detail;
  }

  if (Array.isArray(error.detail)) {
    return error.detail.map((item) => item.msg).join(". ");
  }

  return "An error occurred. Please try again.";
}

export function showModal(modalId) {
  const element = document.getElementById(modalId);
  if (!element) return null;

  const modal = bootstrap.Modal.getOrCreateInstance(element);
  modal.show();
  return modal;
}

export function hideModal(modalId) {
  const element = document.getElementById(modalId);
  if (!element) return;

  bootstrap.Modal.getInstance(element)?.hide();
}
