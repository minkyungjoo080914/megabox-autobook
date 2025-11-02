# selenium_bot.py
# Selenium을 사용해 로그인 → 상영 페이지 이동 → 좌석 선택 → 결제 전 화면까지 진행
# 결제 자동화는 기본적으로 비활성화(권장). 'stop_before_payment' 옵션을 확인하세요.
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

class SeleniumBot:
    def __init__(self, config):
        options = webdriver.ChromeOptions()
        if config.get("headless"):
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        # 필요시 user-data-dir 등 세션 유지 옵션 추가 고려
        self.driver = webdriver.Chrome(ChromeDriverManager().install(), options=options)
        self.wait = WebDriverWait(self.driver, 15)
        self.config = config

    def login(self):
        # 로그인 페이지 및 셀렉터는 반드시 현재 페이지에 맞춰 수정하세요.
        self.driver.get("https://m.megabox.co.kr/login")
        # 아래 ID/CSS 선택자는 예시입니다. 실제 로그인 폼의 name/id/class로 교체하세요.
        try:
            self.wait.until(EC.presence_of_element_located((By.ID, "userId"))).send_keys(self.config["username"])
            self.driver.find_element(By.ID, "userPw").send_keys(self.config["password"])
            self.driver.find_element(By.CSS_SELECTOR, "button.loginBtn").click()
            time.sleep(2)
        except Exception as e:
            print('로그인 폼 셀렉터를 확인하세요:', e)
            raise

    def go_booking_page(self, theater_code, movie_code):
        # 예시 URL; 실제 패턴은 브라우저에서 확인 후 교체하세요.
        booking_url = f"https://m.megabox.co.kr/re/WebApp/booking/?brchNo={theater_code}&movieNo={movie_code}&showDate={self.config['show_date']}"
        self.driver.get(booking_url)
        time.sleep(2)

    def pick_any_seat_and_book(self):
        # 좌석맵 셀렉터는 사이트에 따라 매우 다릅니다 — 반드시 Elements 탭에서 확인하세요.
        try:
            seats = self.wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".seat.available")))
        except Exception as e:
            print('좌석맵 셀렉터를 확인하세요:', e)
            return False

        if not seats:
            return False

        seats[0].click()
        time.sleep(0.5)

        # 예매 진행 버튼 셀렉터 — 실제 버튼에 맞춰 변경
        try:
            proceed_btn = self.driver.find_element(By.CSS_SELECTOR, "button.proceed")
            proceed_btn.click()
        except Exception as e:
            print('진행 버튼 셀렉터를 확인하세요:', e)
            return False

        # 여기서 결제 페이지로 이동 — 결제 자동화는 권장하지 않음.
        # config에 stop_before_payment=True이면 결제 입력 직전에서 멈추게 구현.
        return True

    def close(self):
        try:
            self.driver.quit()
        except:
            pass
