# megabox_client.py
# requests 기반으로 '잔여좌석 조회'를 시도하는 모듈.
# **중요**: 실제 엔드포인트/파라미터는 반드시 개발자도구 Network 탭에서 확인하여 수정하세요.
import requests
from typing import Dict, Any

BASE = "https://www.megabox.co.kr"  # 필요시 모바일 도메인(m.megabox.co.kr) 사용

class MegaboxClient:
    def __init__(self, config: Dict[str, Any]):
        self.session = requests.Session()
        self.config = config
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (compatible; megabox-autobook/1.0)",
            "Accept": "application/json, text/javascript, */*; q=0.01"
        })

    def get_show_list(self):
        # TODO: 개발자도구에서 실제 XHR 엔드포인트와 파라미터를 확인해 여기를 바꾸세요.
        # 예시(실제 동작 보장 아님):
        url = BASE + "/booking/selectBokdList.do"
        params = {
            "brchNo": self.config["theater_code"],
            "movieNo": self.config["movie_code"],
            "showDate": self.config["show_date"]
        }
        resp = self.session.get(url, params=params, timeout=10)
        resp.raise_for_status()
        try:
            return resp.json()
        except ValueError:
            # 비 JSON 응답일 때 (HTML 등) — 필요한 경우 파싱 로직 추가
            return {"raw": resp.text}

    def find_available_show(self):
        data = self.get_show_list()
        # 실제 응답 구조에 맞추어 아래를 구현하세요.
        # 예시: data 내부의 movieFormList 같은 리스트에서 startTime, remainSeatCnt 체크
        for item in data.get("movieFormList", []):
            if item.get("startTime") == self.config["start_time"]:
                remain = int(item.get("remainSeatCnt", 0))
                if remain > 0:
                    return item
        return None
