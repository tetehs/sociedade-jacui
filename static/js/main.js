document.documentElement.classList.add("js");

const navToggle = document.querySelector("[data-nav-toggle]");
const navMenu = document.querySelector("[data-nav-menu]");

if (navToggle && navMenu) {
  navToggle.addEventListener("click", () => {
    const expanded = navToggle.getAttribute("aria-expanded") === "true";
    navToggle.setAttribute("aria-expanded", String(!expanded));
    navMenu.classList.toggle("is-open", !expanded);
  });
}

document.querySelectorAll("form[data-endpoint]").forEach((form) => {
  const help = form.querySelector("[aria-live]");
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const fields = Array.from(form.querySelectorAll("input, select, textarea"));
    let firstInvalid = null;

    fields.forEach((field) => {
      const valid = field.checkValidity();
      field.setAttribute("aria-invalid", String(!valid));
      if (!valid && !firstInvalid) {
        firstInvalid = field;
      }
    });

    if (firstInvalid) {
      if (help) {
        firstInvalid.setAttribute("aria-describedby", help.id);
        help.textContent = "Confira o campo destacado antes de continuar.";
      }
      firstInvalid.focus();
      return;
    }

    if (!form.dataset.endpoint) {
      if (help) {
        help.textContent =
          "Nenhuma mensagem foi enviada: o canal de e-mail oficial aguarda confirmação com a diretoria da SOJAPA. Enquanto isso, fale pelo Instagram @sociedade_jacui.";
      }
    }
  });
});

/* Cinemagraph natural da Ponte do Fandango sobre o Rio Jacuí (sem distorção da foto) */
function iniciarCinemagraphRio() {
  const hero = document.querySelector("[data-river-hero]");
  if (!hero) return;

  const canvas = hero.querySelector(".hero-river__canvas");
  const toggleBtn = hero.querySelector("[data-river-toggle]");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  if (!canvas || reducedMotion.matches) return;

  const gl = canvas.getContext("webgl", { alpha: false, antialias: false, powerPreference: "low-power" });
  if (!gl) {
    if (toggleBtn) toggleBtn.hidden = true;
    return;
  }

  const vsSource = `
    attribute vec2 aPos;
    varying vec2 vScreenUv;
    void main() {
      vScreenUv = vec2(aPos.x * 0.5 + 0.5, 0.5 - aPos.y * 0.5);
      gl_Position = vec4(aPos, 0.0, 1.0);
    }
  `;

  const fsSource = `
    precision highp float;
    varying vec2 vScreenUv;
    uniform sampler2D uPhoto;
    uniform sampler2D uMask;
    uniform vec2 uCoverScale;
    uniform vec2 uCoverOffset;
    uniform float uTime;

    float hash21(vec2 p) {
      p = fract(p * vec2(127.1, 311.7));
      p += dot(p, p + 34.23);
      return fract(p.x * p.y);
    }

    float vnoise(vec2 p) {
      vec2 i = floor(p);
      vec2 f = fract(p);
      vec2 u = f * f * (3.0 - 2.0 * f);
      float a = hash21(i);
      float b = hash21(i + vec2(1.0, 0.0));
      float c = hash21(i + vec2(0.0, 1.0));
      float d = hash21(i + vec2(1.0, 1.0));
      return mix(mix(a, b, u.x), mix(c, d, u.x), u.y);
    }

    /* Ondulação orgânica FBM com escorço de perspectiva aérea (sem grades senoidais artificiais) */
    float riverSurface(vec2 p, vec2 flow, float t) {
      mat2 rot = mat2(0.80, -0.60, 0.60, 0.80);
      float h = 0.0;
      float amp = 0.52;
      vec2 q = p - flow * t;
      for (int i = 0; i < 4; i++) {
        h += amp * (vnoise(q) - 0.5);
        q = rot * q * 2.05 - flow * (t * 0.65);
        amp *= 0.48;
      }
      return h;
    }

    vec3 sampleSafe(vec2 baseUv, vec2 dispUv) {
      vec2 clamped = clamp(dispUv, vec2(0.002), vec2(0.998));
      vec3 m = texture2D(uMask, clamped).rgb;
      float ok = smoothstep(0.18, 0.48, m.r + m.g);
      return texture2D(uPhoto, mix(baseUv, clamped, ok)).rgb;
    }

    void main() {
      vec2 uv = vScreenUv * uCoverScale + uCoverOffset;
      vec3 baseCol = texture2D(uPhoto, uv).rgb;
      vec3 mask = texture2D(uMask, uv).rgb;
      float upWater = mask.r;
      float downWater = mask.g;
      float foam = mask.b;
      float totalWater = clamp(upWater + downWater, 0.0, 1.0);

      if (totalWater < 0.01) {
        gl_FragColor = vec4(baseCol, 1.0);
        return;
      }

      /* Escala em perspectiva de drone: ondas achatadas na horizontal e menores ao longe */
      float depthScale = mix(2.5, 0.85, clamp((uv.y - 0.33) / 0.67, 0.0, 1.0));
      vec2 wp = vec2(uv.x * 24.0, uv.y * 74.0) * depthScale;

      /* Direção real do fluxo na barragem do Fandango: esquerda (montante) -> direita/baixo (jusante) */
      vec2 flow = mix(vec2(0.85, 0.22), vec2(2.15, 0.56), downWater) * (1.0 + foam * 0.65);

      /* Gradiente de superfície (normais 3D suaves) */
      float eps = 0.14;
      float hC = riverSurface(wp, flow, uTime);
      float hX = riverSurface(wp + vec2(eps, 0.0), flow, uTime);
      float hY = riverSurface(wp + vec2(0.0, eps), flow, uTime);
      vec2 grad = vec2(hX - hC, hY - hC) / eps;

      /* Fluxo dual-phase curto (~10 a 16px máx): correnteza bem visível SEM duplicar pilares! */
      float speed = mix(0.22, 0.42, foam);
      float phA = fract(uTime * speed);
      float phB = fract(uTime * speed + 0.5);
      float blend = abs(2.0 * phA - 1.0);
      vec2 drift = mix(vec2(0.004, 0.001), vec2(0.014, 0.004), downWater) * (1.0 + foam * 0.6);

      float refractAmp = mix(0.0011, 0.0022, downWater) / depthScale;
      vec2 rip = vec2(grad.x, grad.y * 0.45) * refractAmp;

      vec3 colA = sampleSafe(uv, uv - drift * (phA - 0.5) + rip);
      vec3 colB = sampleSafe(uv, uv - drift * (phB - 0.5) + rip * 0.85);
      vec3 waterCol = mix(colA, colB, blend);

      /* Luz natural do céu/sol deslizando sobre as marolas + onda larga contínua */
      float lightSlope = grad.x * 0.42 + grad.y * 0.88;
      float broadSwell = riverSurface(wp * 0.34, flow * 0.8, uTime * 1.1);
      float sheenStrength = mix(0.068, 0.105, downWater) * (1.0 - foam * 0.25);
      vec3 skyTint = vec3(0.93, 0.97, 1.0);
      waterCol += skyTint * ((lightSlope * sheenStrength + broadSwell * 0.048) * totalWater);

      /* Espuma viva correndo na queda da barragem (onde já existe espuma branca real) */
      float baseLum = dot(baseCol, vec3(0.299, 0.587, 0.114));
      float existingFoam = smoothstep(0.45, 0.80, baseLum) * foam;
      if (existingFoam > 0.005) {
        float sprayA = riverSurface(wp * 2.1, flow * 2.2, uTime * 1.6);
        float sprayB = riverSurface(wp * 2.8, flow * 2.6, uTime * 2.1 + 1.7);
        waterCol += vec3((sprayA * 0.11 + sprayB * 0.07) * existingFoam);
      }

      vec3 finalCol = mix(baseCol, clamp(waterCol, 0.0, 1.0), totalWater);
      gl_FragColor = vec4(finalCol, 1.0);
    }
  `;

  function compileShader(type, src) {
    const sh = gl.createShader(type);
    gl.shaderSource(sh, src);
    gl.compileShader(sh);
    if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) {
      gl.deleteShader(sh);
      return null;
    }
    return sh;
  }

  const vs = compileShader(gl.VERTEX_SHADER, vsSource);
  const fs = compileShader(gl.FRAGMENT_SHADER, fsSource);
  if (!vs || !fs) return;

  const prog = gl.createProgram();
  gl.attachShader(prog, vs);
  gl.attachShader(prog, fs);
  gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return;
  gl.useProgram(prog);

  const buf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, -1, 1, 1, -1, 1, 1]), gl.STATIC_DRAW);
  const aPos = gl.getAttribLocation(prog, "aPos");
  gl.enableVertexAttribArray(aPos);
  gl.vertexAttribPointer(aPos, 2, gl.FLOAT, false, 0, 0);

  const uPhoto = gl.getUniformLocation(prog, "uPhoto");
  const uMask = gl.getUniformLocation(prog, "uMask");
  const uCoverScale = gl.getUniformLocation(prog, "uCoverScale");
  const uCoverOffset = gl.getUniformLocation(prog, "uCoverOffset");
  const uTime = gl.getUniformLocation(prog, "uTime");

  function loadTexture(url, unit) {
    return new Promise((resolve, reject) => {
      const img = new Image();
      img.onload = () => {
        const tex = gl.createTexture();
        gl.activeTexture(gl.TEXTURE0 + unit);
        gl.bindTexture(gl.TEXTURE_2D, tex);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img);
        resolve({ tex, width: img.naturalWidth, height: img.naturalHeight });
      };
      img.onerror = reject;
      img.src = url;
    });
  }

  let imgAspect = 1344 / 756;
  const state = {
    inView: true,
    pausedByUser: false,
    rafId: 0,
    lastTs: 0,
    elapsed: 0,
  };

  function syncSize() {
    const rect = hero.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const cw = Math.max(1, Math.round(rect.width * dpr));
    const ch = Math.max(1, Math.round(rect.height * dpr));
    if (canvas.width !== cw || canvas.height !== ch) {
      canvas.width = cw;
      canvas.height = ch;
      gl.viewport(0, 0, cw, ch);
    }
    const boxAspect = cw / ch;
    let sx = 1.0;
    let sy = 1.0;
    let ox = 0.0;
    let oy = 0.0;
    if (boxAspect > imgAspect) {
      sy = imgAspect / boxAspect;
      oy = (1.0 - sy) * 0.50;
    } else {
      sx = boxAspect / imgAspect;
      ox = (1.0 - sx) * 0.54;
    }
    gl.uniform2f(uCoverScale, sx, sy);
    gl.uniform2f(uCoverOffset, ox, oy);
  }

  function renderFrame(ts) {
    state.rafId = 0;
    if (!state.lastTs) state.lastTs = ts;
    const dt = Math.min((ts - state.lastTs) / 1000, 0.05);
    state.lastTs = ts;
    state.elapsed += dt;

    syncSize();
    gl.uniform1f(uTime, state.elapsed);
    gl.drawArrays(gl.TRIANGLES, 0, 6);

    if (state.inView && !state.pausedByUser && !reducedMotion.matches) {
      state.rafId = window.requestAnimationFrame(renderFrame);
    }
  }

  function updateLoop() {
    const shouldRun = state.inView && !state.pausedByUser && !reducedMotion.matches;
    if (shouldRun && !state.rafId) {
      state.lastTs = 0;
      state.rafId = window.requestAnimationFrame(renderFrame);
    } else if (!shouldRun && state.rafId) {
      window.cancelAnimationFrame(state.rafId);
      state.rafId = 0;
    }
  }

  Promise.all([loadTexture(hero.dataset.image + "?v=5", 0), loadTexture(hero.dataset.mask + "?v=5", 1)])
    .then(([photoInfo]) => {
      imgAspect = photoInfo.width / photoInfo.height;
      gl.uniform1i(uPhoto, 0);
      gl.uniform1i(uMask, 1);
      syncSize();
      gl.uniform1f(uTime, 0);
      gl.drawArrays(gl.TRIANGLES, 0, 6);
      hero.classList.add("is-webgl-ready");
      updateLoop();
    })
    .catch(() => {
      if (toggleBtn) toggleBtn.hidden = true;
    });

  if (toggleBtn) {
    toggleBtn.addEventListener("click", () => {
      state.pausedByUser = !state.pausedByUser;
      toggleBtn.setAttribute("aria-pressed", String(state.pausedByUser));
      toggleBtn.textContent = state.pausedByUser ? "Animar rio" : "Pausar rio";
      updateLoop();
    });
  }

  new IntersectionObserver(
    ([entry]) => {
      state.inView = entry.isIntersecting;
      updateLoop();
    },
    { threshold: 0.05 }
  ).observe(hero);

  window.addEventListener("resize", () => {
    syncSize();
    if (!state.rafId) {
      gl.drawArrays(gl.TRIANGLES, 0, 6);
    }
  });
}

iniciarCinemagraphRio();
