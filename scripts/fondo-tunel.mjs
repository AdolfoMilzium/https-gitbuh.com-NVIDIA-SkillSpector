#!/usr/bin/env node
/**
 * Empaqueta el túnel como FONDO para una página o aplicación propia (un test, un formulario, una landing con pasos).
 * Genera un único JS (IIFE, expone `TunelFondo.iniciar(...)`) y, si le das una página con el marcador
 * <!--TUNEL_BUNDLE-->, devuelve esa página con el túnel incrustado (+ una versión «fragmento» para publicarla con enlace).
 * Uso: npm run fondo-tunel -- <pagina-fuente.html>
 */
import fs from 'node:fs';
import path from 'node:path';
import { build } from 'vite';
import { argumentos, RAIZ, colores as c, rel } from './lib/util.mjs';

const { pos } = argumentos();
const fuente = pos[0];
const tmp = path.join(RAIZ, 'motor', '.fondo-tunel');
await build({
  root: RAIZ, configFile: false, logLevel: 'warn',
  build: { outDir: tmp, emptyOutDir: true, minify: true, target: 'es2020', lib: { entry: path.join(RAIZ, 'motor/src/tunel-fondo.js'), name: 'TunelFondo', formats: ['iife'], fileName: () => 'tunel-fondo.js' } },
});
const js = fs.readFileSync(path.join(tmp, 'tunel-fondo.js'), 'utf8').replace(/<\/script/gi, '<\\/script');
console.log(c.ok(`\n  ✔ Túnel empaquetado (${(js.length / 1024).toFixed(0)} KB)`));
if (!fuente) { console.log(c.dim(`  Archivo: ${rel(path.join(tmp, 'tunel-fondo.js'))}  (pásale una página con <!--TUNEL_BUNDLE--> para incrustarlo)\n`)); process.exit(0); }
const src = fs.readFileSync(fuente, 'utf8');
if (!src.includes('<!--TUNEL_BUNDLE-->')) { console.error(c.error('\n  ✖ La página no tiene el marcador <!--TUNEL_BUNDLE-->.\n')); process.exit(1); }
const base = fuente.replace(/\.html$/, '').replace(/-fuente$|\/fuente$/, '');
const completa = src.replace('<!--TUNEL_BUNDLE-->', () => `<script>${js}</script>`); // con función: el JS minificado puede contener «$&», «$1»… que String.replace interpretaría
const salida = path.join(path.dirname(fuente), 'pagina-tunel.html');
fs.writeFileSync(salida, completa);
// fragmento sin <!doctype>/<html>/<head>/<body> (para publicarla como página con enlace)
const head = /<head>([\s\S]*?)<\/head>/.exec(completa), body = /<body[^>]*>([\s\S]*?)<\/body>/.exec(completa);
if (head && body) {
  const titulo = /<title>[\s\S]*?<\/title>/.exec(head[1])?.[0] ?? '';
  const cabeza = head[1].replace(/<meta charset[^>]*>|<meta name="viewport"[^>]*>|<title>[\s\S]*?<\/title>/g, '');
  const frag = path.join(path.dirname(fuente), 'pagina-tunel-artefacto.html');
  fs.writeFileSync(frag, `${titulo}\n${cabeza}\n${body[1]}`);
  console.log(c.ok(`  ✔ ${rel(salida)}  (${(fs.statSync(salida).size / 1048576).toFixed(1)} MB)`) + c.dim(`\n    ${rel(frag)}\n`));
}
