<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>SIPA STUDY: ChemQuest Dinamis</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    * { box-sizing: border-box; user-select: none; -webkit-tap-highlight-color: transparent; }
    input, textarea, select { user-select: text; }
    body {
      font-family: 'Plus Jakarta Sans', sans-serif;
      background: radial-gradient(circle at top left, #1e293b 0%, #0f172a 55%, #020617 100%);
      color: #f8fafc;
      min-height: 100vh;
      margin: 0;
      overflow-x: hidden;
    }
    h1, h2, h3, .font-display { font-family: 'Fredoka', sans-serif; }
    .bg-orb {
      position: fixed; border-radius: 50%; filter: blur(90px); opacity: 0.16; pointer-events: none; z-index: 0;
    }
    .btn-arcade {
      transition: transform 0.1s ease, box-shadow 0.1s ease, filter 0.15s ease;
      box-shadow: 0 5px 0 rgba(0,0,0,0.4), 0 8px 16px rgba(0,0,0,0.28);
    }
    .btn-arcade:hover:not(:disabled) { filter: brightness(1.08); }
    .btn-arcade:active:not(:disabled) {
      transform: translateY(3px);
      box-shadow: 0 2px 0 rgba(0,0,0,0.4), 0 4px 10px rgba(0,0,0,0.25);
    }
    .game-card {
      background: rgba(30, 41, 59, 0.78);
      backdrop-filter: blur(12px);
      border: 1.5px solid rgba(148, 163, 184, 0.22);
      transition: all 0.25s cubic-bezier(0.34, 1.56, 0.64, 1);
    }
    .game-card:hover {
      transform: translateY(-6px);
      border-color: rgba(56, 189, 248, 0.8);
      box-shadow: 0 18px 34px -10px rgba(56, 189, 248, 0.3);
    }
    /* 3D Flip Card for Memory Game */
    .mem-card { perspective: 900px; cursor: pointer; }
    .mem-inner {
      position: relative; width: 100%; height: 100%;
      transition: transform 0.45s cubic-bezier(0.34, 1.56, 0.64, 1);
      transform-style: preserve-3d;
    }
    .mem-card.flipped .mem-inner, .mem-card.matched .mem-inner { transform: rotateY(180deg); }
    .mem-face {
      position: absolute; inset: 0; backface-visibility: hidden;
      display: flex; align-items: center; justify-content: center; text-align: center;
      border-radius: 16px; padding: 8px;
    }
    .mem-back {
      background: linear-gradient(135deg, #4f46e5, #0ea5e9);
      border: 2px solid rgba(255,255,255,0.3);
    }
    .mem-front {
      background: #0f172a;
      border: 2px solid #38bdf8;
      transform: rotateY(180deg);
    }
    .mem-card.matched .mem-front {
      background: rgba(16, 185, 129, 0.22);
      border-color: #10b981;
    }
    @keyframes shake {
      0%, 100% { transform: translateX(0); }
      20% { transform: translateX(-6px); }
      40% { transform: translateX(6px); }
      60% { transform: translateX(-4px); }
      80% { transform: translateX(4px); }
    }
    .shake { animation: shake 0.35s ease; }
    @keyframes bubbleRise {
      0% { transform: translateY(0) scale(0.8); opacity: 0.9; }
      100% { transform: translateY(-70px) scale(1.2); opacity: 0; }
    }
    .bubble {
      position: absolute; border-radius: 50%; background: rgba(255,255,255,0.55);
      animation: bubbleRise 2.2s infinite ease-in;
    }
    canvas { display: block; width: 100%; height: 100%; }
  </style>
</head>
<body class="relative">
  <!-- Background Glow -->
  <div class="bg-orb w-96 h-96 bg-sky-500 -top-24 -left-24"></div>
  <div class="bg-orb w-96 h-96 bg-emerald-500 bottom-0 right-0"></div>
  <div class="bg-orb w-72 h-72 bg-fuchsia-500 top-1/2 left-1/3"></div>

  <!-- Top Navigation Bar -->
  <header class="sticky top-0 z-30 w-full px-3 sm:px-6 py-3 bg-slate-900/85 backdrop-blur-md border-b border-slate-700/70">
    <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-2.5">
      <div class="flex items-center gap-2.5 cursor-pointer" onclick="showView('lobby')">
        <span class="text-2xl sm:text-3xl">🧪</span>
        <div>
          <h1 class="text-base sm:text-xl font-bold leading-none bg-gradient-to-r from-sky-400 via-emerald-300 to-amber-300 bg-clip-text text-transparent">
            SIPA ChemQuest
          </h1>
          <p class="text-[10px] sm:text-xs text-slate-300 font-medium">Dinamis • Edukatif • Arcade</p>
        </div>
      </div>

      <!-- Nav Buttons -->
      <nav class="flex flex-wrap items-center gap-1.5 sm:gap-2">
        <button onclick="showView('lobby')" data-nav="lobby" class="nav-btn btn-arcade bg-sky-600 text-white px-3 py-1.5 rounded-xl text-xs font-bold">🎮 Lobby Game</button>
        <button onclick="showView('materi')" data-nav="materi" class="nav-btn btn-arcade bg-slate-800 border border-slate-600 text-slate-200 px-3 py-1.5 rounded-xl text-xs font-bold">📚 Materi Belajar</button>
        <button onclick="showView('cms')" data-nav="cms" class="nav-btn btn-arcade bg-slate-800 border border-slate-600 text-slate-200 px-3 py-1.5 rounded-xl text-xs font-bold">⚙️ Kelola Materi</button>
      </nav>

      <!-- Stats -->
      <div class="flex items-center gap-2">
        <div class="bg-emerald-500/15 border border-emerald-400/40 rounded-full px-2.5 py-1 text-xs font-bold text-emerald-300">⚡ <span id="stat-xp">0</span> XP</div>
        <div class="bg-amber-500/15 border border-amber-400/40 rounded-full px-2.5 py-1 text-xs font-bold text-amber-300">🪙 <span id="stat-coins">0</span></div>
        <button id="btn-sound" onclick="toggleSound()" class="btn-arcade bg-slate-800 border border-slate-600 w-8 h-8 rounded-xl flex items-center justify-center text-sm" title="Mute / Unmute">🔊</button>
      </div>
    </div>
  </header>

  <main class="relative z-10 max-w-7xl mx-auto px-3 sm:px-6 py-5 pb-16">

    <!-- ==================== 1. LOBBY GAME ==================== -->
    <section id="view-lobby" class="space-y-6">
      <div class="text-center py-2">
        <span class="inline-block bg-sky-500/15 border border-sky-400/40 text-sky-300 text-xs font-bold px-3 py-1 rounded-full mb-2">
          BANK DATA DINAMIS • <span id="lobby-count-mat">0</span> MATERI • <span id="lobby-count-q">0</span> SOAL
        </span>
        <h2 class="text-2xl sm:text-4xl font-bold text-white">
          Pilih <span class="text-transparent bg-clip-text bg-gradient-to-r from-sky-400 via-emerald-400 to-amber-400">Petualangan Kimia</span> Kamu!
        </h2>
        <p class="text-slate-300 text-xs sm:text-sm max-w-2xl mx-auto mt-1.5">
          Semua game otomatis mengambil soal, pasangan, dan penjelasan terbaru dari <b>Panel Kelola Materi</b>!
        </p>
      </div>

      <!-- Global Chapter Filter -->
      <div class="max-w-md mx-auto bg-slate-900/70 border border-slate-700 rounded-2xl p-2.5 flex items-center gap-2">
        <span class="text-xs font-bold text-slate-300 pl-2 whitespace-nowrap">Filter Materi:</span>
        <select id="global-filter" onchange="onFilterChange(this.value)" class="w-full bg-slate-800 border border-slate-600 text-white text-xs sm:text-sm font-semibold rounded-xl px-3 py-1.5 outline-none focus:border-sky-400"></select>
      </div>

      <!-- 5 Distinct Game Cards -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 sm:gap-5">
        <div class="game-card rounded-3xl p-5 flex flex-col justify-between cursor-pointer" onclick="openGame('dash')">
          <div>
            <div class="flex items-start justify-between mb-3">
              <div class="w-12 h-12 rounded-2xl bg-gradient-to-br from-sky-500 to-blue-600 flex items-center justify-center text-2xl shadow-lg">🏃</div>
              <span class="bg-sky-500/20 text-sky-300 text-[10px] font-bold px-2.5 py-1 rounded-full">GATE RUNNER</span>
            </div>
            <h3 class="text-xl font-bold text-white mb-1">Chem Dash: Gate Runner</h3>
            <p class="text-slate-300 text-xs sm:text-sm mb-4">Karakter berlari dan <b>berhenti di gerbang terkunci</b>—hanya bisa lanjut jika soal kimia dijawab benar!</p>
          </div>
          <button class="btn-arcade w-full bg-gradient-to-r from-sky-500 to-blue-600 text-white font-bold py-2.5 rounded-2xl text-sm">▶ Mainkan Dash</button>
        </div>

        <div class="game-card rounded-3xl p-5 flex flex-col justify-between cursor-pointer" onclick="openGame('alchemy')">
          <div>
            <div class="flex items-start justify-between mb-3">
              <div class="w-12 h-12 rounded-2xl bg-gradient-to-br from-emerald-500 to-teal-600 flex items-center justify-center text-2xl shadow-lg">⚗️</div>
              <span class="bg-emerald-500/20 text-emerald-300 text-[10px] font-bold px-2.5 py-1 rounded-full">LAB MIXING</span>
            </div>
            <h3 class="text-xl font-bold text-white mb-1">Alchemy Lab Match</h3>
            <p class="text-slate-300 text-xs sm:text-sm mb-4">Masukkan orb jawaban yang benar ke dalam kuali mendidih untuk memicu reaksi & combo multiplier x2/x3!</p>
          </div>
          <button class="btn-arcade w-full bg-gradient-to-r from-emerald-500 to-teal-600 text-white font-bold py-2.5 rounded-2xl text-sm">▶ Racik Ramuan</button>
        </div>

        <div class="game-card rounded-3xl p-5 flex flex-col justify-between cursor-pointer" onclick="openGame('snake')">
          <div>
            <div class="flex items-start justify-between mb-3">
              <div class="w-12 h-12 rounded-2xl bg-gradient-to-br from-lime-500 to-green-600 flex items-center justify-center text-2xl shadow-lg">🐍</div>
              <span class="bg-lime-500/20 text-lime-300 text-[10px] font-bold px-2.5 py-1 rounded-full">CLASSIC ARCADE</span>
            </div>
            <h3 class="text-xl font-bold text-white mb-1">Chem Snake</h3>
            <p class="text-slate-300 text-xs sm:text-sm mb-4">Ular klasik versi kimia! Makan orb berlabel A/B/C/D yang merupakan jawaban benar untuk tumbuh panjang.</p>
          </div>
          <button class="btn-arcade w-full bg-gradient-to-r from-lime-500 to-green-600 text-white font-bold py-2.5 rounded-2xl text-sm">▶ Main Snake</button>
        </div>

        <div class="game-card rounded-3xl p-5 flex flex-col justify-between cursor-pointer" onclick="openGame('memory')">
          <div>
            <div class="flex items-start justify-between mb-3">
              <div class="w-12 h-12 rounded-2xl bg-gradient-to-br from-fuchsia-500 to-purple-600 flex items-center justify-center text-2xl shadow-lg">🃏</div>
              <span class="bg-fuchsia-500/20 text-fuchsia-300 text-[10px] font-bold px-2.5 py-1 rounded-full">3D FLIP MATCH</span>
            </div>
            <h3 class="text-xl font-bold text-white mb-1">Chem Memory Flip</h3>
            <p class="text-slate-300 text-xs sm:text-sm mb-4">Buka kartu 3D dan cocokkan pasangan konsep kimia yang diambil dinamis dari database (termasuk pasangan buatanmu!).</p>
          </div>
          <button class="btn-arcade w-full bg-gradient-to-r from-fuchsia-500 to-purple-600 text-white font-bold py-2.5 rounded-2xl text-sm">▶ Buka Kartu</button>
        </div>

        <div class="game-card rounded-3xl p-5 flex flex-col justify-between cursor-pointer" onclick="openGame('shooter')">
          <div>
            <div class="flex items-start justify-between mb-3">
              <div class="w-12 h-12 rounded-2xl bg-gradient-to-br from-rose-500 to-orange-500 flex items-center justify-center text-2xl shadow-lg">🚀</div>
              <span class="bg-rose-500/20 text-rose-300 text-[10px] font-bold px-2.5 py-1 rounded-full">SPACE SHOOTER</span>
            </div>
            <h3 class="text-xl font-bold text-white mb-1">Astro-Chem Shooter</h3>
            <p class="text-slate-300 text-xs sm:text-sm mb-4">Kendalikan pesawat kimia & tembak asteroid berisi jawaban benar (A/B/C/D) sebelum jatuh ke bumi!</p>
          </div>
          <button class="btn-arcade w-full bg-gradient-to-r from-rose-500 to-orange-500 text-white font-bold py-2.5 rounded-2xl text-sm">▶ Tembak Asteroid</button>
        </div>
      </div>
    </section>

    <!-- ==================== 2. MATERI BELAJAR ==================== -->
    <section id="view-materi" class="hidden space-y-5">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 class="text-2xl sm:text-3xl font-bold text-white">📚 Materi Belajar Kimia</h2>
          <p class="text-xs sm:text-sm text-slate-300">Baca ringkasan & poin penting sebelum bermain. Materi baru dari CMS langsung muncul di sini!</p>
        </div>
        <button onclick="showView('cms')" class="btn-arcade bg-emerald-600 text-white px-4 py-2 rounded-xl text-xs font-bold">+ Tambah Materi Baru</button>
      </div>
      <div id="materi-grid" class="grid grid-cols-1 md:grid-cols-2 gap-4"></div>
    </section>

    <!-- ==================== 3. CMS: KELOLA MATERI & SOAL ==================== -->
    <section id="view-cms" class="hidden space-y-5">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 class="text-2xl sm:text-3xl font-bold text-white">⚙️ Panel Guru: Kelola Materi & Soal</h2>
          <p class="text-xs sm:text-sm text-slate-300">Tambah, hapus, import, atau export JSON. Semua game langsung diperbarui!</p>
        </div>
        <div class="flex flex-wrap gap-2">
          <button onclick="exportDataJSON()" class="btn-arcade bg-sky-600 text-white px-3 py-2 rounded-xl text-xs font-bold">📤 Export JSON</button>
          <label class="btn-arcade bg-amber-600 text-white px-3 py-2 rounded-xl text-xs font-bold cursor-pointer">
            📥 Import JSON
            <input type="file" accept=".json" class="hidden" onchange="importDataJSON(event)" />
          </label>
          <button onclick="resetToDefaultDB()" class="btn-arcade bg-rose-700 text-white px-3 py-2 rounded-xl text-xs font-bold">🔄 Reset Default</button>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
        <!-- Form Tambah Materi -->
        <div class="bg-slate-900/80 border border-slate-700 rounded-3xl p-5 space-y-3">
          <h3 class="text-lg font-bold text-sky-300">➕ Tambah Materi / Bab Baru</h3>
          <input id="cms-mat-title" type="text" placeholder="Judul Materi (misal: Bab 7: Asam & Basa)" class="w-full bg-slate-800 border border-slate-600 rounded-xl px-3 py-2 text-sm text-white outline-none focus:border-sky-400" />
          <textarea id="cms-mat-summary" rows="2" placeholder="Ringkasan singkat materi untuk siswa..." class="w-full bg-slate-800 border border-slate-600 rounded-xl px-3 py-2 text-sm text-white outline-none focus:border-sky-400"></textarea>
          <input id="cms-mat-facts" type="text" placeholder="Poin penting (pisahkan dengan titik koma ;)" class="w-full bg-slate-800 border border-slate-600 rounded-xl px-3 py-2 text-sm text-white outline-none focus:border-sky-400" />
          <button onclick="addMaterial()" class="btn-arcade w-full bg-sky-600 text-white font-bold py-2.5 rounded-xl text-sm">Simpan Materi</button>

          <hr class="border-slate-700 my-2" />
          <h4 class="text-sm font-bold text-slate-300">Daftar Materi Tersimpan (<span id="cms-mat-count">0</span>)</h4>
          <div id="cms-mat-list" class="space-y-2 max-h-64 overflow-y-auto pr-1"></div>
        </div>

        <!-- Form Tambah Soal -->
        <div class="bg-slate-900/80 border border-slate-700 rounded-3xl p-5 space-y-3">
          <h3 class="text-lg font-bold text-emerald-300">➕ Tambah Soal & Pasangan Memory</h3>
          <select id="cms-q-mat" class="w-full bg-slate-800 border border-slate-600 rounded-xl px-3 py-2 text-sm text-white outline-none"></select>
          <input id="cms-q-text" type="text" placeholder="Pertanyaan kimia..." class="w-full bg-slate-800 border border-slate-600 rounded-xl px-3 py-2 text-sm text-white outline-none focus:border-emerald-400" />
          <div class="grid grid-cols-2 gap-2">
            <input id="cms-q-opt0" type="text" placeholder="Opsi A" class="bg-slate-800 border border-slate-600 rounded-xl px-3 py-1.5 text-xs text-white" />
            <input id="cms-q-opt1" type="text" placeholder="Opsi B" class="bg-slate-800 border border-slate-600 rounded-xl px-3 py-1.5 text-xs text-white" />
            <input id="cms-q-opt2" type="text" placeholder="Opsi C" class="bg-slate-800 border border-slate-600 rounded-xl px-3 py-1.5 text-xs text-white" />
            <input id="cms-q-opt3" type="text" placeholder="Opsi D" class="bg-slate-800 border border-slate-600 rounded-xl px-3 py-1.5 text-xs text-white" />
          </div>
          <div class="grid grid-cols-2 gap-2">
            <select id="cms-q-correct" class="bg-slate-800 border border-slate-600 rounded-xl px-3 py-1.5 text-xs text-white">
              <option value="0">Jawaban Benar: A</option>
              <option value="1">Jawaban Benar: B</option>
              <option value="2">Jawaban Benar: C</option>
              <option value="3">Jawaban Benar: D</option>
            </select>
            <input id="cms-q-pairL" type="text" placeholder="Pair Kiri (opsional, e.g. NaCl)" class="bg-slate-800 border border-slate-600 rounded-xl px-3 py-1.5 text-xs text-white" />
          </div>
          <div class="grid grid-cols-2 gap-2">
            <input id="cms-q-pairR" type="text" placeholder="Pair Kanan (opsional, e.g. Ikatan Ion)" class="bg-slate-800 border border-slate-600 rounded-xl px-3 py-1.5 text-xs text-white" />
            <input id="cms-q-exp" type="text" placeholder="Penjelasan jawaban..." class="bg-slate-800 border border-slate-600 rounded-xl px-3 py-1.5 text-xs text-white" />
          </div>
          <button onclick="addQuestion()" class="btn-arcade w-full bg-emerald-600 text-white font-bold py-2.5 rounded-xl text-sm">Simpan Soal</button>

          <hr class="border-slate-700 my-2" />
          <h4 class="text-sm font-bold text-slate-300">Daftar Soal Tersimpan (<span id="cms-q-count">0</span>)</h4>
          <div id="cms-q-list" class="space-y-2 max-h-64 overflow-y-auto pr-1"></div>
        </div>
      </div>
    </section>

    <!-- ==================== GAME 1: CHEM DASH GATE RUNNER ==================== -->
    <section id="view-dash" class="hidden space-y-3 max-w-4xl mx-auto">
      <div class="flex flex-wrap items-center justify-between gap-2 bg-slate-900/80 border border-sky-500/40 rounded-2xl px-4 py-2.5">
        <div class="flex items-center gap-3">
          <span class="text-sm font-bold text-sky-300">🏃 Chem Dash: Gate Runner</span>
          <span class="text-xs bg-amber-500/20 text-amber-300 px-2.5 py-0.5 rounded-full font-bold">Gerbang Terbuka: <span id="dash-gates">0</span></span>
        </div>
        <div class="flex gap-2">
          <button onclick="showQuickSummary()" class="btn-arcade bg-indigo-600 text-white px-3 py-1 rounded-xl text-xs font-bold">📖 Ringkasan Materi</button>
          <button onclick="showView('lobby')" class="btn-arcade bg-slate-700 text-white px-3 py-1 rounded-xl text-xs font-bold">Keluar</button>
        </div>
      </div>

      <div class="relative w-full h-[240px] sm:h-[270px] bg-slate-950 rounded-3xl overflow-hidden border-2 border-sky-500/40 shadow-2xl">
        <canvas id="dash-canvas"></canvas>
        <div id="dash-status-badge" class="absolute top-3 left-3 bg-slate-900/85 border border-slate-600 px-3 py-1 rounded-full text-xs font-bold text-emerald-300">
          🏃 Berlari menuju gerbang...
        </div>
      </div>

      <!-- Locked Gate Quiz Panel -->
      <div id="dash-gate-panel" class="bg-slate-900/90 border-2 border-amber-400/60 rounded-3xl p-4 sm:p-5 space-y-3 hidden">
        <div class="flex items-center justify-between">
          <span class="text-xs font-bold text-amber-300 uppercase">🔒 Gerbang Terkunci! Jawab untuk Melaju:</span>
          <span id="dash-q-mat" class="text-[11px] bg-sky-500/20 text-sky-300 px-2 py-0.5 rounded-full font-bold"></span>
        </div>
        <div id="dash-q-text" class="text-base sm:text-xl font-bold text-white"></div>
        <div id="dash-q-opts" class="grid grid-cols-1 sm:grid-cols-2 gap-2.5"></div>
        <div id="dash-exp-box" class="hidden p-3 rounded-2xl text-xs sm:text-sm font-semibold"></div>
      </div>
    </section>

    <!-- ==================== GAME 2: ALCHEMY LAB MATCH ==================== -->
    <section id="view-alchemy" class="hidden space-y-4 max-w-4xl mx-auto">
      <div class="flex flex-wrap items-center justify-between gap-2 bg-slate-900/80 border border-emerald-500/40 rounded-2xl px-4 py-2.5">
        <div class="flex items-center gap-3">
          <span class="text-sm font-bold text-emerald-300">⚗️ Alchemy Lab Match</span>
          <span class="text-xs bg-amber-500/20 text-amber-300 px-2.5 py-0.5 rounded-full font-bold">Combo: <span id="alc-combo">x1</span></span>
        </div>
        <div class="flex gap-2">
          <button onclick="showQuickSummary()" class="btn-arcade bg-indigo-600 text-white px-3 py-1 rounded-xl text-xs font-bold">📖 Ringkasan</button>
          <button onclick="showView('lobby')" class="btn-arcade bg-slate-700 text-white px-3 py-1 rounded-xl text-xs font-bold">Keluar</button>
        </div>
      </div>

      <div class="bg-gradient-to-b from-slate-900 to-emerald-950/60 border-2 border-emerald-500/40 rounded-3xl p-5 sm:p-6 space-y-5">
        <div class="text-center">
          <div class="text-xs text-emerald-300 font-bold uppercase mb-1">Masukkan Orb Jawaban yang Tepat ke Kuali!</div>
          <div id="alc-q-text" class="text-lg sm:text-2xl font-bold text-white"></div>
        </div>

        <!-- Bubbling Cauldron Visual -->
        <div class="relative mx-auto w-44 h-36 flex flex-col items-center justify-end">
          <div id="alc-liquid" class="relative w-36 h-24 rounded-b-full rounded-t-2xl border-4 border-slate-500 bg-gradient-to-t from-emerald-600 to-teal-400 overflow-hidden shadow-[0_0_30px_rgba(16,185,129,0.5)] transition-all duration-500">
            <div class="bubble w-3 h-3 left-6 bottom-2"></div>
            <div class="bubble w-4 h-4 left-16 bottom-4" style="animation-delay:0.6s"></div>
            <div class="bubble w-2.5 h-2.5 left-24 bottom-1" style="animation-delay:1.2s"></div>
          </div>
          <div class="text-[11px] font-bold text-emerald-200 mt-1" id="alc-status">Siap diracik ✨</div>
        </div>

        <div id="alc-orbs" class="grid grid-cols-1 sm:grid-cols-2 gap-3"></div>
        <div id="alc-exp-box" class="hidden p-3.5 rounded-2xl text-xs sm:text-sm font-semibold"></div>
      </div>
    </section>

    <!-- ==================== GAME 3: CHEM SNAKE ==================== -->
    <section id="view-snake" class="hidden space-y-3 max-w-2xl mx-auto">
      <div class="flex flex-wrap items-center justify-between gap-2 bg-slate-900/80 border border-lime-500/40 rounded-2xl px-4 py-2.5">
        <div class="flex items-center gap-3">
          <span class="text-sm font-bold text-lime-300">🐍 Chem Snake</span>
          <span class="text-xs font-bold text-amber-300">Skor: <span id="snake-score">0</span></span>
          <span id="snake-lives" class="text-sm">❤️❤️❤️</span>
        </div>
        <div class="flex gap-2">
          <button onclick="showQuickSummary()" class="btn-arcade bg-indigo-600 text-white px-2.5 py-1 rounded-xl text-xs font-bold">📖</button>
          <button onclick="showView('lobby')" class="btn-arcade bg-slate-700 text-white px-3 py-1 rounded-xl text-xs font-bold">Keluar</button>
        </div>
      </div>

      <div class="bg-slate-900/90 border border-lime-500/40 rounded-2xl p-3 text-center">
        <div id="snake-q" class="text-sm sm:text-base font-bold text-white mb-2"></div>
        <div id="snake-legend" class="grid grid-cols-2 gap-1.5 text-[11px] sm:text-xs font-semibold"></div>
      </div>

      <div class="relative w-full aspect-square max-w-[420px] mx-auto bg-slate-950 rounded-2xl border-2 border-lime-500/40 overflow-hidden">
        <canvas id="snake-canvas"></canvas>
      </div>

      <!-- Mobile D-Pad -->
      <div class="grid grid-cols-3 gap-2 max-w-[200px] mx-auto">
        <div></div>
        <button onclick="setSnakeDir(0,-1)" class="btn-arcade bg-slate-800 border border-slate-600 py-2.5 rounded-xl font-bold">⬆️</button>
        <div></div>
        <button onclick="setSnakeDir(-1,0)" class="btn-arcade bg-slate-800 border border-slate-600 py-2.5 rounded-xl font-bold">⬅️</button>
        <button onclick="setSnakeDir(0,1)" class="btn-arcade bg-slate-800 border border-slate-600 py-2.5 rounded-xl font-bold">⬇️</button>
        <button onclick="setSnakeDir(1,0)" class="btn-arcade bg-slate-800 border border-slate-600 py-2.5 rounded-xl font-bold">➡️</button>
      </div>
    </section>

    <!-- ==================== GAME 4: CHEM MEMORY FLIP ==================== -->
    <section id="view-memory" class="hidden space-y-4 max-w-4xl mx-auto">
      <div class="flex flex-wrap items-center justify-between gap-2 bg-slate-900/80 border border-fuchsia-500/40 rounded-2xl px-4 py-2.5">
        <div class="flex items-center gap-3">
          <span class="text-sm font-bold text-fuchsia-300">🃏 Chem Memory Flip</span>
          <span class="text-xs font-bold text-amber-300">Langkah: <span id="mem-moves">0</span></span>
          <span class="text-xs font-bold text-emerald-300">Cocok: <span id="mem-matches">0</span></span>
        </div>
        <div class="flex gap-2">
          <button onclick="initMemoryGame()" class="btn-arcade bg-fuchsia-600 text-white px-3 py-1 rounded-xl text-xs font-bold">🔄 Acak Ulang</button>
          <button onclick="showView('lobby')" class="btn-arcade bg-slate-700 text-white px-3 py-1 rounded-xl text-xs font-bold">Keluar</button>
        </div>
      </div>

      <div id="mem-grid" class="grid grid-cols-3 sm:grid-cols-4 gap-3"></div>
    </section>

    <!-- ==================== GAME 5: ASTRO-CHEM SHOOTER ==================== -->
    <section id="view-shooter" class="hidden space-y-3 max-w-3xl mx-auto">
      <div class="flex flex-wrap items-center justify-between gap-2 bg-slate-900/80 border border-rose-500/40 rounded-2xl px-4 py-2.5">
        <div class="flex items-center gap-3">
          <span class="text-sm font-bold text-rose-300">🚀 Astro-Chem Shooter</span>
          <span class="text-xs font-bold text-amber-300">Skor: <span id="sh-score">0</span></span>
        </div>
        <div class="flex gap-2">
          <button onclick="showQuickSummary()" class="btn-arcade bg-indigo-600 text-white px-2.5 py-1 rounded-xl text-xs font-bold">📖</button>
          <button onclick="showView('lobby')" class="btn-arcade bg-slate-700 text-white px-3 py-1 rounded-xl text-xs font-bold">Keluar</button>
        </div>
      </div>

      <div class="bg-slate-900/90 border border-rose-500/40 rounded-2xl p-3 text-center">
        <div id="sh-q" class="text-sm sm:text-base font-bold text-white mb-1.5"></div>
        <div id="sh-legend" class="grid grid-cols-2 gap-1 text-[11px] font-semibold text-slate-200"></div>
      </div>

      <div class="relative w-full h-[380px] sm:h-[420px] bg-slate-950 rounded-2xl border-2 border-rose-500/40 overflow-hidden">
        <canvas id="shooter-canvas"></canvas>
      </div>
      <p class="text-center text-xs text-slate-400">Geser mouse/sentuhan atau tekan Panah ← → untuk bergerak. Klik/Tap atau tekan <b>Spasi</b> untuk menembak!</p>
    </section>

  </main>

  <!-- Explanation / Quick Summary Modal -->
  <div id="modal-overlay" class="fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-sm hidden items-center justify-center p-4">
    <div class="bg-slate-900 border-2 border-sky-400/60 rounded-3xl max-w-md w-full p-5 space-y-3 shadow-2xl">
      <div class="flex items-center justify-between">
        <h3 id="modal-title" class="text-lg font-bold text-sky-300">Info</h3>
        <button onclick="closeModal()" class="text-slate-400 hover:text-white font-bold text-lg">✕</button>
      </div>
      <div id="modal-body" class="text-sm text-slate-200 leading-relaxed max-h-[60vh] overflow-y-auto"></div>
      <button onclick="closeModal()" class="btn-arcade w-full bg-sky-600 text-white font-bold py-2.5 rounded-xl text-sm">Mengerti, Lanjutkan!</button>
    </div>
  </div>

  <!-- Toast -->
  <div id="toast" class="fixed bottom-5 left-1/2 -translate-x-1/2 z-50 bg-slate-900/95 border border-sky-400 text-white px-5 py-2.5 rounded-full shadow-2xl font-bold text-xs sm:text-sm pointer-events-none opacity-0 transition-opacity duration-300"></div>

  <script>
    // ================= WEB AUDIO API =================
    let soundOn = true, audioCtx = null;
    function initAudio() {
      if (!audioCtx) {
        const AC = window.AudioContext || window.webkitAudioContext;
        if (AC) audioCtx = new AC();
      }
      if (audioCtx && audioCtx.state === 'suspended') audioCtx.resume();
    }
    function toggleSound() {
      soundOn = !soundOn;
      document.getElementById('btn-sound').textContent = soundOn ? '🔊' : '🔇';
    }
    function tone(f, t = 'sine', d = 0.12, v = 0.12, ef = null) {
      if (!soundOn) return;
      try {
        initAudio();
        const o = audioCtx.createOscillator(), g = audioCtx.createGain();
        o.type = t; o.frequency.setValueAtTime(f, audioCtx.currentTime);
        if (ef) o.frequency.exponentialRampToValueAtTime(ef, audioCtx.currentTime + d);
        g.gain.setValueAtTime(v, audioCtx.currentTime);
        g.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + d);
        o.connect(g); g.connect(audioCtx.destination);
        o.start(); o.stop(audioCtx.currentTime + d);
      } catch (e) {}
    }
    const sfxOk = () => { tone(523, 'triangle', 0.1, 0.14); setTimeout(() => tone(659, 'triangle', 0.1, 0.14), 70); setTimeout(() => tone(784, 'triangle', 0.18, 0.14), 140); };
    const sfxNo = () => tone(175, 'sawtooth', 0.22, 0.13, 95);
    const sfxShoot = () => tone(880, 'square', 0.08, 0.06, 260);
    const sfxFlip = () => tone(420, 'sine', 0.05, 0.07, 620);

    // ================= DEFAULT DATABASE =================
    const DEFAULT_DB = {
      xp: 0, coins: 0,
      materials: [
        { id: 'mat-1', title: 'Bab 1: Struktur Atom', summary: 'Atom tersusun dari inti atom (proton bermuatan + dan neutron netral) yang dikelilingi elektron bermuatan negatif pada kulit-kulit atom.', keyFacts: 'Nomor atom (Z) = jumlah proton; Nomor massa (A) = proton + neutron; Kulit K maks 2e⁻, L maks 8e⁻.' },
        { id: 'mat-2', title: 'Bab 2: Sistem Periodik Unsur', summary: 'Unsur disusun berdasarkan kenaikan nomor atom. Golongan (lajur vertikal) menunjukkan elektron valensi, periode (baris horizontal) menunjukkan jumlah kulit.', keyFacts: 'Golongan IA = Alkali; Golongan VIIA = Halogen; Golongan VIIIA = Gas Mulia yang stabil.' },
        { id: 'mat-3', title: 'Bab 3: Ikatan Kimia', summary: 'Atom berikatan untuk mencapai kestabilan oktet (8e⁻ valensi) atau duplet (2e⁻). Ikatan terjadi melalui serah terima elektron (ion) atau pemakaian bersama (kovalen).', keyFacts: 'NaCl = Ikatan Ion; H₂O & CO₂ = Ikatan Kovalen; Logam berikatan dengan nonlogam membentuk ion.' },
        { id: 'mat-4', title: 'Bab 4: Stoikiometri & Mol', summary: 'Mol adalah satuan jumlah zat kimia. 1 mol mengandung 6,02×10²³ partikel (bilangan Avogadro) dan menempati volume 22,4 L pada keadaan STP.', keyFacts: 'n = massa / Mr; Volume STP = n × 22,4 L; Hukum Lavoisier: massa sebelum = sesudah reaksi.' },
        { id: 'mat-5', title: 'Bab 5: Elektrolit & Redoks', summary: 'Larutan elektrolit menghantarkan listrik karena adanya ion bebas. Redoks terdiri dari oksidasi (naik biloks) dan reduksi (turun biloks).', keyFacts: 'NaCl & HCl = Elektrolit Kuat; Gula & Urea = Non-elektrolit; Biloks unsur bebas = 0.' },
        { id: 'mat-6', title: 'Bab 6: Hidrokarbon', summary: 'Senyawa yang hanya tersusun atas karbon (C) dan hidrogen (H). Alkana berikatan tunggal, alkena rangkap dua, dan alkuna rangkap tiga.', keyFacts: 'Alkana: CₙH₂ₙ₊₂; Alkena: CₙH₂ₙ; Alkuna: CₙH₂ₙ₋₂.' }
      ],
      questions: [
        { id: 'q1', materialId: 'mat-1', question: 'Partikel penyusun atom yang bermuatan negatif adalah?', options: ['Proton', 'Neutron', 'Elektron', 'Nukleon'], correctIndex: 2, explanation: 'Elektron bermuatan negatif (-1) dan bergerak mengelilingi inti atom.', pairLeft: 'Elektron', pairRight: 'Muatan Negatif (-1)' },
        { id: 'q2', materialId: 'mat-1', question: 'Nomor massa suatu atom ditentukan oleh jumlah?', options: ['Proton saja', 'Elektron + Neutron', 'Proton + Neutron', 'Elektron + Proton'], correctIndex: 2, explanation: 'Nomor massa (A) adalah jumlah proton dan neutron di dalam inti atom.', pairLeft: 'Nomor Massa (A)', pairRight: 'Proton + Neutron' },
        { id: 'q3', materialId: 'mat-1', question: 'Konfigurasi elektron untuk atom ₁₁Na adalah?', options: ['2, 8, 1', '2, 9', '2, 7, 2', '2, 8, 2'], correctIndex: 0, explanation: 'Kulit K menampung 2, L menampung 8, sisanya 1 elektron menempati kulit M.', pairLeft: '₁₁Na', pairRight: '2, 8, 1' },
        { id: 'q4', materialId: 'mat-2', question: 'Unsur-unsur golongan VIIA (F, Cl, Br, I) disebut golongan?', options: ['Alkali', 'Alkali Tanah', 'Halogen', 'Gas Mulia'], correctIndex: 2, explanation: 'Golongan VIIA dikenal sebagai Halogen (pembentuk garam).', pairLeft: 'Golongan VIIA', pairRight: 'Halogen' },
        { id: 'q5', materialId: 'mat-2', question: 'Jumlah kulit elektron dalam atom menentukan nomor?', options: ['Golongan', 'Periode', 'Isotop', 'Valensi'], correctIndex: 1, explanation: 'Periode menunjukkan banyaknya kulit yang terisi elektron pada suatu atom.', pairLeft: 'Jumlah Kulit', pairRight: 'Nomor Periode' },
        { id: 'q6', materialId: 'mat-2', question: 'Unsur yang paling elektronegatif dalam tabel periodik adalah?', options: ['Oksigen (O)', 'Klorin (Cl)', 'Fluorin (F)', 'Natrium (Na)'], correctIndex: 2, explanation: 'Fluorin (F) memiliki keelektronegatifan tertinggi (skala Pauling 4,0).', pairLeft: 'Fluorin (F)', pairRight: 'Paling Elektronegatif' },
        { id: 'q7', materialId: 'mat-3', question: 'Ikatan yang terjadi pada garam dapur (NaCl) adalah?', options: ['Ikatan Kovalen', 'Ikatan Ion', 'Ikatan Logam', 'Ikatan Hidrogen'], correctIndex: 1, explanation: 'Na (logam) menyerahkan 1 elektron ke Cl (nonlogam) sehingga membentuk ikatan ion.', pairLeft: 'NaCl', pairRight: 'Ikatan Ion' },
        { id: 'q8', materialId: 'mat-3', question: 'Pemakaian bersama pasangan elektron disebut ikatan?', options: ['Ion', 'Kovalen', 'Elektrostatis', 'Van der Waals'], correctIndex: 1, explanation: 'Ikatan kovalen terbentuk karena dua atom nonlogam menggunakan elektron bersama.', pairLeft: 'H₂O', pairRight: 'Ikatan Kovalen Polar' },
        { id: 'q9', materialId: 'mat-3', question: 'Molekul manakah yang memiliki ikatan kovalen rangkap tiga?', options: ['H₂', 'O₂', 'N₂', 'Cl₂'], correctIndex: 2, explanation: 'Nitrogen (N₂) membutuhkan 3 elektron lagi sehingga membentuk ikatan rangkap tiga (N≡N).', pairLeft: 'N₂', pairRight: 'Rangkap Tiga (N≡N)' },
        { id: 'q10', materialId: 'mat-4', question: 'Volume 1 mol gas ideal pada keadaan STP (0°C, 1 atm) adalah?', options: ['11,2 L', '22,4 L', '24,0 L', '6,02 L'], correctIndex: 1, explanation: 'Pada kondisi standar (STP), setiap 1 mol gas selalu bervolume 22,4 Liter.', pairLeft: '1 mol gas STP', pairRight: '22,4 Liter' },
        { id: 'q11', materialId: 'mat-4', question: 'Hukum kekekalan massa (massa reaktan = produk) dikemukakan oleh?', options: ['Dalton', 'Proust', 'Lavoisier', 'Avogadro'], correctIndex: 2, explanation: 'Antoine Lavoisier menyatakan massa zat sebelum dan sesudah reaksi adalah tetap.', pairLeft: 'Lavoisier', pairRight: 'Kekekalan Massa' },
        { id: 'q12', materialId: 'mat-4', question: 'Berapa massa molar (Mr) dari molekul air H₂O (H=1, O=16)?', options: ['16 g/mol', '17 g/mol', '18 g/mol', '20 g/mol'], correctIndex: 2, explanation: 'Mr H₂O = (2 × 1) + 16 = 18 g/mol.', pairLeft: 'Mr H₂O', pairRight: '18 g/mol' },
        { id: 'q13', materialId: 'mat-5', question: 'Larutan berikut yang termasuk non-elektrolit adalah?', options: ['NaCl', 'HCl', 'NaOH', 'Air Gula'], correctIndex: 3, explanation: 'Air gula tidak terurai menjadi ion-ion sehingga tidak menghantarkan listrik.', pairLeft: 'Air Gula', pairRight: 'Non-Elektrolit' },
        { id: 'q14', materialId: 'mat-5', question: 'Peristiwa kenaikan bilangan oksidasi disebut reaksi?', options: ['Reduksi', 'Oksidasi', 'Netralisasi', 'Hidrolisis'], correctIndex: 1, explanation: 'Oksidasi ditandai dengan pelepasan elektron dan kenaikan bilangan oksidasi.', pairLeft: 'Oksidasi', pairRight: 'Naik Biloks' },
        { id: 'q15', materialId: 'mat-5', question: 'Berapa bilangan oksidasi unsur bebas seperti O₂?', options: ['-2', '-1', '0', '+2'], correctIndex: 2, explanation: 'Semua unsur bebas yang belum berikatan dengan unsur lain memiliki biloks 0.', pairLeft: 'Biloks O₂', pairRight: '0 (Unsur Bebas)' },
        { id: 'q16', materialId: 'mat-6', question: 'Rumus umum untuk golongan hidrokarbon alkana adalah?', options: ['CₙH₂ₙ', 'CₙH₂ₙ₊₂', 'CₙH₂ₙ₋₂', 'CₙHₙ'], correctIndex: 1, explanation: 'Alkana memiliki ikatan tunggal semua dengan rumus umum CₙH₂ₙ₊₂.', pairLeft: 'Alkana', pairRight: 'CₙH₂ₙ₊₂' },
        { id: 'q17', materialId: 'mat-6', question: 'Gas beracun hasil pembakaran bensin tidak sempurna adalah?', options: ['CO₂', 'O₂', 'CO', 'N₂'], correctIndex: 2, explanation: 'Pembakaran kurang oksigen menghasilkan gas karbon monoksida (CO) yang beracun.', pairLeft: 'Gas CO', pairRight: 'Pembakaran Tak Sempurna' },
        { id: 'q18', materialId: 'mat-6', question: 'Rumus molekul dari etuna (golongan alkuna) adalah?', options: ['C₂H₆', 'C₂H₄', 'C₂H₂', 'CH₄'], correctIndex: 2, explanation: 'Alkuna berikatan rangkap tiga (CₙH₂ₙ₋₂), sehingga dengan n=2 menjadi C₂H₂.', pairLeft: 'C₂H₂', pairRight: 'Etuna (Alkuna)' }
      ]
    };

    const STORE_KEY = 'sipa_chemquest_dinamis_v1';
    let db = JSON.parse(JSON.stringify(DEFAULT_DB));
    let selectedFilter = 'all';

    function loadDB() {
      try {
        const raw = localStorage.getItem(STORE_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          if (Array.isArray(parsed.materials) && Array.isArray(parsed.questions)) db = parsed;
        }
      } catch (e) {}
      syncUI();
    }
    function saveDB() {
      try { localStorage.setItem(STORE_KEY, JSON.stringify(db)); } catch (e) {}
      syncUI();
    }
    function addReward(xp, coins, msg) {
      db.xp += xp; db.coins += coins;
      saveDB();
      toast(`${msg} (+${xp} XP, +${coins} 🪙)`);
    }
    function toast(msg) {
      const el = document.getElementById('toast');
      el.textContent = msg; el.style.opacity = '1';
      clearTimeout(el._t); el._t = setTimeout(() => el.style.opacity = '0', 2200);
    }
    function openModal(title, html) {
      document.getElementById('modal-title').textContent = title;
      document.getElementById('modal-body').innerHTML = html;
      const m = document.getElementById('modal-overlay');
      m.classList.remove('hidden'); m.classList.add('flex');
    }
    function closeModal() {
      const m = document.getElementById('modal-overlay');
      m.classList.add('hidden'); m.classList.remove('flex');
    }
    function getFilteredQuestions() {
      const list = selectedFilter === 'all' ? db.questions : db.questions.filter(q => q.materialId === selectedFilter);
      return list.length ? list : db.questions;
    }
    function getMaterialById(id) { return db.materials.find(m => m.id === id); }
    function showQuickSummary() {
      const mat = selectedFilter !== 'all' ? getMaterialById(selectedFilter) : null;
      if (mat) {
        openModal(`📖 ${mat.title}`, `<p class="mb-2">${mat.summary}</p><div class="bg-slate-800 p-3 rounded-xl text-xs text-amber-300"><b>Poin Penting:</b><br>${mat.keyFacts.split(';').map(f => '• ' + f.trim()).join('<br>')}</div>`);
      } else {
        const html = db.materials.map(m => `<div class="mb-3 bg-slate-800 p-3 rounded-xl"><div class="font-bold text-sky-300 text-xs">${m.title}</div><div class="text-xs text-slate-300 mt-1">${m.summary}</div></div>`).join('');
        openModal('📖 Ringkasan Semua Materi', html);
      }
    }
    function onFilterChange(val) { selectedFilter = val; toast(`Filter: ${val === 'all' ? 'Semua Materi' : (getMaterialById(val)?.title || '')}`); }

    function syncUI() {
      document.getElementById('stat-xp').textContent = db.xp;
      document.getElementById('stat-coins').textContent = db.coins;
      document.getElementById('lobby-count-mat').textContent = db.materials.length;
      document.getElementById('lobby-count-q').textContent = db.questions.length;

      // Global filter dropdown
      const gf = document.getElementById('global-filter');
      gf.innerHTML = `<option value="all">🌐 Semua Materi (${db.questions.length} soal)</option>` +
        db.materials.map(m => `<option value="${m.id}">${m.title}</option>`).join('');
      gf.value = selectedFilter === 'all' || getMaterialById(selectedFilter) ? selectedFilter : 'all';

      // CMS material dropdown
      const cmsSel = document.getElementById('cms-q-mat');
      cmsSel.innerHTML = db.materials.map(m => `<option value="${m.id}">${m.title}</option>`).join('');

      renderMateriView();
      renderCMSLists();
    }

    function renderMateriView() {
      const grid = document.getElementById('materi-grid');
      grid.innerHTML = db.materials.map(m => {
        const count = db.questions.filter(q => q.materialId === m.id).length;
        const facts = (m.keyFacts || '').split(';').filter(Boolean).map(f => `<li class="text-xs text-amber-200/90">• ${f.trim()}</li>`).join('');
        return `
          <div class="bg-slate-900/80 border border-slate-700 rounded-3xl p-5 flex flex-col justify-between gap-3">
            <div>
              <div class="flex items-center justify-between gap-2 mb-2">
                <h3 class="text-lg font-bold text-sky-300">${m.title}</h3>
                <span class="bg-emerald-500/20 text-emerald-300 text-[10px] font-bold px-2.5 py-0.5 rounded-full">${count} soal</span>
              </div>
              <p class="text-xs sm:text-sm text-slate-300 mb-3">${m.summary}</p>
              <ul class="space-y-1 bg-slate-950/70 p-3 rounded-2xl border border-slate-800">${facts || '<li class="text-xs text-slate-500">Belum ada poin penting.</li>'}</ul>
            </div>
            <button onclick="selectedFilter='${m.id}'; openGame('dash');" class="btn-arcade w-full bg-gradient-to-r from-sky-500 to-blue-600 text-white font-bold py-2.5 rounded-xl text-xs sm:text-sm">
              🏃 Mainkan Kuis Materi Ini
            </button>
          </div>`;
      }).join('');
    }

    // ================= CMS LOGIC =================
    function renderCMSLists() {
      document.getElementById('cms-mat-count').textContent = db.materials.length;
      document.getElementById('cms-q-count').textContent = db.questions.length;

      document.getElementById('cms-mat-list').innerHTML = db.materials.map(m => `
        <div class="bg-slate-800/80 border border-slate-700 rounded-xl p-2.5 flex items-center justify-between gap-2">
          <div class="text-xs font-bold text-white truncate">${m.title}</div>
          <button onclick="deleteMaterial('${m.id}')" class="bg-rose-600/80 hover:bg-rose-500 text-white text-[10px] font-bold px-2 py-1 rounded-lg">Hapus</button>
        </div>`).join('');

      document.getElementById('cms-q-list').innerHTML = db.questions.map(q => `
        <div class="bg-slate-800/80 border border-slate-700 rounded-xl p-2.5 flex items-center justify-between gap-2">
          <div class="min-w-0">
            <div class="text-xs font-bold text-white truncate">${q.question}</div>
            <div class="text-[10px] text-emerald-300 truncate">Kunci: ${q.options[q.correctIndex]} ${q.pairLeft ? `• Pair: ${q.pairLeft}↔${q.pairRight}` : ''}</div>
          </div>
          <button onclick="deleteQuestion('${q.id}')" class="bg-rose-600/80 hover:bg-rose-500 text-white text-[10px] font-bold px-2 py-1 rounded-lg shrink-0">Hapus</button>
        </div>`).join('');
    }
    function addMaterial() {
      const title = document.getElementById('cms-mat-title').value.trim();
      const summary = document.getElementById('cms-mat-summary').value.trim();
      const keyFacts = document.getElementById('cms-mat-facts').value.trim();
      if (!title) return toast('Judul materi wajib diisi!');
      db.materials.push({ id: 'mat-' + Date.now(), title, summary: summary || 'Ringkasan belum diisi.', keyFacts });
      document.getElementById('cms-mat-title').value = '';
      document.getElementById('cms-mat-summary').value = '';
      document.getElementById('cms-mat-facts').value = '';
      saveDB(); toast('✅ Materi baru ditambahkan!');
    }
    function deleteMaterial(id) {
      db.materials = db.materials.filter(m => m.id !== id);
      db.questions = db.questions.filter(q => q.materialId !== id);
      saveDB(); toast('🗑️ Materi & soal terkait dihapus.');
    }
    function addQuestion() {
      const materialId = document.getElementById('cms-q-mat').value;
      const question = document.getElementById('cms-q-text').value.trim();
      const options = [0,1,2,3].map(i => document.getElementById(`cms-q-opt${i}`).value.trim());
      const correctIndex = +document.getElementById('cms-q-correct').value;
      const explanation = document.getElementById('cms-q-exp').value.trim() || 'Jawaban sesuai konsep materi.';
      const pairLeft = document.getElementById('cms-q-pairL').value.trim();
      const pairRight = document.getElementById('cms-q-pairR').value.trim();
      if (!materialId || !question || options.some(o => !o)) return toast('Lengkapi materi, pertanyaan, dan 4 opsi!');
      db.questions.push({ id: 'q-' + Date.now(), materialId, question, options, correctIndex, explanation, pairLeft, pairRight });
      ['text','opt0','opt1','opt2','opt3','exp','pairL','pairR'].forEach(k => document.getElementById('cms-q-'+k).value = '');
      saveDB(); toast('✅ Soal baru ditambahkan ke semua game!');
    }
    function deleteQuestion(id) {
      db.questions = db.questions.filter(q => q.id !== id);
      saveDB(); toast('🗑️ Soal dihapus.');
    }
    function exportDataJSON() {
      const blob = new Blob([JSON.stringify(db, null, 2)], { type: 'application/json' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob); a.download = 'sipa_chemquest_backup.json'; a.click();
    }
    function importDataJSON(ev) {
      const f = ev.target.files[0]; if (!f) return;
      const r = new FileReader();
      r.onload = () => {
        try {
          const data = JSON.parse(r.result);
          if (Array.isArray(data.materials) && Array.isArray(data.questions)) { db = data; saveDB(); toast('📥 Data berhasil diimport!'); }
        } catch (e) { toast('❌ File JSON tidak valid!'); }
      };
      r.readAsText(f);
    }
    function resetToDefaultDB() {
      db = JSON.parse(JSON.stringify(DEFAULT_DB));
      selectedFilter = 'all'; saveDB(); toast('🔄 Database dikembalikan ke default!');
    }

    // ================= NAVIGATION & LOOPS =================
    let activeRAF = null, snakeInterval = null;
    function stopLoops() {
      if (activeRAF) { cancelAnimationFrame(activeRAF); activeRAF = null; }
      if (snakeInterval) { clearInterval(snakeInterval); snakeInterval = null; }
    }
    function showView(v) {
      stopLoops();
      document.querySelectorAll('main > section').forEach(s => s.classList.add('hidden'));
      document.getElementById(`view-${v}`).classList.remove('hidden');
      document.querySelectorAll('.nav-btn').forEach(b => {
        b.classList.toggle('bg-sky-600', b.dataset.nav === v);
        b.classList.toggle('bg-slate-800', b.dataset.nav !== v);
      });
    }
    function openGame(g) {
      initAudio(); stopLoops();
      document.querySelectorAll('main > section').forEach(s => s.classList.add('hidden'));
      document.getElementById(`view-${g}`).classList.remove('hidden');
      if (g === 'dash') initDashGame();
      if (g === 'alchemy') initAlchemyGame();
      if (g === 'snake') initSnakeGame();
      if (g === 'memory') initMemoryGame();
      if (g === 'shooter') initShooterGame();
    }
    function fitCanvas(id) {
      const c = document.getElementById(id), r = c.parentElement.getBoundingClientRect();
      c.width = r.width || 600; c.height = r.height || 300;
    }

    // ================= GAME 1: CHEM DASH GATE RUNNER =================
    let dState = { scroll: 0, state: 'running', gateX: 520, gates: 0, q: null, boost: 0, particles: [] };
    function initDashGame() {
      fitCanvas('dash-canvas');
      dState = { scroll: 0, state: 'running', gateX: document.getElementById('dash-canvas').width + 120, gates: 0, q: null, boost: 0, particles: [] };
      document.getElementById('dash-gates').textContent = '0';
      document.getElementById('dash-gate-panel').classList.add('hidden');
      dashLoop();
    }
    function showDashGateQuestion() {
      const pool = getFilteredQuestions();
      dState.q = pool[Math.floor(Math.random() * pool.length)];
      document.getElementById('dash-q-mat').textContent = getMaterialById(dState.q.materialId)?.title || 'Kimia';
      document.getElementById('dash-q-text').textContent = dState.q.question;
      document.getElementById('dash-exp-box').classList.add('hidden');
      const opts = document.getElementById('dash-q-opts');
      opts.innerHTML = dState.q.options.map((o, i) =>
        `<button onclick="answerDashGate(${i})" class="btn-arcade bg-slate-800 hover:bg-sky-700 border border-slate-600 text-white font-bold py-2.5 px-3 rounded-xl text-xs sm:text-sm text-left">
          <span class="text-sky-300 mr-1.5">${['A','B','C','D'][i]}.</span> ${o}
        </button>`).join('');
      document.getElementById('dash-gate-panel').classList.remove('hidden');
      document.getElementById('dash-status-badge').textContent = '🔒 Berhenti! Jawab soal untuk membuka gerbang';
    }
    function answerDashGate(idx) {
      const exp = document.getElementById('dash-exp-box');
      exp.classList.remove('hidden');
      if (idx === dState.q.correctIndex) {
        sfxOk(); dState.gates++; dState.boost = 45; dState.state = 'running';
        dState.gateX = document.getElementById('dash-canvas').width + 260;
        document.getElementById('dash-gates').textContent = dState.gates;
        exp.className = 'p-3 rounded-2xl text-xs sm:text-sm font-semibold bg-emerald-500/20 text-emerald-200';
        exp.textContent = `✅ Benar! ${dState.q.explanation}`;
        addReward(15, 10, 'Gerbang Terbuka!');
        for (let i = 0; i < 20; i++) dState.particles.push({ x: 180, y: 180, vx: Math.random()*6-2, vy: Math.random()*-6, l: 1 });
        document.getElementById('dash-status-badge').textContent = '🚀 Turbo Boost! Melaju ke gerbang berikutnya...';
        setTimeout(() => document.getElementById('dash-gate-panel').classList.add('hidden'), 1200);
      } else {
        sfxNo();
        exp.className = 'p-3 rounded-2xl text-xs sm:text-sm font-semibold bg-rose-500/20 text-rose-200 shake';
        exp.textContent = `❌ Salah! Karakter masih tertahan. Penjelasan: ${dState.q.explanation}`;
      }
    }
    function dashLoop() {
      const c = document.getElementById('dash-canvas'), ctx = c.getContext('2d');
      const W = c.width, H = c.height, ground = H - 46;
      const spd = dState.state === 'running' ? (dState.boost > 0 ? 7.5 : 4.2) : 0;
      if (dState.boost > 0) dState.boost--;
      dState.scroll += spd;

      if (dState.state === 'running') {
        dState.gateX -= spd;
        if (dState.gateX <= 170) {
          dState.state = 'locked'; dState.gateX = 170; showDashGateQuestion();
        }
      }
      // Sky & Parallax Hills
      const sky = ctx.createLinearGradient(0, 0, 0, H);
      sky.addColorStop(0, '#0c4a6e'); sky.addColorStop(1, '#0f172a');
      ctx.fillStyle = sky; ctx.fillRect(0, 0, W, H);
      ctx.fillStyle = 'rgba(255,255,255,0.18)';
      for (let i = 0; i < 4; i++) {
        const cx = ((i * 220) - (dState.scroll * 0.25)) % (W + 180);
        ctx.beginPath(); ctx.arc(cx < -80 ? cx + W + 180 : cx, 50 + (i%2)*25, 22, 0, Math.PI*2); ctx.fill();
      }
      // Ground
      ctx.fillStyle = '#1e293b'; ctx.fillRect(0, ground, W, 46);
      ctx.fillStyle = '#38bdf8'; ctx.fillRect(0, ground, W, 4);

      // Gate Barrier
      ctx.fillStyle = dState.state === 'locked' ? '#f59e0b' : '#ef4444';
      ctx.fillRect(dState.gateX, ground - 95, 22, 95);
      ctx.fillStyle = '#fff'; ctx.font = '18px sans-serif'; ctx.textAlign = 'center';
      ctx.fillText('🔒', dState.gateX + 11, ground - 52);

      // Runner Avatar
      const bob = dState.state === 'running' ? Math.sin(Date.now() * 0.018) * 6 : 0;
      ctx.font = '38px sans-serif'; ctx.textAlign = 'center';
      ctx.fillText('🧑‍🔬', 110, ground - 16 + bob);

      // Particles
      for (let i = dState.particles.length - 1; i >= 0; i--) {
        const p = dState.particles[i]; p.x += p.vx; p.y += p.vy; p.vy += 0.25; p.l -= 0.03;
        if (p.l <= 0) { dState.particles.splice(i, 1); continue; }
        ctx.globalAlpha = p.l; ctx.fillStyle = '#4ade80'; ctx.fillRect(p.x, p.y, 6, 6);
      }
      ctx.globalAlpha = 1;
      activeRAF = requestAnimationFrame(dashLoop);
    }

    // ================= GAME 2: ALCHEMY LAB MATCH =================
    let alcCombo = 1, alcQ = null;
    function initAlchemyGame() { alcCombo = 1; document.getElementById('alc-combo').textContent = 'x1'; nextAlchemyQ(); }
    function nextAlchemyQ() {
      const pool = getFilteredQuestions();
      alcQ = pool[Math.floor(Math.random() * pool.length)];
      document.getElementById('alc-q-text').textContent = alcQ.question;
      document.getElementById('alc-exp-box').classList.add('hidden');
      const cols = ['from-sky-500 to-blue-600', 'from-fuchsia-500 to-purple-600', 'from-amber-500 to-orange-500', 'from-rose-500 to-pink-600'];
      document.getElementById('alc-orbs').innerHTML = alcQ.options.map((o, i) =>
        `<button onclick="mixAlchemyOrb(${i})" class="btn-arcade bg-gradient-to-r ${cols[i]} text-white font-bold py-3 px-4 rounded-2xl text-xs sm:text-sm">
          🧪 ${o}
        </button>`).join('');
    }
    function mixAlchemyOrb(idx) {
      const exp = document.getElementById('alc-exp-box'); exp.classList.remove('hidden');
      const liq = document.getElementById('alc-liquid');
      if (idx === alcQ.correctIndex) {
        sfxOk(); alcCombo = Math.min(3, alcCombo + 1);
        document.getElementById('alc-combo').textContent = `x${alcCombo}`;
        liq.style.background = 'linear-gradient(to top, #10b981, #38bdf8)';
        document.getElementById('alc-status').textContent = 'Reaksi Sempurna! ✨';
        exp.className = 'p-3.5 rounded-2xl text-xs sm:text-sm font-semibold bg-emerald-500/20 text-emerald-200';
        exp.textContent = `✅ Benar! ${alcQ.explanation}`;
        addReward(10 * alcCombo, 8, `Combo x${alcCombo}!`);
        setTimeout(nextAlchemyQ, 1300);
      } else {
        sfxNo(); alcCombo = 1;
        document.getElementById('alc-combo').textContent = 'x1';
        liq.style.background = 'linear-gradient(to top, #e11d48, #f97316)';
        document.getElementById('alc-status').textContent = 'Ramuan Gagal! 💥';
        exp.className = 'p-3.5 rounded-2xl text-xs sm:text-sm font-semibold bg-rose-500/20 text-rose-200 shake';
        exp.textContent = `❌ Salah! Penjelasan: ${alcQ.explanation}`;
      }
    }

    // ================= GAME 3: CHEM SNAKE =================
    let snake = [], sDir = {x:1,y:0}, sScore = 0, sLives = 3, sQ = null, sFoods = [];
    const GRID = 14, ORB_COLS = ['#38bdf8','#facc15','#f472b6','#fb923c'];
    function setSnakeDir(x, y) { if (x !== -sDir.x || y !== -sDir.y) sDir = {x, y}; }
    window.addEventListener('keydown', e => {
      if (!document.getElementById('view-snake').classList.contains('hidden')) {
        if (e.key==='ArrowUp'||e.key==='w') setSnakeDir(0,-1);
        if (e.key==='ArrowDown'||e.key==='s') setSnakeDir(0,1);
        if (e.key==='ArrowLeft'||e.key==='a') setSnakeDir(-1,0);
        if (e.key==='ArrowRight'||e.key==='d') setSnakeDir(1,0);
      }
    });
    function initSnakeGame() {
      fitCanvas('snake-canvas');
      snake = [{x:5,y:7},{x:4,y:7},{x:3,y:7}]; sDir = {x:1,y:0}; sScore = 0; sLives = 3;
      document.getElementById('snake-score').textContent = '0';
      document.getElementById('snake-lives').textContent = '❤️❤️❤️';
      loadSnakeQ();
      snakeInterval = setInterval(snakeTick, 190);
    }
    function loadSnakeQ() {
      const pool = getFilteredQuestions();
      sQ = pool[Math.floor(Math.random() * pool.length)];
      document.getElementById('snake-q').textContent = sQ.question;
      document.getElementById('snake-legend').innerHTML = sQ.options.map((o, i) =>
        `<div class="bg-slate-800 px-2 py-1 rounded-lg truncate" style="color:${ORB_COLS[i]}">${['A','B','C','D'][i]}: ${o}</div>`).join('');
      sFoods = [0,1,2,3].map(i => ({ idx: i, x: Math.floor(Math.random()*GRID), y: Math.floor(Math.random()*GRID) }));
    }
    function snakeTick() {
      const head = { x: (snake[0].x + sDir.x + GRID) % GRID, y: (snake[0].y + sDir.y + GRID) % GRID };
      snake.unshift(head);
      const hit = sFoods.find(f => f.x === head.x && f.y === head.y);
      if (hit) {
        if (hit.idx === sQ.correctIndex) {
          sfxOk(); sScore += 15; document.getElementById('snake-score').textContent = sScore;
          addReward(15, 10, 'Orb Benar!'); loadSnakeQ();
        } else {
          sfxNo(); sLives--; snake.pop();
          document.getElementById('snake-lives').textContent = '❤️'.repeat(Math.max(0, sLives));
          openModal('❌ Orb Salah!', `<p>${sQ.explanation}</p>`);
          if (sLives <= 0) { clearInterval(snakeInterval); initSnakeGame(); return; }
          loadSnakeQ();
        }
      } else snake.pop();
      drawSnake();
    }
    function drawSnake() {
      const c = document.getElementById('snake-canvas'), ctx = c.getContext('2d'), cs = c.width / GRID;
      ctx.fillStyle = '#020617'; ctx.fillRect(0, 0, c.width, c.height);
      sFoods.forEach(f => {
        ctx.fillStyle = ORB_COLS[f.idx];
        ctx.beginPath(); ctx.arc(f.x*cs + cs/2, f.y*cs + cs/2, cs*0.42, 0, Math.PI*2); ctx.fill();
        ctx.fillStyle = '#020617'; ctx.font = `bold ${Math.floor(cs*0.48)}px sans-serif`;
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(['A','B','C','D'][f.idx], f.x*cs + cs/2, f.y*cs + cs/2);
      });
      snake.forEach((s, i) => {
        ctx.fillStyle = i === 0 ? '#4ade80' : '#16a34a';
        ctx.fillRect(s.x*cs + 2, s.y*cs + 2, cs - 4, cs - 4);
      });
    }

    // ================= GAME 4: CHEM MEMORY FLIP =================
    let memFlipped = [], memMoves = 0, memMatches = 0, memLock = false;
    function initMemoryGame() {
      const pool = getFilteredQuestions().filter(q => q.pairLeft && q.pairRight).slice(0, 6);
      const src = pool.length >= 3 ? pool : db.questions.filter(q => q.pairLeft && q.pairRight).slice(0, 6);
      let cards = [];
      src.forEach((q, idx) => {
        cards.push({ pid: idx, text: q.pairLeft, exp: q.explanation });
        cards.push({ pid: idx, text: q.pairRight, exp: q.explanation });
      });
      cards.sort(() => Math.random() - 0.5);
      memFlipped = []; memMoves = 0; memMatches = 0; memLock = false;
      document.getElementById('mem-moves').textContent = '0';
      document.getElementById('mem-matches').textContent = '0';
      document.getElementById('mem-grid').innerHTML = cards.map((c, i) => `
        <div class="mem-card h-24 sm:h-28" data-idx="${i}" data-pid="${c.pid}" onclick="flipMemCard(this, '${c.exp.replace(/'/g,"\\'")}')">
          <div class="mem-inner">
            <div class="mem-face mem-back text-2xl font-bold text-white">🧪</div>
            <div class="mem-face mem-front text-xs sm:text-sm font-bold text-sky-200">${c.text}</div>
          </div>
        </div>`).join('');
    }
    function flipMemCard(el, exp) {
      if (memLock || el.classList.contains('flipped') || el.classList.contains('matched')) return;
      sfxFlip(); el.classList.add('flipped'); memFlipped.push({ el, exp });
      if (memFlipped.length === 2) {
        memMoves++; document.getElementById('mem-moves').textContent = memMoves;
        const [a, b] = memFlipped;
        if (a.el.dataset.pid === b.el.dataset.pid) {
          sfxOk(); a.el.classList.add('matched'); b.el.classList.add('matched');
          memMatches++; document.getElementById('mem-matches').textContent = memMatches;
          addReward(15, 10, 'Pasangan Cocok!'); memFlipped = [];
          toast(`✅ ${exp}`);
        } else {
          memLock = true; sfxNo();
          setTimeout(() => { a.el.classList.remove('flipped'); b.el.classList.remove('flipped'); memFlipped = []; memLock = false; }, 750);
        }
      }
    }

    // ================= GAME 5: ASTRO-CHEM SHOOTER =================
    let shX = 200, shBullets = [], shAsts = [], shScore = 0, shQ = null;
    function initShooterGame() {
      fitCanvas('shooter-canvas');
      shX = document.getElementById('shooter-canvas').width / 2;
      shBullets = []; shScore = 0; document.getElementById('sh-score').textContent = '0';
      loadShooterQ(); shooterLoop();
    }
    function loadShooterQ() {
      const c = document.getElementById('shooter-canvas'), pool = getFilteredQuestions();
      shQ = pool[Math.floor(Math.random() * pool.length)];
      document.getElementById('sh-q').textContent = shQ.question;
      document.getElementById('sh-legend').innerHTML = shQ.options.map((o, i) =>
        `<div class="truncate" style="color:${ORB_COLS[i]}">${['A','B','C','D'][i]}: ${o}</div>`).join('');
      shAsts = [0,1,2,3].map(i => ({ idx: i, x: (c.width/5)*(i+1), y: -30 - i*35, vy: 0.7 + Math.random()*0.4 }));
    }
    document.getElementById('shooter-canvas').addEventListener('pointermove', e => {
      const r = e.target.getBoundingClientRect(); shX = e.clientX - r.left;
    });
    document.getElementById('shooter-canvas').addEventListener('pointerdown', () => {
      sfxShoot(); shBullets.push({ x: shX, y: document.getElementById('shooter-canvas').height - 52 });
    });
    window.addEventListener('keydown', e => {
      if (!document.getElementById('view-shooter').classList.contains('hidden')) {
        if (e.key === 'ArrowLeft') shX = Math.max(24, shX - 22);
        if (e.key === 'ArrowRight') shX = Math.min(document.getElementById('shooter-canvas').width - 24, shX + 22);
        if (e.key === ' ') { e.preventDefault(); sfxShoot(); shBullets.push({ x: shX, y: document.getElementById('shooter-canvas').height - 52 }); }
      }
    });
    function shooterLoop() {
      const c = document.getElementById('shooter-canvas'), ctx = c.getContext('2d');
      const W = c.width, H = c.height;
      ctx.fillStyle = '#020617'; ctx.fillRect(0, 0, W, H);
      // Ship
      ctx.font = '32px sans-serif'; ctx.textAlign = 'center'; ctx.fillText('🚀', shX, H - 20);
      // Bullets
      ctx.fillStyle = '#38bdf8';
      for (let i = shBullets.length - 1; i >= 0; i--) {
        const b = shBullets[i]; b.y -= 7; ctx.fillRect(b.x - 2, b.y, 4, 12);
        if (b.y < 0) shBullets.splice(i, 1);
      }
      // Asteroids
      for (let i = shAsts.length - 1; i >= 0; i--) {
        const a = shAsts[i]; a.y += a.vy;
        ctx.fillStyle = ORB_COLS[a.idx];
        ctx.beginPath(); ctx.arc(a.x, a.y, 22, 0, Math.PI*2); ctx.fill();
        ctx.fillStyle = '#020617'; ctx.font = 'bold 16px sans-serif'; ctx.textBaseline = 'middle';
        ctx.fillText(['A','B','C','D'][a.idx], a.x, a.y);
        if (a.y > H + 25) a.y = -30;
        for (let j = shBullets.length - 1; j >= 0; j--) {
          const b = shBullets[j];
          if (Math.hypot(b.x - a.x, b.y - a.y) < 24) {
            shBullets.splice(j, 1);
            if (a.idx === shQ.correctIndex) {
              sfxOk(); shScore += 20; document.getElementById('sh-score').textContent = shScore;
              addReward(20, 12, 'Asteroid Hancur!'); loadShooterQ(); break;
            } else {
              sfxNo(); openModal('❌ Asteroid Salah!', `<p>${shQ.explanation}</p>`); loadShooterQ(); break;
            }
          }
        }
      }
      activeRAF = requestAnimationFrame(shooterLoop);
    }

    // INIT
    loadDB();
  </script>
</body>
</html>
