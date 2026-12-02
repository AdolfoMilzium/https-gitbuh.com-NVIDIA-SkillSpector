import * as THREE from 'three';
import { crearRuta } from './ruta.js';
import { crearParedes } from './paredes.js';
import { crearAnillos, crearParticulas, crearLineasVelocidad, crearLuzFinal } from './ambiente.js';
import { crearPost } from './post.js';
import { clamp, suave, amortiguar, luminancia, esMovil } from './utilidades.js';

/**
 * Túnel como FONDO de una página o aplicación propia (un test, un formulario, una landing con pasos…).
 * La página decide a qué «estación» del túnel va con `irA(i)`: la cámara vuela y se frena allí.
 * Se incrusta en un solo .html (ver scripts/fondo-tunel.mjs) y se expone como `TunelFondo.iniciar(...)`.
 */
export function iniciar({ canvas, colores, arquetipo = 'neon', semilla = 7, estaciones = 8, reducido = false, desplazamiento = 0 }) {
  const movil = esMovil();
  const datos = { escenario: { arquetipo, semilla }, marca: { colores }, capitulos: Array.from({ length: estaciones }, () => ({})) };
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance' });
  renderer.toneMapping = THREE.NeutralToneMapping;
  renderer.setClearColor(0x000000, 1);
  const escena = new THREE.Scene();
  const ruta = crearRuta(datos);
  const camara = new THREE.PerspectiveCamera(58, 1, 0.1, 600);
  escena.add(camara);
  const kLuz = 1.15 - 0.6 * Math.min(1, luminancia(colores.acento) * 1.2);
  const paredes = crearParedes(datos, ruta, null); escena.add(paredes.malla);
  const anillos = crearAnillos(datos, ruta, kLuz); escena.add(anillos.mesh);
  const particulas = crearParticulas(datos, ruta, movil); escena.add(particulas.puntos);
  const lineas = crearLineasVelocidad(datos, movil); camara.add(lineas.lineas);
  const luz = crearLuzFinal(datos, ruta); escena.add(luz.malla);
  const post = crearPost(renderer, escena, camara, datos, { reducido, movil, fijarCalidad: false });

  const e = { p: ruta.sCap[0], pObj: ruta.sCap[0], u: ruta.scrollAU(ruta.sCap[0]), vel: 0, empuje: 0, rec: 0, mx: 0, my: 0, cx: 0, cy: 0, roll: 0, t: 0 };
  addEventListener('pointermove', (ev) => { e.mx = (ev.clientX / innerWidth - 0.5) * 2; e.my = (ev.clientY / innerHeight - 0.5) * 2; }, { passive: true });
  // En pantallas anchas el túnel se desplaza hacia un lado (el contenido ocupa el otro): `desplazamiento` = fracción del ancho
  function medida() {
    const W = innerWidth, H = innerHeight;
    renderer.setSize(W, H, false); camara.aspect = W / H;
    if (desplazamiento && W >= 1100 && W / H > 1.3) camara.setViewOffset(W, H, -desplazamiento * W, 0, W, H); else camara.clearViewOffset();
    camara.updateProjectionMatrix(); post.redimensionar();
  }
  addEventListener('resize', medida); medida();

  const P = new THREE.Vector3(), L = new THREE.Vector3(), D = new THREE.Vector3(), R = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0);
  function poner(dt) {
    const u = clamp(e.u, 0, 0.995);
    ruta.curva.getPointAt(u, P); ruta.curva.getPointAt(Math.min(u + 0.028, 1), L);
    D.subVectors(L, P).normalize(); R.crossVectors(D, up).normalize();
    const k = reducido ? 0 : 1;
    e.cx = amortiguar(e.cx, e.mx * 0.7 * k, 2.5, dt); e.cy = amortiguar(e.cy, e.my * 0.45 * k, 2.5, dt);
    camara.position.copy(P).addScaledVector(R, e.cx).addScaledVector(up, -e.cy + Math.sin(e.t * 0.6) * 0.12 * k);
    camara.up.copy(up); camara.lookAt(L);
    ruta.curva.getTangentAt(Math.min(u + 0.012, 1), L);
    e.roll = amortiguar(e.roll, clamp(L.dot(R) * 2.2, -0.12, 0.12) * k, 2, dt);
    camara.rotateZ(-e.roll); camara.updateMatrixWorld();
  }

  let previo = performance.now(), vivo = true;
  function cuadro(ahora) {
    if (!vivo) return;
    requestAnimationFrame(cuadro);
    if (document.hidden) { previo = ahora; return; }
    const dt = Math.min((ahora - previo) / 1000, 0.1); previo = ahora; e.t += dt;
    e.p = amortiguar(e.p, e.pObj, 2.1, dt);                 // el vuelo entre estaciones
    const antes = e.u; e.u = ruta.scrollAU(e.p);
    const dist = Math.abs(e.u - antes) * ruta.largo; e.rec += dist;
    e.empuje = amortiguar(e.empuje, 0, 1.2, dt);
    e.vel = amortiguar(e.vel, clamp((dt > 0 ? dist / dt / 55 : 0) + e.empuje), 6, dt);
    const vel = reducido ? e.vel * 0.25 : e.vel;
    poner(dt);
    const fu = post.final.uniforms; fu.uBlur.value = 0; fu.uSpeed.value = vel; fu.uTime.value = e.t % 100;
    paredes.uniformes.uTime.value = e.t; paredes.uniformes.uSpeed.value = vel;
    particulas.uniformes.uTime.value = e.t; particulas.uniformes.uSpeed.value = vel; particulas.uniformes.uPx.value = renderer.getPixelRatio();
    lineas.uniformes.uOffset.value = e.rec * 1.2; lineas.uniformes.uSpeed.value = reducido ? 0 : vel;
    anillos.actualizar(e.t, vel);
    luz.uniformes.uI.value = suave(0.5, 0.97, e.u) * 0.95; luz.uniformes.uTime.value = e.t; luz.malla.quaternion.copy(camara.quaternion);
    post.medir(dt); post.compositor.render(dt);
  }
  requestAnimationFrame(cuadro);

  return {
    /** Vuela a la estación i (0 = entrada, estaciones-1 = la luz del final). */
    irA(i, inmediato = false) { e.pObj = ruta.sCap[clamp(i, 0, estaciones - 1)]; if (inmediato) e.p = e.pObj; },
    /** Empujón de velocidad (por ejemplo mientras se «prepara» un resultado). */
    impulso(f = 1) { e.empuje = Math.max(e.empuje, f); },
    estaciones, destruir() { vivo = false; },
    get u() { return e.u; },
  };
}
