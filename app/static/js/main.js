// Small interface helpers for the existing Flask forms.
document.addEventListener('DOMContentLoaded', function () {
  const form = document.getElementById('uploadForm');
  const loader = document.getElementById('loader');
  const clearBtn = document.getElementById('clearBtn');
  const input = document.getElementById('audio_file');
  const dropZone = document.getElementById('dropZone');
  const fileName = document.getElementById('fileName');

  function displayFile(file) {
    if (!file || !fileName || !dropZone) return;
    fileName.textContent = file.name;
    dropZone.classList.add('has-file');
  }

  if (input) {
    input.addEventListener('change', function () {
      displayFile(input.files && input.files[0]);
    });
  }

  if (dropZone && input) {
    ['dragenter', 'dragover'].forEach(function (eventName) {
      dropZone.addEventListener(eventName, function (event) {
        event.preventDefault();
        dropZone.classList.add('is-dragging');
      });
    });
    ['dragleave', 'drop'].forEach(function (eventName) {
      dropZone.addEventListener(eventName, function (event) {
        event.preventDefault();
        dropZone.classList.remove('is-dragging');
      });
    });
    dropZone.addEventListener('drop', function (event) {
      const files = event.dataTransfer && event.dataTransfer.files;
      if (!files || !files.length) return;
      try {
        const transfer = new DataTransfer();
        transfer.items.add(files[0]);
        input.files = transfer.files;
        displayFile(files[0]);
      } catch (_error) {
        // The native picker remains available on browsers without DataTransfer support.
      }
    });
    dropZone.addEventListener('keydown', function (event) {
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        input.click();
      }
    });
  }

  if (form && loader) {
    form.addEventListener('submit', function (event) {
      if (input && !input.files.length) {
        event.preventDefault();
        input.focus();
        return;
      }
      loader.classList.remove('d-none');
    });
  }

  if (clearBtn && input) {
    clearBtn.addEventListener('click', function () {
      input.value = '';
      if (fileName) fileName.textContent = 'No file selected';
      if (dropZone) dropZone.classList.remove('has-file');
    });
  }

  document.querySelectorAll('[data-password-toggle]').forEach(function (button) {
    button.addEventListener('click', function () {
      const field = document.getElementById(button.getAttribute('data-password-toggle'));
      if (!field) return;
      const show = field.type === 'password';
      field.type = show ? 'text' : 'password';
      button.textContent = show ? 'Hide' : 'Show';
      button.setAttribute('aria-label', show ? 'Hide password' : 'Show password');
    });
  });

  const uploadedAudio = document.getElementById('uploadedAudio');
  if (uploadedAudio) {
    setTimeout(function () {
      try { uploadedAudio.focus(); } catch (_error) { /* focus is optional */ }
    }, 250);
  }
});
