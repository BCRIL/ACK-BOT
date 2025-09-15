import os
import requests
from bs4 import BeautifulSoup

DISCORD_WEBHOOK = os.environ.get("DISCORD_WEBHOOK")

friends = ["BCRIL", "UmbreonFeetPics", "Alberto", "ルイスVi", "S6xto"]

def get_last_game(summoner):
    url = f"https://www.op.gg/summoners/euw/{summoner.replace(' ', '%20')}"
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    match = soup.select_one(".game-item")
    if not match:
        return None

    result = "Victoria ✅" if "win" in match.get("class", []) else "Derrota ❌"
    champ = match.select_one(".champion img")["alt"] if match.select_one(".champion img") else "Desconocido"
    kda = match.select_one(".k-d-a").text.strip() if match.select_one(".k-d-a") else ""
    game_id = match.get("data-game-id", None)

    return {
        "summoner": summoner,
        "result": result,
        "champ": champ,
        "kda": kda,
        "game_id": game_id
    }

def send_to_discord(game):
    embed = {
        "embeds": [{
            "title": f"{game['summoner']} jugó con {game['champ']}",
            "description": f"{game['result']}\nKDA: {game['kda']}",
            "color": 3066993 if "Victoria" in game['result'] else 15158332
        }]
    }
    requests.post(DISCORD_WEBHOOK, json=embed, timeout=10)

if __name__ == "__main__":
    for friend in friends:
        try:
            game = get_last_game(friend)
            if game:
                send_to_discord(game)
                print(f"✅ Reportada partida de {friend}")
        except Exception as e:
            print(f"⚠️ Error con {friend}: {e}")
