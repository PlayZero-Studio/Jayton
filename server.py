# server.py
import asyncio
import websockets

async def enviar_logs(websocket):
    print("🚀 Node.js se ha conectado")
    count = 1
    try:
        while True:
            mensaje = f"Log número {count} desde Python"
            await websocket.send(mensaje)
            print(f"Enviado: {mensaje}")
            count += 1
            await asyncio.sleep(1)
    except websockets.exceptions.ConnectionClosed:
        print("❌ Node.js se desconectó")

async def main():
    async with websockets.serve(enviar_logs, "localhost", 8765):
        await asyncio.Future()  # Mantiene el servidor activo

if __name__ == "__main__":
    asyncio.run(main())