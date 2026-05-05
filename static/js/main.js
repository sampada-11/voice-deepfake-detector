// ── File Selection Handler ────────────────────────────────────
const audioFileInput = document.getElementById('audioFile');
const fileInfo       = document.getElementById('fileInfo');
const fileName       = document.getElementById('fileName');
const analyzeBtn     = document.getElementById('analyzeBtn');
const dropZone       = document.getElementById('dropZone');

// When user picks a file via browse button
audioFileInput.addEventListener('change', function () {
  handleFileSelect(this.files[0]);
});

// Drag & Drop support
dropZone.addEventListener('dragover', (e) => {
  e.preventDefault();
  dropZone.classList.add('drag-over');
});

dropZone.addEventListener('dragleave', () => {
  dropZone.classList.remove('drag-over');
});

dropZone.addEventListener('drop', (e) => {
  e.preventDefault();
  dropZone.classList.remove('drag-over');
  const file = e.dataTransfer.files[0];
  if (file) {
    audioFileInput.files = e.dataTransfer.files;
    handleFileSelect(file);
  }
});

function handleFileSelect(file) {
  if (!file) return;
  fileName.textContent = `${file.name}  (${(file.size / 1024).toFixed(1)} KB)`;
  fileInfo.classList.remove('d-none');
  analyzeBtn.disabled = false;
}

// ── Analyze Function ──────────────────────────────────────────
async function analyzeAudio() {
  const file = audioFileInput.files[0];
  if (!file) return;

  // Show loading, hide old result
  document.getElementById('loadingCard').classList.remove('d-none');
  document.getElementById('resultCard').classList.add('d-none');
  analyzeBtn.disabled = true;
  analyzeBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Analyzing...';

  // Build form data
  const formData = new FormData();
  formData.append('audio', file);

  try {
    const response = await fetch('/analyze', {
      method: 'POST',
      body: formData
    });

    const data = await response.json();

    // Hide loading
    document.getElementById('loadingCard').classList.add('d-none');

    if (data.error) {
      showError(data.error);
      return;
    }

    showResult(data);

  } catch (err) {
    document.getElementById('loadingCard').classList.add('d-none');
    showError('Connection error. Make sure the server is running.');
  } finally {
    analyzeBtn.disabled = false;
    analyzeBtn.innerHTML = '<i class="fas fa-search me-2"></i>Analyze Audio';
  }
}

// ── Show Result ───────────────────────────────────────────────
function showResult(data) {
  const isFake    = data.result === 'fake';
  const cardClass = isFake ? 'result-fake' : 'result-real';
  const icon      = isFake ? '⚠️' : '✅';
  const label     = isFake ? 'DEEPFAKE DETECTED' : 'GENUINE VOICE';
  const color     = isFake ? '#ff4444' : '#44cc44';
  const barColor  = isFake ? 'bg-danger' : 'bg-success';

  document.getElementById('resultBody').innerHTML = `
    <div class="p-3 rounded ${cardClass}">
      <div style="font-size: 4rem;">${icon}</div>
      <h2 class="fw-bold mt-2" style="color:${color}; letter-spacing:2px;">
        ${label}
      </h2>
      <p class="text-white-50 mt-1 mb-3">
        <i class="fas fa-file-audio me-1"></i>${data.filename}
      </p>

      <div class="row justify-content-center">
        <div class="col-8">
          <div class="d-flex justify-content-between mb-1">
            <small>Confidence</small>
            <small class="fw-bold">${data.confidence}%</small>
          </div>
          <div class="confidence-bar">
            <div class="${barColor} rounded" 
                 style="height:12px;width:${data.confidence}%;transition:width 1s;">
            </div>
          </div>
        </div>
      </div>

      <div class="row mt-4 g-3">
        <div class="col-4">
          <div class="bg-dark bg-opacity-50 rounded p-2">
            <small class="text-white-50 d-block">Model Result</small>
            <span class="fw-bold" style="color:${color}">${data.result.toUpperCase()}</span>
          </div>
        </div>
        <div class="col-4">
          <div class="bg-dark bg-opacity-50 rounded p-2">
            <small class="text-white-50 d-block">Confidence</small>
            <span class="fw-bold">${data.confidence}%</span>
          </div>
        </div>
        <div class="col-4">
          <div class="bg-dark bg-opacity-50 rounded p-2">
            <small class="text-white-50 d-block">Analysis Time</small>
            <span class="fw-bold">${data.duration}s</span>
          </div>
        </div>
      </div>

      <div class="mt-3">
        <a href="/history" class="btn btn-outline-light btn-sm me-2">
          <i class="fas fa-history me-1"></i>View History
        </a>
        <button onclick="resetForm()" class="btn btn-outline-light btn-sm">
          <i class="fas fa-redo me-1"></i>Analyze Another
        </button>
      </div>
    </div>
  `;

  document.getElementById('resultCard').classList.remove('d-none');
}

// ── Show Error ────────────────────────────────────────────────
function showError(message) {
  document.getElementById('resultBody').innerHTML = `
    <div class="alert alert-danger">
      <i class="fas fa-exclamation-circle me-2"></i>
      <strong>Error:</strong> ${message}
    </div>
  `;
  document.getElementById('resultCard').classList.remove('d-none');
}

// ── Reset Form ────────────────────────────────────────────────
function resetForm() {
  audioFileInput.value = '';
  fileInfo.classList.add('d-none');
  analyzeBtn.disabled = true;
  document.getElementById('resultCard').classList.add('d-none');
  fileName.textContent = '';
}