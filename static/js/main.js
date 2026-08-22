// ── File Selection Handler ────────────────────────────────────
const audioFileInput = document.getElementById('audioFile');
const fileInfo       = document.getElementById('fileInfo');
const fileDetails    = document.getElementById('fileDetails');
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
  
  // Basic validation check before upload
  const validExtensions = ['wav', 'mp3', 'ogg', 'flac'];
  const ext = file.name.split('.').pop().toLowerCase();
  
  if (!validExtensions.includes(ext)) {
    showError("Invalid file type. Please upload a WAV, MP3, OGG, or FLAC file.");
    resetForm();
    return;
  }
  
  if (file.size > 10 * 1024 * 1024) {
    showError("File is too large. Maximum size is 10 MB.");
    resetForm();
    return;
  }
  
  // Hide drop zone, show file info
  dropZone.classList.add('d-none');
  
  fileName.textContent = file.name;
  fileDetails.textContent = `${ext.toUpperCase()} Audio • ${(file.size / 1024).toFixed(1)} KB`;
  fileInfo.classList.remove('d-none');
  
  analyzeBtn.disabled = false;
  document.getElementById('resultCard').classList.add('d-none');
}

// ── Analyze Function ──────────────────────────────────────────
async function analyzeAudio() {
  const file = audioFileInput.files[0];
  if (!file) return;

  // Show loading state
  document.getElementById('loadingCard').classList.remove('d-none');
  document.getElementById('resultCard').classList.add('d-none');
  fileInfo.classList.add('d-none');
  
  analyzeBtn.disabled = true;
  analyzeBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Processing Audio...';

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
      fileInfo.classList.remove('d-none');
      return;
    }

    showResult(data);

  } catch (err) {
    document.getElementById('loadingCard').classList.add('d-none');
    showError('Connection error. The classical ML backend is unreachable.');
    fileInfo.classList.remove('d-none');
  } finally {
    analyzeBtn.disabled = false;
    analyzeBtn.innerHTML = '<i class="fas fa-search me-2"></i>Analyze Audio';
  }
}

// ── Show Result ───────────────────────────────────────────────
function showResult(data) {
  const isFake    = data.result === 'fake';
  const cardClass = isFake ? 'result-fake' : 'result-real';
  const icon      = isFake ? 'fa-shield-halved' : 'fa-check-circle';
  const label     = isFake ? 'Potential Deepfake' : 'Genuine Voice';
  const status    = isFake ? 'FAKE' : 'REAL';
  const color     = isFake ? 'var(--vg-red)' : 'var(--vg-green)';
  const barClass  = isFake ? 'confidence-fill-fake' : 'confidence-fill-real';

  document.getElementById('resultBody').innerHTML = `
    <div class="p-4 rounded ${cardClass} text-center">
      <div class="result-icon">
        <i class="fas ${icon}"></i>
      </div>
      <h3 class="fw-bold mb-1" style="color: ${color}; letter-spacing: -0.02em;">
        ${label}
      </h3>
      <h2 class="fw-bold text-white mb-4">${status}</h2>
      
      <p class="text-muted small mb-4">
        <i class="fas fa-file-audio me-2 opacity-50"></i>${data.filename}
      </p>

      <div class="row justify-content-center mb-4">
        <div class="col-md-8 text-start">
          <div class="d-flex justify-content-between mb-2">
            <span class="text-white fw-medium">Confidence Score</span>
            <span class="fw-bold" style="color: ${color};">${data.confidence}%</span>
          </div>
          <div class="confidence-bar">
            <div class="${barClass}" style="width: ${data.confidence}%; height: 100%; transition: width 1s cubic-bezier(0.4, 0, 0.2, 1);"></div>
          </div>
        </div>
      </div>

      <div class="row mt-4 g-3 justify-content-center">
        <div class="col-md-4 col-6">
          <div class="bg-dark bg-opacity-25 border border-secondary border-opacity-25 rounded p-3">
            <small class="text-muted d-block mb-1">Audio Duration</small>
            <span class="fw-bold text-white fs-5">${data.duration} sec</span>
          </div>
        </div>
        <div class="col-md-4 col-6">
          <div class="bg-dark bg-opacity-25 border border-secondary border-opacity-25 rounded p-3">
            <small class="text-muted d-block mb-1">Classifier</small>
            <span class="fw-bold text-white fs-5">RBF SVM</span>
          </div>
        </div>
        <div class="col-md-4 col-12">
          <div class="bg-dark bg-opacity-25 border border-secondary border-opacity-25 rounded p-3">
            <small class="text-muted d-block mb-1">Features Extracted</small>
            <span class="fw-bold text-white fs-5">36</span>
          </div>
        </div>
      </div>

      <div class="mt-5 d-flex justify-content-center gap-3">
        <button onclick="resetForm(event)" class="btn btn-outline-light">
          <i class="fas fa-undo me-2"></i>Analyze Another File
        </button>
        <a href="/history" class="btn btn-primary">
          View History <i class="fas fa-arrow-right ms-2"></i>
        </a>
      </div>
    </div>
  `;

  document.getElementById('resultCard').classList.remove('d-none');
}

// ── Show Error ────────────────────────────────────────────────
function showError(message) {
  document.getElementById('resultBody').innerHTML = `
    <div class="vg-card" style="border-left: 4px solid var(--vg-red);">
      <h5 class="text-white mb-2"><i class="fas fa-exclamation-triangle me-2" style="color: var(--vg-red);"></i>Analysis Failed</h5>
      <p class="text-muted mb-0">${message}</p>
      <button onclick="resetForm(event)" class="btn btn-outline-light btn-sm mt-4">
        <i class="fas fa-undo me-2"></i>Try Again
      </button>
    </div>
  `;
  document.getElementById('resultCard').classList.remove('d-none');
}

// ── Reset Form ────────────────────────────────────────────────
function resetForm(e) {
  if (e) e.preventDefault();
  audioFileInput.value = '';
  fileInfo.classList.add('d-none');
  dropZone.classList.remove('d-none');
  analyzeBtn.disabled = true;
  document.getElementById('resultCard').classList.add('d-none');
  document.getElementById('loadingCard').classList.add('d-none');
  fileName.textContent = '';
  fileDetails.textContent = '';
}