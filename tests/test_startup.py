"""Exercise SDK setup offline. No polling or provider calls."""
import socket


def test_bot_starts_without_polling(monkeypatch):
    def offline(*args, **kwargs):
        raise AssertionError("Unexpected network connection")

    monkeypatch.setattr(socket.socket, "connect", offline)
    monkeypatch.setenv("GEMINI_API_KEY", "")
    from src import bot
    from telegram.ext import Application

    started = []
    monkeypatch.setattr(bot, "TELEGRAM_BOT_TOKEN", "offline-fixture")
    monkeypatch.setattr(Application, "run_polling",
                        lambda self, **kwargs: started.append(self))
    bot.main()
    assert len(started) == 1
    assert started[0].handlers
