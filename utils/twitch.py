import socket
import threading
from utils.twitch_config import *

class TwitchBot:
    def __init__(self):
        self.server = server
        self.port = port
        self.nickname = nickname
        self.token = token
        self.channel = channel
        self.sock = socket.socket()

    def connect(self):
        self.sock.connect((self.server, self.port))
        self.sock.send(f"PASS {self.token}\r\n".encode("utf-8"))
        self.sock.send(f"NICK {self.nickname}\r\n".encode("utf-8"))
        self.sock.send(f"JOIN {self.channel}\r\n".encode("utf-8"))

    def send_message(self, message):
        msg = f"PRIVMSG {self.channel} :{message}\r\n"
        self.sock.send(msg.encode("utf-8"))

    def listen(self, callback):
        def loop():
            while True:
                resp = self.sock.recv(2048).decode("utf-8", errors="ignore")
                if resp.startswith("PING"):
                    self.sock.send("PONG :tmi.twitch.tv\r\n".encode("utf-8"))
                else:
                    parts = resp.split(":", 2)
                    if len(parts) >= 3:
                        username = parts[1].split("!")[0]
                        message = parts[2].strip()
                        callback(username, message)

        thread = threading.Thread(target=loop, daemon=True)
        thread.start()

# Simple wrapper functions expected by run.py
def start_twitch_listener(callback):
    bot = TwitchBot()
    bot.connect()
    bot.listen(callback)
    return bot

def send_twitch_message(bot, message):
    bot.send_message(message)
