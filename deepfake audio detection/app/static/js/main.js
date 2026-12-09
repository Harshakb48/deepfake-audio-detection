// app/static/js/main.js
// main.js - UI helpers (meter rendering + form UX)

function lerp(a,b,t){ return a + (b-a)*t; }

// two fixed colors
const COLOR_REAL = 'rgba(25,135,84,0.95)';   // Bootstrap success green
const COLOR_FAKE = 'rgba(220,53,69,0.95)';   // Bootstrap danger red

function getColorForScoreBinary(s){
  // choose red if fake (s >= 0.5), else green
  return (s >= 0.5) ? COLOR_FAKE : COLOR_REAL;
}

function renderMeter(canvasId, score){
  const ctx = document.getElementById(canvasId).getContext('2d');
  const width = document.getElementById(canvasId).width || 400;
  const height = document.getElementById(canvasId).height || 80;
  const isFake = parseFloat(score) >= 0.5;
  const color = isFake ? COLOR_FAKE : COLOR_REAL;
  
  let alpha = 0;
  function draw(){
    ctx.clearRect(0, 0, width, height);

    // background bar
    ctx.fillStyle = '#f1f3f6';
    roundRect(ctx, 0, 10, width, 60, 12);
    ctx.fill();

    // foreground full fill
    ctx.fillStyle = color.replace('0.95', alpha.toFixed(2)); // fade in
    roundRect(ctx, 0, 10, width, 60, 12);
    ctx.fill();

    alpha = Math.min(0.95, alpha + 0.05);
    if(alpha < 0.95) requestAnimationFrame(draw);
  }

  requestAnimationFrame(draw);
}

//   let t = 0;
//   const target = Math.max(0, Math.min(1, parseFloat(score)));

//   function draw(){
//     ctx.clearRect(0,0,width,height);
//     // background bar
//     ctx.fillStyle = '#f1f3f6';
//     roundRect(ctx, 0, 10, width, 60, 12);
//     ctx.fill();

//     // foreground fill width (animated)
//     const cur = lerp(0, target * width, t);

//     // choose binary color based on threshold, but we keep fill proportional
//     const color = getColorForScoreBinary(target);
//     ctx.fillStyle = color;
//     roundRect(ctx, 0, 10, cur, 60, 12);
//     ctx.fill();

//     // no inner text per your earlier request

//     t = Math.min(1, t + 0.04);
//     if(t < 1) requestAnimationFrame(draw);
//   }
//   requestAnimationFrame(draw);
// }

// helper: rounded rectangle path
function roundRect(ctx, x, y, w, h, r){
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}

// small form UX enhancements
document.addEventListener('DOMContentLoaded', function(){
  const form = document.getElementById('uploadForm');
  const loader = document.getElementById('loader');
  const clearBtn = document.getElementById('clearBtn');

  if(form){
    form.addEventListener('submit', function(){
      loader.classList.remove('d-none');
    });
  }
  if(clearBtn){
    clearBtn.addEventListener('click', function(){
      const input = document.getElementById('audio_file');
      if(input) input.value = '';
    });
  }

  // focus audio player if present
 const uploadedAudio = document.getElementById('uploadedAudio');
  if(uploadedAudio){
    setTimeout(()=> {
      try { uploadedAudio.focus(); } catch(e) {}
    }, 250);
  }
});
