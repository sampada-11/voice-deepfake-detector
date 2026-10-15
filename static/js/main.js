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

async function analyzeTextMessage() {
  const textInput = document.getElementById('messageText').value.trim();
  if (!textInput) {
    showError('Please enter a message to analyze.');
    return;
  }

  // Show loading state
  document.getElementById('loadingCard').classList.remove('d-none');
  document.getElementById('resultCard').classList.add('d-none');
  document.getElementById('loadingText').textContent = 'Analyzing message for scam patterns...';
  
  const analyzeBtn = document.getElementById('analyzeTextBtn');
  analyzeBtn.disabled = true;
  analyzeBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Analyzing...';

  try {
    const response = await fetch('/analyze_text', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ text: textInput })
    });

    const data = await response.json();

    // Hide loading
    document.getElementById('loadingCard').classList.add('d-none');
    document.getElementById('loadingText').textContent = 'Extracting acoustic features...';

    if (data.error) {
      showError(data.error);
      return;
    }

    // Set a flag to let showResult know this is a text analysis result
    data.isTextAnalysis = true;
    data.originalText = textInput;
    showResult(data);

  } catch (err) {
    document.getElementById('loadingCard').classList.add('d-none');
    showError('Connection error. The backend is unreachable.');
  } finally {
    analyzeBtn.disabled = false;
    analyzeBtn.innerHTML = '<i class="fas fa-search me-2"></i>Analyze Message';
  }
}

async function analyzeLink() {
  const urlInput = document.getElementById('linkUrl').value.trim();
  if (!urlInput) {
    showError('Please enter a URL to analyze.');
    return;
  }

  // Show loading state
  document.getElementById('loadingCard').classList.remove('d-none');
  document.getElementById('resultCard').classList.add('d-none');
  document.getElementById('loadingText').textContent = 'Analyzing link for phishing and typosquatting...';
  
  const analyzeBtn = document.getElementById('analyzeLinkBtn');
  analyzeBtn.disabled = true;
  analyzeBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Analyzing...';

  try {
    const response = await fetch('/analyze_link', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ url: urlInput })
    });

    const data = await response.json();

    // Hide loading
    document.getElementById('loadingCard').classList.add('d-none');
    document.getElementById('loadingText').textContent = 'Extracting acoustic features...';

    if (data.error) {
      showError(data.error);
      return;
    }

    data.isLinkAnalysis = true;
    data.originalUrl = urlInput;
    showResult(data);

  } catch (err) {
    document.getElementById('loadingCard').classList.add('d-none');
    showError('Connection error. The backend is unreachable.');
  } finally {
    analyzeBtn.disabled = false;
    analyzeBtn.innerHTML = '<i class="fas fa-search me-2"></i>Analyze Link';
  }
}

// ── Show Result ───────────────────────────────────────────────
function showResult(data) {
  let verdictColor, verdictLabel, verdictIcon, bgClass;
  
  if (data.verdict === 'Red') {
    verdictColor = 'var(--vg-red, #ff4c4c)';
    verdictLabel = 'STOP: SCAM LIKELY';
    verdictIcon = 'fa-hand-paper'; // Octagon/hand
    bgClass = 'result-fake'; // Assuming existing css
  } else if (data.verdict === 'Amber') {
    verdictColor = 'var(--vg-amber, #ffc107)';
    verdictLabel = 'CAREFUL';
    verdictIcon = 'fa-exclamation-triangle';
    bgClass = 'bg-warning text-dark bg-opacity-25 border border-warning';
  } else {
    verdictColor = 'var(--vg-green, #00e676)';
    verdictLabel = 'SAFE';
    verdictIcon = 'fa-check-circle';
    bgClass = 'result-real';
  }

  const tacticsHtml = data.tactics && data.tactics.length > 0 
    ? `<div class="mt-2 text-warning"><small><i class="fas fa-tag"></i> Detected tactics: ${data.tactics.join(', ')}</small></div>` 
    : '';

  const filenameHtml = data.filename ? `
      <p class="text-muted small mb-4">
        <i class="fas fa-file-audio me-2 opacity-50"></i>${data.filename}
      </p>
  ` : '';

  let detailsHtml = '';
  if (data.isLinkAnalysis) {
      detailsHtml = `
      <div class="row justify-content-center mb-4">
        <div class="col-md-10 text-start">
          <div class="bg-dark bg-opacity-50 p-3 rounded border border-secondary border-opacity-25">
              <h6 class="text-white-50 mb-1">Target Domain:</h6>
              <div class="fst-italic text-light" style="font-size: 0.9rem;">
                <i class="fas fa-globe me-2"></i>${data.domain || data.originalUrl}
              </div>
              ${tacticsHtml}
          </div>
        </div>
      </div>
    `;
  } else if (data.isTextAnalysis) {
      detailsHtml = `
      <div class="row justify-content-center mb-4">
        <div class="col-md-10 text-start">
          <div class="bg-dark bg-opacity-50 p-3 rounded border border-secondary border-opacity-25">
              <h6 class="text-white-50 mb-1">Original Message:</h6>
              <div class="fst-italic text-light" style="font-size: 0.9rem;">
                "${data.originalText}"
              </div>
              ${tacticsHtml}
          </div>
        </div>
      </div>
    `;
  } else {
      detailsHtml = `
      <div class="row justify-content-center mb-4">
        <div class="col-md-10 text-start">
          <div class="bg-dark bg-opacity-50 p-3 rounded border border-secondary border-opacity-25">
              <h6 class="text-white-50 mb-2">Voice Deepfake Score: <span class="text-white">${data.confidence}% ${data.result.toUpperCase()}</span></h6>
              <h6 class="text-white-50 mb-1">Transcript (ASR):</h6>
              <div class="fst-italic text-light" style="font-size: 0.9rem;">
                "${data.transcript || 'No speech detected.'}"
              </div>
              ${tacticsHtml}
          </div>
        </div>
      </div>
    `;
  }


  document.getElementById('resultBody').innerHTML = `
    <div class="p-4 rounded ${bgClass} text-center">
      <div class="result-icon mb-3">
        <i class="fas ${verdictIcon}" style="font-size: 4rem; color: ${verdictColor};"></i>
      </div>
      <h2 class="fw-bold mb-2" style="color: ${verdictColor}; letter-spacing: -0.02em;">
        ${verdictLabel}
      </h2>
      <h4 class="fw-bold text-white mb-4">${data.reason}</h4>
      
      ${filenameHtml}
      ${detailsHtml}


      <div class="mt-4 d-flex justify-content-center flex-wrap gap-3">
        ${data.verdict === 'Red' ? '<button class="btn btn-danger btn-lg px-4 fw-bold" style="background-color: #dc3545;"><i class="fas fa-phone-slash me-2"></i>HANG UP</button> <button class="btn btn-warning btn-lg px-4 fw-bold text-dark"><i class="fas fa-user-friends me-2"></i>CALL MY SON</button>' : ''}
        ${data.verdict === 'Amber' ? '<button class="btn btn-warning btn-lg px-4 fw-bold text-dark"><i class="fas fa-question-circle me-2"></i>Ask Family?</button>' : ''}
      </div>

      <div class="mt-5 d-flex justify-content-center gap-3">
        <button onclick="resetForm(event)" class="btn btn-outline-light">
          <i class="fas fa-undo me-2"></i>Check Another
        </button>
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