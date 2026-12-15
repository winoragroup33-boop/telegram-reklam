import os, random, requests

# Her çalışmada gönderme, "ara sıra" olsun (0.6 = %60 ihtimalle gönder)
# if random.random() > 0.6:
    raise SystemExit

TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]   # örn: @kanaladin

MESAJLAR = [
    "📺 YouTube kanalımıza abone ol, yeni videoları kaçırma!\nhttps://www.youtube.com/@Winoratvv",
    "🔥 Bayimize kaydol!\nhttps://www.iddaa.com/uye-ol/305675",
    "🔔 İnstagra'dan takip edin.!\nhttps://www.instagram.com/winoratv/",
]

requests.post(
    f"https://api.telegram.org/bot{9050376822:AAFbwHI6O238KpOMFQy-Clef3D3Jem-YcC8}/sendMessage",
    data={
        "chat_id": CHAT_ID,
        "text": random.choice(MESAJLAR),
        "disable_web_page_preview": True,
    },
    timeout=30,
)
