# Quick start: bot de Telegram

Objetivo: crear un bot y hacer que te conteste.

## Requisitos
Una cuenta de Telegram y Python.

## 1. Crear el bot
En Telegram, hablá con **@BotFather**: `/newbot`, elegí un nombre y un usuario que termine en `bot`. Te da un **token**. Es una clave: no la subas a ningún repositorio.

## 2. Probar el token
```bash
export TELEGRAM_BOT_TOKEN=123456:ABC...
curl https://api.telegram.org/bot$TELEGRAM_BOT_TOKEN/getMe
```
Debe responder `"ok": true` y el nombre de tu bot.

## 3. Hola mundo
Escribile cualquier mensaje al bot desde tu cuenta y corré:
```bash
cd interfaces/telegram/ejemplos/bot-eco
python3 telegram_bot.py
```
El bot lee tu mensaje con `getUpdates` y responde "Recibi: ..." con un botón.

## 4. Sin cuenta, contra un simulador
```bash
python3 probar.py
```

## Siguiente paso
`conceptos.md`.
