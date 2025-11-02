# Megabox Auto Booker (실제 티켓팅용 템플릿) — 학습 및 실험 목적
⚠️ **중요 경고**
- 이 프로젝트는 실제 메가박스 웹사이트에서 자동으로 예매 절차(좌석 선택 → 결제 전단계까지)를 수행하도록 설계되어 있습니다.
- 자동 예매는 메가박스의 서비스 약관에 위배될 수 있으며, 계정 정지·IP 차단·법적 문제가 발생할 수 있습니다.
- **결제 정보(카드번호, 비밀번호 등)는 자동화하지 마세요.** 이 코드는 결제 페이지까지 이동하는 것까지만 수행하도록 기본 설정되어 있습니다.
- 본 코드는 교육/연구 목적 및 개인 실험용으로만 사용하세요. 상업적 또는 다수 사용자 대상 자동화는 금지됩니다.

## 구조
```
megabox-autobook/
├─ README.md
├─ requirements.txt
├─ config.sample.json
├─ megabox_client.py
├─ selenium_bot.py
└─ main.py
```

## 사용법 (요약)
1. `config.sample.json`을 복사하여 `config.json`로 만들고 필수 항목을 채우세요.
2. 가상환경을 만들고 의존성 설치:
   ```
   python -m venv venv
   source venv/bin/activate   # Linux / macOS
   venv\Scripts\activate    # Windows
   pip install -r requirements.txt
   ```
3. `python main.py`로 실행하세요. (headless 모드에서 실행하면 브라우저 UI가 보이지 않습니다.)

## 중요한 주의사항
- 실제 사이트 구조(엔드포인트, HTML 셀렉터)는 빈번히 변경됩니다. 개발자도구(Network/Elements)를 열어 직접 확인한 뒤 코드의 주석 영역(“여기 수정”)을 수정해야 합니다.
- 과도한 폴링은 차단 대상입니다. `poll_interval_sec`을 적절히 설정하세요.
- 테스트할 때는 반드시 소규모로, 자신의 계정으로만 실행하세요.
