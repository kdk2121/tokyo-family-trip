"""도쿄 가족여행 일정 중 꼭 챙길 것만 trip.ics 로 만든다.

일정표(index.html)를 고치면 아래 EVENTS 도 같이 고치고 다시 실행:
    python tools/make_ics.py
시간은 한국·일본 모두 UTC+9 라서 UTC 로 바꿔 적는다.
"""
from datetime import datetime, timedelta, timezone
from pathlib import Path

KST = timezone(timedelta(hours=9))
OUT = Path(__file__).resolve().parent.parent / "trip.ics"
PAGE = "https://kdk2121.github.io/tokyo-family-trip/"

# (uid, 시작 "MM-DD HH:MM", 분, 제목, 장소, 설명, 알림(시작 몇 분 전, 없으면 None))
EVENTS = [
    # ---- 출발 전 마감 ----
    ("car-book", "12-16 09:00", 15, "🚗 [도쿄여행] 렌터카 확정 (마감 12/18)", "",
     "12/27 08:00에 반납되는 곳이어야 함 (토요타 富士河口湖店 8~20시 추천).\n"
     "9시에 여는 곳(J넷 등)은 27일 아침 반납 불가 → 무료취소 12/18까지.\n"
     "7~8인승 · 아기 카시트 · 겨울 타이어.", 0),
    ("hotel-fix", "12-17 09:00", 15, "🏨 [도쿄여행] 마루노우치 호텔 인원 고치기 (Trip.com)", "",
     "2실인데 인원이 '성인 2명'으로만 잡혀 있음 → 실제 인원으로 수정.\n"
     "아기 동반 + 아기 침대(ベビーベッド) 요청.\n"
     "결제 통화 확인. 12/18 자동결제 전에.", 0),
    ("deadline-1218", "12-18 09:00", 15, "⏰ [도쿄여행] 오늘 마감: 호텔 자동결제 · 렌터카 무료취소 · MIYA HOUSE", "",
     "· 마루노우치 호텔 Trip.com 자동결제일\n"
     "· 렌터카 무료취소 마지막 날\n"
     "· MIYA HOUSE 에어비앤비 예약 확정 확인 (12/18 전 취소해야 부분 환불)\n"
     "· 호스트에게 요청: 다다미방 이불 · 계단 안전문 · 사우나 문 잠금", 0),
    ("infant-fare", "12-19 10:00", 15, "✈️ [도쿄여행] 유아 항공권·위탁수하물 확인", "",
     "에어서울(가는 편) · 진에어(오는 편) 각각 유아 운임 추가했는지.\n"
     "위탁수하물 미리 구매 (공항에서 사면 더 비쌈) · 유모차·카시트 무료 위탁 규정.", 0),
    ("idp", "12-21 09:00", 15, "🪪 [도쿄여행] 국제운전면허증 발급 (운전할 사람 전원)", "",
     "운전면허시험장 또는 경찰서 민원실 · 여권 · 운전면허증 · 사진.\n"
     "경찰서는 당일 발급되는지 미리 전화로 확인.\n"
     "국제면허가 없으면 일본에서 렌터카를 못 빌림.", 0),
    ("vjw", "12-22 09:00", 15, "📱 [도쿄여행] Visit Japan Web 등록", "",
     "어른 3 + 아기(동반 가족으로) · 입국심사·세관 QR 만들어 캡처해 두기.", 0),
    ("pack", "12-23 20:00", 15, "🧳 [도쿄여행] 출발 전날 챙기기", "",
     "여권 4개 · 국제운전면허증 · Visit Japan Web QR 캡처.\n"
     "내일 12:40 출발 → 인천 T1에 10:40까지.\n"
     "분유 · 보온병 · 기저귀 · 아기 상비약.", 0),
    # ---- D1 12/24 ----
    ("fly-out", "12-24 12:40", 165, "✈️ 에어서울 RS0275 인천 → 나리타 T1", "인천국제공항 제1여객터미널",
     "어른 3 + 아기 · 나리타 15:25 도착 (T1 남쪽 윙).\n"
     "세관 나와서 1층 도착 로비 베이비룸(급탕 있음).", 180),
    ("hilton", "12-24 18:00", 30, "🏨 힐튼 도쿄 체크인", "ヒルトン東京 東京都新宿区西新宿6-6-2",
     "37층 라운지 칵테일 17:30~19:30.", None),
    # ---- D2 12/25 ----
    ("jr-pickup", "12-25 11:00", 30, "🎫 신주쿠역 JR 표 수령 (12/27 복귀표도!)", "JR新宿駅",
     "지정석 발매기 → 티켓 수령 → JR-EAST 열차 예약 → QR 스캔 (승차권·특급권 둘 다).\n"
     "12/27 가와구치코→신주쿠 표도 여기서 같이 뽑기 (가와구치코역에선 못 뽑음).\n"
     "中央西改札 안 베이비 휴게실에서 수유·기저귀.", 30),
    ("fuji-93", "12-25 11:34", 117, "🚆 후지카이유 93호 신주쿠 → 가와구치코", "JR新宿駅",
     "13:31 도착 · 이날 마지막 직통 · 가족 3명 (아기 무료).", 15),
    ("car-pick", "12-25 13:45", 30, "🚗 렌터카 수령 (가와구치코)", "トヨタレンタカー 富士河口湖店",
     "아기 카시트 · 겨울 타이어 확인 · 국제면허 + 한국 면허 + 여권.\n"
     "반납은 12/27 08:00.", None),
    ("bro-pick", "12-25 15:51", 10, "👋 처남 픽업 · 가와구치코역", "河口湖駅",
     "처남: 신주쿠 13:30 かいじ27号 → 오쓰키 14:57 후지산뷰특급 13호 → 15:51 도착.", 20),
    ("miya-in", "12-25 16:00", 30, "🏠 MIYA HOUSE 체크인", "山梨県南都留郡富士河口湖町小立1687-2",
     "열쇠함 셀프 체크인 · 무료 주차 2대.\n"
     "사우나 최고 110℃ — 아기 접근 주의.", None),
    # ---- D3 12/26 ----
    ("yurari", "12-26 16:00", 120, "♨️ 유라리 온천 (꼭 가기)", "富士眺望の湯ゆらり",
     "해 지는 16:30쯤 노천탕에서 후지산 · 10~22시 (마지막 입장 21시).\n"
     "기저귀 찬 아기는 탕에 못 들어감 → 아기 욕조, 어른은 교대.\n"
     "숙소에서 차로 약 20분.", 45),
    # ---- D4 12/27 ----
    ("miya-out", "12-27 07:30", 20, "🏠 MIYA HOUSE 출발 (수유 마치고)", "山梨県南都留郡富士河口湖町小立1687-2",
     "가와구치코역·오쓰키역엔 수유실 없음 · 기저귀는 가와구치코역에서 갈고 타기.", 30),
    ("car-return", "12-27 08:00", 20, "🚗 렌터카 반납 → 걸어서 가와구치코역", "トヨタレンタカー 富士河口湖店",
     "", None),
    ("train-back", "12-27 09:00", 146, "🚆 가와구치코 09:00 → 오쓰키 10:24 환승 → 신주쿠 11:26 (그린석)", "河口湖駅",
     "어른 4 · 가와구치코역은 자동 개찰구 없음 → 승차권을 역무원에게.\n"
     "오쓰키 환승 개찰구엔 승차권만 넣기 (특급권은 넣지 않음).", 15),
    ("nex-buy", "12-27 12:00", 30, "🎫 도쿄역에서 내일 N'EX 표 사기", "JR EAST Travel Service Center 東京駅 丸の内北口",
     "마루노우치 북쪽 출구 개찰구 나와서 왼쪽 · 8:30~19:00.\n"
     "12/28 07:31 N'EX 5호 → 나리타 · 어른 3.", 0),
    ("maru-in", "12-27 15:00", 30, "🏨 마루노우치 호텔 체크인", "丸ノ内ホテル 東京都千代田区丸の内1-6-3",
     "2실 · 아기 침대 요청했는지 확인 · 도시세 현장 결제.", None),
    # ---- D5 12/28 ----
    ("nex-go", "12-28 07:10", 94, "🚆 호텔 07:10 출발 → N'EX 5호 07:31 → 나리타 T1", "東京駅",
     "N'EX 승강장은 지하 5층 総武線 승강장 · 유모차·짐 있으니 여유 있게.\n"
     "제2터미널에 먼저 서고 종점 成田空港역(T1)에서 내리기 · 진에어 T1 북쪽 윙.\n"
     "호텔에서 수유·분유 마치고 출발.", 40),
    ("taxfree", "12-28 08:50", 30, "🧾 면세 환급 키오스크 (짐 맡기기 전!)", "成田空港 第1ターミナル",
     "여권 + 산 물건 전부 가지고 · 영수증 한 장의 물건 중 하나라도 없으면 그 영수증 전체가 안 됨.", 0),
    ("fly-back", "12-28 11:10", 160, "✈️ 진에어 LJ0212 나리타 T1 → 인천", "成田空港 第1ターミナル",
     "13:50 인천 도착.\n출국 심사 후 11번·21번 게이트 근처 베이비룸에서 마지막 수유·기저귀.", 60),
]


def esc(text):
    return (text.replace("\\", "\\\\").replace(";", "\\;")
            .replace(",", "\\,").replace("\n", "\\n"))


def fold(line):
    """75바이트 넘는 줄을 UTF-8 글자 단위로 접는다 (RFC 5545)."""
    out, cur = [], b""
    for ch in line:
        b = ch.encode("utf-8")
        limit = 75 if not out else 74
        if len(cur) + len(b) > limit:
            out.append(cur)
            cur = b""
        cur += b
    out.append(cur)
    return "\r\n ".join(x.decode("utf-8") for x in out)


def utc(dt):
    return dt.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def main():
    stamp = datetime(2026, 12, 15, 12, 0, tzinfo=timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//tokyo-family-trip//ko",
        "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
        "X-WR-CALNAME:도쿄 가족여행 12/24~28", "X-WR-TIMEZONE:Asia/Seoul",
        "REFRESH-INTERVAL;VALUE=DURATION:PT12H", "X-PUBLISHED-TTL:PT12H",
    ]
    for uid, start, minutes, title, loc, desc, alarm in EVENTS:
        st = datetime.strptime("2026-" + start, "%Y-%m-%d %H:%M").replace(tzinfo=KST)
        en = st + timedelta(minutes=minutes)
        body = (desc + "\n\n" if desc else "") + "일정표: " + PAGE
        lines += [
            "BEGIN:VEVENT", f"UID:tokyo2026-{uid}@kdk2121.github.io", f"DTSTAMP:{stamp}",
            f"DTSTART:{utc(st)}", f"DTEND:{utc(en)}", "SUMMARY:" + esc(title),
            "DESCRIPTION:" + esc(body), "URL:" + PAGE,
        ]
        if loc:
            lines.append("LOCATION:" + esc(loc))
        if alarm is not None:
            lines += ["BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(title),
                      "TRIGGER:PT0S" if alarm == 0 else f"TRIGGER:-PT{alarm}M", "END:VALARM"]
        lines.append("END:VEVENT")
    lines.append("END:VCALENDAR")
    OUT.write_bytes(("\r\n".join(fold(x) for x in lines) + "\r\n").encode("utf-8"))
    print(f"{OUT.name}: 일정 {len(EVENTS)}개")


if __name__ == "__main__":
    main()
