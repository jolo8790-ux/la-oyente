import {loadTex} from './tex.js';
const b=document.querySelector('#boot');loadTex(p=>{b.textContent='Abriendo la casa… '+Math.round(p*100)+'%'}).then(()=>new Promise(r=>setTimeout(r,30))).then(()=>import('./main.js')).catch(e=>{console.error(e);b.textContent='No se pudo abrir el juego. Recarga la página.'});
