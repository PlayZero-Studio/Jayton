const WebSocket = require('ws');

const socket = new WebSocket('ws://localhost:8765');

socket.on('open', () => {
    console.log('[CONECTADO] Enlace con Python establecido.');
});

socket.on('message', (data) => {
    
    console.log(`[NUEVO LOG]: ${data}`);
});

socket.on('error', (error) => {
    console.error('[ERROR]: No se pudo conectar. ¿Está corriendo el script de Python?');
});

socket.on('close', () => {
    console.log('[DESCONECTADO] Se perdió la conexión con el servidor.');
});