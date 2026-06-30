/* ════════════════════════════════════════════════════
       PAGE NAVIGATION
    ════════════════════════════════════════════════════ */
    function showPage(name) {
      console.log("Page selected:", name);

    // Hide all sections
    document.querySelectorAll('.page-section').forEach(p =>
        p.classList.remove('active')
    );

    document.getElementById('page-' + name).classList.add('active');

    const subtitles = {
        dashboard: 'Dashboard',
        patients: 'Patients',
        live: 'Live Camera',
        upload: 'Upload Analysis',
        sessions: 'Session History'
    };

    const subtitle = subtitles[name] || '';

    document.getElementById('page-subtitle').textContent = subtitle;
    document.getElementById('breadcrumb-text').textContent = subtitle;

    // Highlight sidebar item
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
    });

    const activeItem = document.getElementById(`nav-${name}`);

    if (activeItem) {
        activeItem.classList.add('active');
    }

    if (name === 'sessions') {
        loadSessions();
    }
}
    /* ════════════════════════════════════════════════════
       HERO CANVAS ANIMATION
    ════════════════════════════════════════════════════ */
    const canvas = document.getElementById('hero-canvas');
    const ctx = canvas.getContext('2d');
    let t = 0;

    function drawHero() {
      const w = canvas.width, h = canvas.height;

      // Background
      ctx.fillStyle = 'rgba(5,15,35,0.95)';
      ctx.fillRect(0, 0, w, h);

      // Scanlines effect
      for (let y = 0; y < h; y += 3) {
        ctx.fillStyle = 'rgba(0,0,0,0.04)';
        ctx.fillRect(0, y, w, 1.5);
      }

      const cx = w / 2, cy = h / 2 + 10, s = Math.min(w, h) / 310;
      const sw = Math.sin(t * 0.022) * 5 * s, bob = Math.sin(t * 0.038) * 2 * s;
      const J = {
        head: [cx + sw, cy - 92 * s + bob], neck: [cx + sw, cy - 68 * s + bob],
        ls: [cx - 38 * s + sw, cy - 50 * s + bob], rs: [cx + 38 * s + sw, cy - 50 * s + bob],
        le: [cx - 55 * s + sw, cy - 12 * s + bob], re: [cx + 55 * s + sw, cy - 12 * s + bob],
        lw: [cx - 60 * s + sw, cy + 24 * s + bob], rw: [cx + 60 * s + sw, cy + 24 * s + bob],
        lh: [cx - 18 * s + sw, cy + 26 * s], rh: [cx + 18 * s + sw, cy + 26 * s],
        lk: [cx - 20 * s + sw * .4, cy + 74 * s], rk: [cx + 20 * s + sw * .4, cy + 74 * s],
        la: [cx - 20 * s + sw * .15, cy + 120 * s], ra: [cx + 20 * s + sw * .15, cy + 120 * s]
      };

      // Bones
      ctx.shadowBlur = 8; ctx.shadowColor = 'rgba(56,189,248,.55)';
      ctx.strokeStyle = 'rgba(56,189,248,.7)'; ctx.lineWidth = 1.8 * s; ctx.lineCap = 'round';
      [['head', 'neck'], ['neck', 'ls'], ['neck', 'rs'], ['ls', 'le'], ['le', 'lw'],
      ['rs', 're'], ['re', 'rw'], ['ls', 'lh'], ['rs', 'rh'], ['lh', 'rh'],
      ['lh', 'lk'], ['lk', 'la'], ['rh', 'rk'], ['rk', 'ra']].forEach(([a, b]) => {
        ctx.beginPath(); ctx.moveTo(...J[a]); ctx.lineTo(...J[b]); ctx.stroke();
      });

      // Joints
      ctx.shadowBlur = 12; ctx.shadowColor = 'rgba(52,211,153,.85)'; ctx.fillStyle = '#34d399';
      Object.values(J).forEach(([x, y]) => { ctx.beginPath(); ctx.arc(x, y, 3.5 * s, 0, Math.PI * 2); ctx.fill(); });
      ctx.shadowBlur = 0;

      // Update HUD
      const knee = (172 + Math.sin(t * 0.055) * 10).toFixed(1);
      const spine = (163 + Math.sin(t * 0.038) * 14).toFixed(1);
      const ok = parseFloat(knee) > 160 && parseFloat(spine) > 150;
      document.getElementById('h-knee').textContent = knee + '°';
      document.getElementById('h-spine').textContent = spine + '°';
      const hs = document.getElementById('h-status');
      hs.textContent = ok ? 'Good' : 'Adjust'; hs.style.color = ok ? '#4ade80' : '#fca5a5';
      t++;
      requestAnimationFrame(drawHero);
    }
    drawHero();

    /* ════════════════════════════════════════════════════
       CHARTS (Chart.js · placeholder demo data)
    ════════════════════════════════════════════════════ */
    function initCharts() {
      Chart.defaults.font.family = "'JetBrains Mono', monospace";
      Chart.defaults.color = '#94a3b8';

      const gridColor = 'rgba(226,232,240,0.6)';

      // 1. Posture score trend line chart
      new Chart(document.getElementById('chart-trend'), {
        type: 'line',
        data: {
          labels: ['S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7'],
          datasets: [{
            label: 'Good posture %',
            data: [72, 68, 75, 80, 77, 85, 88],
            borderColor: '#0d9488',
            backgroundColor: 'rgba(13,148,136,.08)',
            fill: true,
            tension: 0.4,
            pointBackgroundColor: '#0d9488',
            pointRadius: 4,
            pointHoverRadius: 6,
          }]
        },
        options: {
          responsive: true, maintainAspectRatio: false,
          plugins: { legend: { display: false } },
          scales: {
            y: {
              min: 0, max: 100, grid: { color: gridColor },
              ticks: { callback: v => v + '%', font: { size: 10 } }
            },
            x: { grid: { display: false }, ticks: { font: { size: 10 } } }
          }
        }
      });

      // 2. Exercise distribution doughnut
      new Chart(document.getElementById('chart-exercise'), {
        type: 'doughnut',
        data: {
          labels: ['Standing', 'Squat', 'Lunge', 'Shoulder', 'Bridge', 'Warrior'],
          datasets: [{
            data: [34, 22, 15, 12, 10, 7],
            backgroundColor: ['#1a56db', '#0d9488', '#d97706', '#7c3aed', '#dc2626', '#16a34a'],
            borderWidth: 0,
            hoverOffset: 5,
          }]
        },
        options: {
          responsive: true, maintainAspectRatio: false,
          plugins: {
            legend: { position: 'right', labels: { font: { size: 10 }, padding: 12, boxWidth: 10, boxHeight: 10 } }
          },
          cutout: '65%',
        }
      });

      // 3. Daily sessions bar
      new Chart(document.getElementById('chart-daily'), {
        type: 'bar',
        data: {
          labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
          datasets: [{
            label: 'Sessions',
            data: [4, 7, 5, 9, 6, 3, 2],
            backgroundColor: 'rgba(26,86,219,.75)',
            borderRadius: 5,
            borderSkipped: false,
          }]
        },
        options: {
          responsive: true, maintainAspectRatio: false,
          plugins: { legend: { display: false } },
          scales: {
            y: { grid: { color: gridColor }, ticks: { font: { size: 10 }, stepSize: 2 } },
            x: { grid: { display: false }, ticks: { font: { size: 10 } } }
          }
        }
      });

      // 4. Good vs bad ratio pie
      new Chart(document.getElementById('chart-ratio'), {
        type: 'pie',
        data: {
          labels: ['Good posture', 'Needs correction'],
          datasets: [{
            data: [68, 32],
            backgroundColor: ['#0d9488', '#dc2626'],
            borderWidth: 0,
            hoverOffset: 5,
          }]
        },
        options: {
          responsive: true, maintainAspectRatio: false,
          plugins: {
            legend: { position: 'bottom', labels: { font: { size: 10 }, padding: 14, boxWidth: 10, boxHeight: 10 } }
          }
        }
      });
    }
    // Init charts after DOM ready
    window.addEventListener('DOMContentLoaded', initCharts);

    /* ════════════════════════════════════════════════════
       PDF REPORT BUTTON (handler left empty for backend)
    ════════════════════════════════════════════════════ */
    function generatePDFReport() {
      // TODO: implement PDF generation endpoint call
      alert('PDF report generation — connect to your FastAPI /report/pdf endpoint.');
    }

    /* ════════════════════════════════════════════════════
       LIVE WEBSOCKET CAMERA
    ════════════════════════════════════════════════════ */
    let ws = null;
    let fpsTimer = null;
    let frameCount = 0;

    function startLive() {
      const pill = document.getElementById('live-pill');
      pill.textContent = 'Connecting…'; pill.className = 'pill pill-blue';

      // Update cam KPI
      document.getElementById('cam-kpi').textContent = 'Live';
      document.getElementById('cam-trend').textContent = 'Active';
      document.getElementById('cam-trend').className = 'stat-trend up';
      document.getElementById('cam-status-val').textContent = 'Connecting…';

      ws = new WebSocket('ws://localhost:8000/ws/live');

      ws.onopen = () => {
        pill.innerHTML = '<span style="color:#22c55e;font-size:8px">●</span> Live';
        pill.className = 'pill pill-teal';
        document.getElementById('live-feed-wrap').style.display = 'block';
        document.getElementById('camera-placeholder').style.display = 'none';
        document.getElementById('live-metrics-panel').style.display = 'block';
        document.getElementById('live-nav-badge').textContent = 'live';
        document.getElementById('live-nav-badge').className = 'nav-badge live';
        document.getElementById('cam-status-val').textContent = 'Connected';
        document.getElementById('cam-track-val').textContent = 'Active';

        // FPS counter
        fpsTimer = setInterval(() => {
          document.getElementById('cam-fps-val').textContent = frameCount + ' fps';
          frameCount = 0;
        }, 1000);
      };

      ws.onmessage = (e) => {
        frameCount++;
        const data = JSON.parse(e.data);
        if (data.error) { pill.textContent = '✗ ' + data.error; pill.className = 'pill pill-red'; return; }
        if (data.image) document.getElementById('live-feed-img').src = data.image;
        if (data.angles && Object.keys(data.angles).length) {
          const a = data.angles;
          const exercise = data.analysis.exercise || "standing";

let leftClass = "good";
let rightClass = "good";

if (exercise === "warrior") {

    const frontIsLeft = a.left_knee < a.right_knee;

    if (frontIsLeft) {

        leftClass =
            (a.left_knee >= 80 && a.left_knee <= 110)
            ? "good" : "bad";

        rightClass =
            (a.right_knee >= 170)
            ? "good" : "bad";

    } else {

        rightClass =
            (a.right_knee >= 80 && a.right_knee <= 110)
            ? "good" : "bad";

        leftClass =
            (a.left_knee >= 170)
            ? "good" : "bad";

    }

}
else {

    leftClass =
        (a.left_knee >= 160)
        ? "good"
        : "bad";

    rightClass =
        (a.right_knee >= 160)
        ? "good"
        : "bad";
}

setMetric("lm-lknee", a.left_knee, leftClass);
setMetric("lm-rknee", a.right_knee, rightClass);

setMetric(
    "lm-spine",
    a.spine,
    a.spine >= 170 ? "good" : "warn"
);

setMetric(
    "lm-shoulder",
    a.shoulder,
    a.shoulder >= 170 ? "good" : "warn"
);
          document.getElementById('cam-conf-val').textContent = '97%';
        }
        if (data.analysis) {

          const analysis = data.analysis;

          const ok = analysis.status === "Good";

          const pill2 = document.getElementById("live-status-pill");
          const txt = document.getElementById("live-status-txt");

          pill2.className = "status-pill " + (ok ? "good" : "bad");
          pill2.querySelector("span").textContent = ok ? "✅" : "⚠️";

          txt.textContent =
            `${analysis.status} • Score ${analysis.score}/100 • ${analysis.severity} Risk • Confidence ${analysis.confidence}%`;

        }
      };

      ws.onerror = () => { pill.textContent = '✗ Connection failed'; pill.className = 'pill pill-red'; };

      ws.onclose = () => {
        pill.textContent = 'Stopped'; pill.className = 'pill pill-idle';
        document.getElementById('live-feed-wrap').style.display = 'none';
        document.getElementById('camera-placeholder').style.display = 'block';
        document.getElementById('live-nav-badge').textContent = 'off';
        document.getElementById('live-nav-badge').className = 'nav-badge';
        document.getElementById('cam-kpi').textContent = 'Off';
        document.getElementById('cam-status-val').textContent = 'Disconnected';
        document.getElementById('cam-track-val').textContent = '—';
        document.getElementById('cam-conf-val').textContent = '—';
        document.getElementById('cam-fps-val').textContent = '—';
        if (fpsTimer) clearInterval(fpsTimer);
      };
    }

    function stopLive() {
      if (ws) { ws.close(); ws = null; }
      ['lm-lknee', 'lm-rknee', 'lm-spine', 'lm-shoulder'].forEach(id => {
        const el = document.getElementById(id);
        if (el) { el.innerHTML = '--<span class="metric-unit">°</span>'; el.className = 'metric-num idle'; }
      });
    }

    function setMetric(id, val, cls) {
      const el = document.getElementById(id);
      if (!el) return;
      if (val == null || isNaN(val)) {
        el.innerHTML = '<span style="font-size:11px;color:var(--muted)">Occluded</span>';
        el.className = 'metric-num idle';
        return;
      }
      el.innerHTML = parseFloat(val).toFixed(1) + '<span class="metric-unit">°</span>';
      el.className = 'metric-num ' + cls;
    }

    /* ════════════════════════════════════════════════════
       DRAG & DROP UPLOAD
    ════════════════════════════════════════════════════ */
    function handleDragOver(e) {
      e.preventDefault();
      document.getElementById('drop-zone').classList.add('dragover');
    }
    function handleDragLeave() {
      document.getElementById('drop-zone').classList.remove('dragover');
    }
    function handleDrop(e) {
      e.preventDefault();
      document.getElementById('drop-zone').classList.remove('dragover');
      const f = e.dataTransfer.files[0];
      if (f) processFile(f);
    }
    function handleFile(e) {
      const f = e.target.files[0];
      if (f) processFile(f);
    }

    function processFile(file) {
      const cont = document.getElementById('preview-container');
      cont.innerHTML = '';
      if (file.type.startsWith('image')) {
        const img = document.createElement('img');
        img.src = URL.createObjectURL(file);
        img.style.cssText = 'width:100%;height:auto;display:block';
        cont.appendChild(img);
      } else {
        const vid = document.createElement('video');
        vid.src = URL.createObjectURL(file);
        vid.controls = true;
        vid.style.cssText = 'width:100%;max-height:360px;display:block';
        cont.appendChild(vid);
      }
      document.getElementById('file-preview').style.display = 'block';
      document.getElementById('upload-results').style.display = 'none';
      // Animate progress bar
      const bar = document.getElementById('upload-progress-bar');
      const fill = document.getElementById('upload-progress-fill');
      bar.style.display = 'block';
      fill.style.width = '0%';
      setTimeout(() => { fill.style.width = '100%'; setTimeout(() => { bar.style.display = 'none'; }, 500); }, 100);
      window._currentFile = file;
    }

    /* ════════════════════════════════════════════════════
       ANALYSE FILE
    ════════════════════════════════════════════════════ */
    let aiCount = 0;

    async function analyseFile() {
      const file = window._currentFile || document.getElementById('file-in').files[0];
      if (!file) return;

      const pill = document.getElementById('upload-pill');
      const btn = document.getElementById('analyse-btn');
      pill.innerHTML = '<span class="spinner"></span> Analysing…';
      pill.className = 'pill pill-blue';
      btn.disabled = true;

      // Show AI box loading
      document.getElementById('upload-results').style.display = 'block';
      const aiTxt = document.getElementById('ai-feedback-text');
      aiTxt.className = 'ai-feedback-text loading';
      aiTxt.innerHTML = 'Running AI clinical assessment<span class="ai-typing"></span>';

      const formData = new FormData();

      formData.append("file", file);

      formData.append(
          "patient_name",
          document.getElementById("patient-name").value
      );

      formData.append(
          "patient_id",
          document.getElementById("patient-id").value
      );

      formData.append(
          "age",
          document.getElementById("patient-age").value
      );

      formData.append(
          "gender",
          document.getElementById("patient-gender").value
      );

      formData.append(
          "session_number",
          document.getElementById("session-number").value
      );
      const exercise = document.getElementById('exercise-select').value;
      const endpoint = `${file.type.startsWith('video') ? '/analyse/video' : '/analyse/image'}?exercise=${exercise}`;

      try {
        const res = await fetch(endpoint, { method: 'POST', body: formData });
        if (!res.ok) { const e = await res.json(); throw new Error(e.error || 'Server error'); }
        const data = await res.json();

        // Angles
        // ---------------- Upload Metrics ----------------

if (data.angles) {

    const a = data.angles;
    const exercise = data.exercise || "standing";

    let leftClass = "good";
    let rightClass = "good";

    if (exercise === "warrior") {

        // Determine front & back leg
        const frontIsLeft = a.left_knee < a.right_knee;

        if (frontIsLeft) {

            leftClass =
                (a.left_knee >= 80 && a.left_knee <= 110)
                ? "good" : "bad";

            rightClass =
                (a.right_knee >= 170)
                ? "good" : "bad";

        } else {

            rightClass =
                (a.right_knee >= 80 && a.right_knee <= 110)
                ? "good" : "bad";

            leftClass =
                (a.left_knee >= 170)
                ? "good" : "bad";

        }

    }
    else {

        leftClass =
            (a.left_knee >= 160)
            ? "good"
            : "bad";

        rightClass =
            (a.right_knee >= 160)
            ? "good"
            : "bad";
    }

    setMetric("um-lknee", a.left_knee, leftClass);
    setMetric("um-rknee", a.right_knee, rightClass);

    setMetric(
        "um-spine",
        a.spine,
        a.spine >= 170 ? "good" : "warn"
    );

    setMetric(
        "um-shoulder",
        a.shoulder,
        a.shoulder >= 170 ? "good" : "warn"
    );
}
        if (data.analysis) {

          const score = document.getElementById("score-card");
          const confidence = document.getElementById("confidence-card");
          const severity = document.getElementById("severity-card");
          const status = document.getElementById("status-card");

          if (score)
              score.textContent = data.analysis.score + "/100";

          if (confidence)
              confidence.textContent = data.analysis.confidence + "%";

          if (severity)
              severity.textContent = data.analysis.severity;

          if (status)
              status.textContent = data.analysis.status;

          // Reset classes
          score.className = "metric-num";
          confidence.className = "metric-num";
          severity.className = "metric-num";
          status.className = "metric-num";

          // Score color
          if (data.analysis.score >= 90) {
            score.classList.add("good");
          } else if (data.analysis.score >= 75) {
            score.classList.add("warn");
          } else {
            score.classList.add("bad");
          }

          // Status color
          if (data.analysis.status === "Good") {
            status.classList.add("good");
          } else {
            status.classList.add("bad");
          }

          // Severity color
          if (data.analysis.severity === "Low") {
            severity.classList.add("good");
          } else if (data.analysis.severity === "Moderate") {
            severity.classList.add("warn");
          } else {
            severity.classList.add("bad");
          }

          // Confidence color
          confidence.classList.add("good");
        }

        // Annotated image/video
        if (data.image) {
          const cont = document.getElementById('preview-container');
          cont.innerHTML = '';
          const img = document.createElement('img');
          img.src = data.image; img.className = 'result-image';
          cont.appendChild(img);
        }
        if (data.video_url) {
          const cont = document.getElementById('preview-container');
          cont.innerHTML = '';
          const vid = document.createElement('video');
          vid.src = data.video_url + '?t=' + Date.now();
          vid.controls = true;
          vid.style.cssText = 'width:100%;height:auto;border-radius:var(--radius-sm);display:block';
          cont.appendChild(vid);
        }

        // Status pill
        const analysis = data.analysis;

        const ok = analysis.status === "Good";

        const sp = document.getElementById("upload-status-pill");

        sp.className = "status-pill " + (ok ? "good" : "bad");

        sp.querySelector("span").textContent = ok ? "✅" : "⚠️";

        document.getElementById("upload-status-txt").textContent =
          `${analysis.status} • Score ${analysis.score}/100 • ${analysis.severity} Risk • Confidence ${analysis.confidence}%`;

        // Issues
        const issues = data.analysis?.issues || [];
        const issBox = document.getElementById('upload-issues-box');
        if (!ok && issues.length) {
          issBox.style.display = 'flex';
          document.getElementById('upload-issues-txt').innerHTML = '<strong>Clinical note:</strong> ' + issues.join(' · ') + '. Advise patient to correct before continuing.';
        } else {
          issBox.style.display = 'none';
        }

        // AI Feedback
        // AI Feedback
        if (data.ai_feedback) {

    aiTxt.className = "ai-feedback-text";

    aiTxt.innerHTML = data.ai_feedback
        .replace(/\n/g, "<br>")
        .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>");

} else {

    aiTxt.className = "ai-feedback-text loading";

    aiTxt.innerHTML =
        "<strong>AI feedback unavailable.</strong><br>Please check your GROQ_API_KEY configuration.";

}

        document.getElementById('upload-results').scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        pill.textContent = '✓ Complete'; pill.className = 'pill pill-teal';

      } catch (err) {
        pill.textContent = '✗ Failed'; pill.className = 'pill pill-red';
        aiTxt.className = 'ai-feedback-text loading';
        aiTxt.textContent = 'Error: ' + err.message + ' — make sure uvicorn api:app --reload is running on port 8000.';
      } finally {
        btn.disabled = false;
      }
    }

    function resetFile() {
      document.getElementById('file-in').value = '';
      document.getElementById('file-preview').style.display = 'none';
      document.getElementById('upload-results').style.display = 'none';
      document.getElementById('preview-container').innerHTML = '';
      document.getElementById('upload-pill').textContent = 'File loaded';
      document.getElementById('upload-pill').className = 'pill pill-teal';
      window._currentFile = null;
    }

    /* ════════════════════════════════════════════════════
       SESSION HISTORY
    ════════════════════════════════════════════════════ */
    let _allSessions = [];
    let _currentPage = 1;
    const PAGE_SIZE = 10;
    let _sortAsc = false;

    async function loadSessions() {
      const cont = document.getElementById('sessions-container');
      cont.innerHTML = '<div class="empty-state"><span class="empty-icon" style="animation:spin 1s linear infinite;display:inline-block">⏳</span><p>Loading sessions…</p></div>';
      try {
        const res = await fetch('/sessions');
        if (!res.ok) throw new Error('Could not fetch sessions');
        _allSessions = await res.json();
        _currentPage = 1;
        renderSessions();
      } catch (e) {
        cont.innerHTML = `<div class="empty-state"><span class="empty-icon">⚠️</span><p>${e.message}</p><p class="empty-state-sub">Make sure the FastAPI server is running · uvicorn api:app --reload</p></div>`;
        document.getElementById('session-count').textContent = 'Error';
      }
    }

    function filterSessions() {
      _currentPage = 1;
      renderSessions();
    }

    function sortSessions() {
      _sortAsc = !_sortAsc;
      _allSessions.sort((a, b) => _sortAsc ? a.id - b.id : b.id - a.id);
      renderSessions();
    }

    function renderSessions() {
      const query = (document.getElementById('session-search').value || '').toLowerCase();
      let filtered = _allSessions.filter(r =>
        !query ||
        (r.exercise || '').toLowerCase().includes(query) ||
        (r.status || '').toLowerCase().includes(query) ||
        ((r.issues || []).join(' ')).toLowerCase().includes(query)
      );

      document.getElementById('session-count').textContent = filtered.length + ' sessions';
      const cont = document.getElementById('sessions-container');

      if (!filtered.length) {
        cont.innerHTML = '<div class="empty-state"><span class="empty-icon">🗂</span><p>No sessions found</p><p class="empty-state-sub">Try adjusting your search query</p></div>';
        document.getElementById('pagination-bar').style.display = 'none';
        return;
      }

      const totalPages = Math.ceil(filtered.length / PAGE_SIZE);
      const start = (_currentPage - 1) * PAGE_SIZE;
      const page = filtered.slice(start, start + PAGE_SIZE);

      cont.innerHTML = `<div class="table-wrap">
    <table class="sessions-table">
      <thead><tr>
        <th onclick="sortSessions()">ID <span class="sort-icon">${_sortAsc ? '↑' : '↓'}</span></th>
        <th>Timestamp</th>
        <th>Exercise</th>
        <th>Status</th>
        <th>Issues</th>
        <th>Knee L/R</th>
        <th>Spine</th>
      </tr></thead>
      <tbody>
        ${page.map(r => {
        const a = r.angles || {};
        const ok = r.status === 'Good';
        const ts = new Date(r.timestamp).toLocaleString('en-IN', { dateStyle: 'medium', timeStyle: 'short' });
        return `<tr>
            <td style="font-family:var(--mono);color:var(--muted)">#${r.id}</td>
            <td style="font-family:var(--mono);font-size:11px;white-space:nowrap">${ts}</td>
            <td><span class="pill pill-blue">${r.exercise || '—'}</span></td>
            <td><span class="session-status ${ok ? 'good' : 'bad'}">${ok ? '✅ Good' : '⚠️ Needs fix'}</span></td>
            <td><div class="session-issues">${(r.issues || []).join('<br>') || '—'}</div></td>
            <td style="font-family:var(--mono);font-size:11px">
              ${a.left_knee != null ? parseFloat(a.left_knee).toFixed(1) + '°' : '—'} /
              ${a.right_knee != null ? parseFloat(a.right_knee).toFixed(1) + '°' : '—'}
            </td>
            <td style="font-family:var(--mono);font-size:11px">
              ${a.spine != null ? parseFloat(a.spine).toFixed(1) + '°' : '—'}
            </td>
          </tr>`;
      }).join('')}
      </tbody>
    </table></div>`;

      // Pagination
      const pgBar = document.getElementById('pagination-bar');
      if (totalPages > 1) {
        pgBar.style.display = 'flex';
        document.getElementById('pg-info').textContent = `Showing ${start + 1}–${Math.min(start + PAGE_SIZE, filtered.length)} of ${filtered.length}`;
        [1, 2, 3].forEach((n, i) => {
          const btn = document.getElementById('pg-' + (i + 1));
          if (btn) {
            btn.textContent = n;
            btn.className = 'pg-btn' + (n === _currentPage ? ' active' : '');
            btn.style.display = n <= totalPages ? 'flex' : 'none';
          }
        });
      } else {
        pgBar.style.display = 'none';
      }
    }

    function changePage(dir) {
      const query = (document.getElementById('session-search').value || '').toLowerCase();
      const filtered = _allSessions.filter(r =>
        !query ||
        (r.exercise || '').toLowerCase().includes(query) ||f
        (r.status || '').toLowerCase().includes(query)
      );
      const totalPages = Math.ceil(filtered.length / PAGE_SIZE);
      _currentPage = Math.max(1, Math.min(totalPages, _currentPage + dir));
      renderSessions();
    }