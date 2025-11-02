# main.py
# 폴링 루프를 돌며 잔여 좌석 발견 시 Selenium으로 예매 시도.
import json
import time
from megabox_client import MegaboxClient
from selenium_bot import SeleniumBot

with open("config.json", "r") as f:
    config = json.load(f)

client = MegaboxClient(config)

def run():
    print("자동 예매 시작")
    while True:
        try:
            show = client.find_available_show()
            if show:
                print("좌석 발견! Selenium으로 예매 시도를 시작합니다.")
                bot = SeleniumBot(config)
                try:
                    bot.login()
                    bot.go_booking_page(config["theater_code"], config["movie_code"])
                    ok = bot.pick_any_seat_and_book()
                    if ok:
                        print("좌석 선택 완료 — 결제 전단계에 도달했을 수 있습니다.")
                        if config.get("stop_before_payment", True):
                            print("stop_before_payment=True 이므로 결제 자동화는 수행되지 않습니다. 수동으로 결제하세요.")
                        else:
                            print("결제 자동화 비활성화 권장 — 활성화 상태이면 결제 로직을 추가하세요.")
                    else:
                        print("예매 시도 실패: 좌석 선택 또는 진행 실패")
                finally:
                    bot.close()
                break
            else:
                print("빈 좌석 없음. 다음 폴링까지 대기...")
        except Exception as e:
            print("에러:", e)
        time.sleep(config.get("poll_interval_sec", 5))

if __name__ == "__main__":
    run()
