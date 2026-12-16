import {loadTex} from './tex.js';
// si el navegador guardó una página vieja, pide la nueva antes de empezar
const V='18',b=document.querySelector('#boot');const old=document.documentElement.dataset.v!=V&&!location.search.includes('r='+V);if(old)location.replace(location.pathname+'?r='+V);else loadTex(p=>{b.textContent='Abriendo la casa… '+Math.round(p*100)+'%'}).then(()=>new Promise(r=>setTimeout(r,30))).then(()=>import('./main.js')).catch(e=>{console.error(e);b.textContent='No se pudo abrir el juego. Recarga la página.'});
