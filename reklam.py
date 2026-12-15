import os, random, requests

TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
FORCE = os.environ.get("FORCE") == "true"   # elle çalıştırıldı mı?

MESAJLAR = [
    "📺 YouTube kanalımıza abone ol, yeni videoları kaçırma!\nhttps://www.youtube.com/@Winoratvv",
    "🔥 iddaa'ya üye ol, fırsatlardan ilk sen haberdar ol!\nhttps://www.iddaa.com/uye-ol/305675",
    "📸 Instagram'da bizi takip edin!\nhttps://www.instagram.com/winoratv/",
]

def gonder(metin):
    r = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={"chat_id": CHAT_ID, "text": metin, "disable_web_page_preview": True},
        timeout=30,
    )
    print(r.status_code, r.text)
    r.raise_for_status()

# Elle çalıştırınca önce test mesajı at
if FORCE:
    gonder("✅ Test mesajı: bot çalışıyor.")

gonder(random.choice(MESAJLAR))
