import os
import json
import time
import requests
import numpy as np
import pandas as pd
import yfinance as yf

# ================= الإعدادات =================
BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
STOCKS = {
    "2030": "المصافي",
    "2222": "أرامكو السعودية",
    "2380": "بترو رابغ",
    "2381": "الحفر العربية",
    "2382": "اديس",
    "4030": "البحري",
    "1201": "تكوين",
    "1202": "ميكو",
    "1210": "بي سي آي",
    "1211": "معادن",
    "1301": "أسلاك",
    "1304": "اليمامة للحديد",
    "1320": "أنابيب السعودية",
    "1321": "أنابيب الشرق",
    "1322": "أماك",
    "1323": "يو سي آي سي",
    "1324": "صالح الراشد",
    "2001": "كيمانول",
    "2010": "سابك",
    "2020": "سابك للمغذيات الزراعية",
    "2060": "التصنيع",
    "2090": "جيسكو",
    "2150": "زجاج",
    "2170": "اللجين",
    "2180": "فيبكو",
    "2200": "أنابيب",
    "2210": "نماء للكيماويات",
    "2220": "معدنية",
    "2223": "لوبريف",
    "2240": "صناعات",
    "2250": "المجموعة السعودية",
    "2290": "ينساب",
    "2300": "صناعة الورق",
    "2310": "سبكيم العالمية",
    "2330": "المتقدمة",
    "2350": "كيان السعودية",
    "2360": "الفخارية",
    "3002": "اسمنت نجران",
    "3003": "اسمنت المدينة",
    "3004": "اسمنت الشمالية",
    "3005": "أسمنت أم القرى",
    "3007": "الواحة",
    "3008": "الكثيري",
    "3010": "اسمنت العربية",
    "3020": "أسمنت اليمامة",
    "3030": "اسمنت السعودية",
    "3040": "اسمنت القصيم",
    "3050": "اسمنت الجنوب",
    "3060": "أسمنت ينبع",
    "3080": "اسمنت الشرقية",
    "3090": "اسمنت تبوك",
    "3091": "أسمنت الجوف",
    "3092": "اسمنت الرياض",
    "4143": "تالكو",
    "1212": "استرا الصناعية",
    "1214": "شاكر",
    "1302": "يوان",
    "1303": "الصناعات الكهربائية",
    "2040": "الخزف السعودي",
    "2110": "الكابلات السعودية",
    "2160": "اميانتيت",
    "2320": "البابطين",
    "2370": "مسك",
    "4110": "باتك",
    "4140": "صادرات",
    "4141": "العمران",
    "4142": "كابلات الرياض",
    "4144": "رووم",
    "4145": "او جي سي",
    "4146": "جاز",
    "4147": "سي جي اس",
    "4148": "الوسائل الصناعية",
    "1831": "مهارة",
    "1832": "صدر",
    "1833": "الموارد",
    "1834": "سماسكو",
    "1835": "تمكين",
    "4270": "طباعة وتغليف",
    "6004": "كاتريون",
    "2190": "سيسكو القابضة",
    "4031": "الأرضية",
    "4040": "سابتكو",
    "4260": "بدجت السعودية",
    "4261": "ذيب",
    "4262": "لومي",
    "4263": "سال",
    "4264": "طيران ناس",
    "4265": "شري",
    "1213": "نسيج",
    "2130": "صدق",
    "2340": "ارتيكس",
    "4011": "لازوردي",
    "4012": "الأاصيل",
    "1810": "سيرا",
    "1820": "بان",
    "1830": "لحام للرياضة",
    "4090": "طيبة",
    "4170": "شمس",
    "4250": "جيل عمر",
    "4290": "الخليج للتدريب",
    "4291": "الوطنية للتعليم",
    "4292": "عطاء",
    "6002": "هرفي للأغذية",
    "6012": "ريدان",
    "6013": "التطويرية الغذائية",
    "6014": "التمار",
    "6015": "أمريكانا",
    "6016": "برغرايززر",
    "6017": "جاهز",
    "6018": "الأندية للرياضة",
    "6019": "المسار الشامل",
    "6022": "أرماح",
    "4003": "اكسترا",
    "4008": "ساكو",
    "4050": "ساسكو",
    "4051": "باعظيم",
    "4180": "مجموعة فتيحي",
    "4190": "جرير",
    "4191": "أبو معطي",
    "4192": "السيف غاليري",
    "4193": "نايس ون",
    "4194": "محطة البناء",
    "4200": "الدريس",
    "4240": "سينومي ريتيل",
    "4001": "أسواق العثيم",
    "4006": "اسواق المزرعة",
    "4061": "انعام القابضة",
    "4160": "ثمار",
    "4161": "بن داود",
    "4162": "المنجم",
    "4163": "الدواء",
    "4164": "النهدي",
    "2050": "مجموعة صافولا",
    "2100": "وفرة",
    "2140": "ايان",
    "2270": "سدافكو",
    "2280": "المراعي",
    "2281": "تنمية",
    "2282": "نقى",
    "2283": "المطاحن الأولى",
    "2284": "المطاحن الحديثة",
    "2285": "المطاحن العربية",
    "2286": "المطاحن الرابعة",
    "2287": "انتاج",
    "2288": "نفوذ",
    "4080": "سناد القابضة",
    "6001": "حلواني اخوان",
    "6010": "نادك",
    "6020": "جلكو",
    "6040": "تبوك الزراعية",
    "6050": "الأسماك",
    "6060": "الشرقية سمنة",
    "6070": "الجوف",
    "6090": "جازادكو",
    "4165": "الماجد للعود",
    "2230": "الكيميائية",
    "4002": "المواساة",
    "4004": "دله الصحية",
    "4005": "رعاية",
    "4007": "الحمادي",
    "4009": "السعودي الألماني الصحية",
    "4013": "سليمان الحبيب",
    "4014": "دار المعدات",
    "4017": "فقيه الطبية",
    "4018": "الموسى",
    "4019": "اس ام علي للرعاية الصحية",
    "4021": "المركز الكندي الطبي",
    "2070": "الدوائية",
    "4015": "جمجوم فارما",
    "4016": "أفالون فارما",
    "1010": "الرياض",
    "1020": "الجزيرة",
    "1030": "الاستثمار",
    "1050": "بي اس اف",
    "1060": "الأول",
    "1080": "العربي",
    "1120": "الراجحي",
    "1140": "البلاد",
    "1150": "الإنماء",
    "1180": "الأهلي",
    "1111": "مجموعة تداول",
    "1182": "أملاك",
    "1183": "سهل",
    "2120": "متطورة",
    "4081": "النايفات",
    "4082": "مرنة",
    "4083": "تسهيل",
    "4084": "دراية",
    "4130": "درب السعودية",
    "4280": "المملكة",
    "7200": "ام أي اس",
    "7201": "بحر العرب",
    "7202": "سلوشنز",
    "7203": "علم",
    "7204": "تويي",
    "7205": "دي بي اس",
    "7211": "عزم",
    "7010": "اس تي سي",
    "7020": "اتحاد اتصالات",
    "7030": "زين السعودية",
    "7040": "قو للاتصالات",
    "2080": "الغاز القابضة",
    "2081": "الخريف",
    "2082": "أكوا",
    "2083": "مرافق",
    "2084": "مباهنا",
    "5110": "السعودية للطاقة",
    "4330": "الرياض ريت",
    "4331": "الجزيرة ريت",
    "4332": "جدوى ريت الحرمين",
    "4333": "تعليم ريت",
    "4334": "المعذر ريت",
    "4335": "مشاركة ريت",
    "4337": "العزيزية ريت",
    "4338": "الأهلي ريت 1",
    "4339": "دراية ريت",
    "4340": "الراجحي ريت",
    "4342": "جدوى ريت السعودية",
    "4344": "سدكو كابيتال ريت",
    "4345": "الإنماء ريت للتجزئة",
    "TASI": "مؤشر تاسي"
}

TICKERS = os.getenv("TICKERS", "").split(",") if os.getenv("TICKERS") else [f"{c}.SR" for c in STOCKS if c != "TASI"]
INTERVALS = {"1d": "1y", "15m": "30d"}

LENGTH   = 20
BB_MULT  = 2.0
KC_HIGH, KC_MID, KC_LOW = 1.0, 1.5, 2.0

RETURN_LOOKBACK = 3      
TREND_FAST, TREND_SLOW = 34, 50   
SMALL_MOM_PCT   = 1.5    
YELLOW_MIN_BARS = 2      
SEEN_FILE = "seen_squeeze.json"
MAX_RETRIES = 3
RETRY_DELAY = 4
# ============================================


def linreg_last(series: pd.Series, n: int) -> pd.Series:
    x = np.arange(n)
    out = np.full(len(series), np.nan)
    v = series.values
    for i in range(n - 1, len(v)):
        y = v[i - n + 1:i + 1]
        if np.isnan(y).any():
            continue
        slope, intercept = np.polyfit(x, y, 1)
        out[i] = intercept + slope * (n - 1)
    return pd.Series(out, index=series.index)


def fetch_stock_data_strict(ticker, period, interval):
    """دالة لجلب البيانات مع إعادة المحاولة لضمان عدم تخطي أي سهم بشكل صامت"""
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            df = yf.download(ticker, period=period, interval=interval, progress=False, auto_adjust=False, timeout=15)
            if df is not None and not df.empty:
                return df
        except Exception as e:
            print(f"محاولة {attempt} فشلت للسهم {ticker}: {e}")
        if attempt < MAX_RETRIES:
            time.sleep(RETRY_DELAY)
    return pd.DataFrame()


def compute(df: pd.DataFrame) -> pd.DataFrame:
    c, h, l = df["Close"], df["High"], df["Low"]
    n = LENGTH

    basis = c.rolling(n).mean()
    dev = BB_MULT * c.rolling(n).std(ddof=0)
    bb_up, bb_lo = basis + dev, basis - dev

    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    dev_kc = tr.rolling(n).mean()
    kc = lambda m: (basis + dev_kc * m, basis - dev_kc * m)
    kc_up_h, kc_lo_h = kc(KC_HIGH)
    kc_up_m, kc_lo_m = kc(KC_MID)
    kc_up_l, kc_lo_l = kc(KC_LOW)

    no_sqz   = (bb_lo < kc_lo_l) | (bb_up > kc_up_l)
    low_sqz  = (bb_lo >= kc_lo_l) | (bb_up <= kc_up_l)
    mid_sqz  = (bb_lo >= kc_lo_m) | (bb_up <= kc_up_m)
    high_sqz = (bb_lo >= kc_lo_h) | (bb_up <= kc_up_h)

    dot = np.where(high_sqz, "orange",
          np.where(mid_sqz, "red",
          np.where(low_sqz, "black", "green")))

    mid = ((h.rolling(n).max() + l.rolling(n).min()) / 2 + c.rolling(n).mean()) / 2
    mom = linreg_last(c - mid, n)
    prev = mom.shift()

    mom_color = np.where(mom > 0,
                         np.where(mom > prev, "aqua", "blue"),
                         np.where(mom < prev, "red", "yellow"))

    cloud_top = pd.concat([c.ewm(span=TREND_FAST, adjust=False).mean(),
                           c.ewm(span=TREND_SLOW, adjust=False).mean()], axis=1).max(axis=1)

    return pd.DataFrame({"close": c, "mom": mom, "dot": dot, "mom_color": mom_color, "cloud_top": cloud_top})


def check_signals(r: pd.DataFrame):
    sigs = []
    if len(r) < LENGTH + 10:
        return sigs
    last = r.iloc[-1]
    if last["close"] <= last["cloud_top"]:   
        return sigs
    recent = r.iloc[-1 - RETURN_LOOKBACK:-1]
    was_green = (recent["dot"] == "green").any()   

    small = abs(last["mom"]) / last["close"] * 100 <= SMALL_MOM_PCT
    if (last["dot"] == "black" and was_green and last["mom"] > 0
            and last["mom"] > r["mom"].iloc[-2] and small):
        sigs.append("🔵 تجميع: السكويز رجع ينضغط (نقاط سوداء) + زخم صغير موجب ويرتفع")

    tail = r["mom_color"].iloc[-1 - YELLOW_MIN_BARS:]
    yellow_recent = (r["mom_color"].iloc[-1 - RETURN_LOOKBACK:] == "yellow").sum() >= YELLOW_MIN_BARS
    if (last["dot"] in ("black", "orange") and was_green and yellow_recent
            and last["mom"] <= 0):
        sigs.append(f"🟡 نهاية هبوط: أعمدة صفراء تتناقص + انضغاط جديد ({'⚫' if last['dot']=='black' else '🟠'})")
    return sigs


def drop_incomplete(df: pd.DataFrame, interval: str) -> pd.DataFrame:
    now = pd.Timestamp.now(tz="Asia/Riyadh")
    last = df.index[-1]
    last = last.tz_localize("Asia/Riyadh") if last.tzinfo is None else last.tz_convert("Asia/Riyadh")
    if interval == "1d":
        incomplete = last.date() == now.date() and (now.hour * 60 + now.minute) < 15 * 60 + 20
    else:
        incomplete = last + pd.Timedelta(minutes=int(interval.replace("m", ""))) > now
    return df.iloc[:-1] if incomplete else df


def send(msg: str):
    if not BOT_TOKEN or not CHAT_ID:
        print(msg); return
    requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
                  data={"chat_id": CHAT_ID, "text": msg, "parse_mode": "HTML", "disable_web_page_preview": True}, timeout=20)


def main():
    seen = json.load(open(SEEN_FILE)) if os.path.exists(SEEN_FILE) else {}
    for INTERVAL, PERIOD in INTERVALS.items():
        for t in [x.strip() for x in TICKERS if x.strip()]:
            try:
                df = fetch_stock_data_strict(t, PERIOD, INTERVAL)
                if df.empty:
                    continue
                if isinstance(df.columns, pd.MultiIndex):
                    df.columns = df.columns.get_level_values(0)
                df = drop_incomplete(df.dropna(), INTERVAL)
                if df.empty:
                    continue
                r = compute(df)
                bar_id = str(r.index[-1])
                for s in check_signals(r):
                    key = f"{t}|{INTERVAL}|{s[:2]}"
                    if seen.get(key) == bar_id:
                        continue
                    seen[key] = bar_id
                    code = t.replace('.SR', '')
                    tv_link = f"https://www.tradingview.com/chart/?symbol=TADAWUL:{code}"
                    send(f"{s}\n📈 {t} {STOCKS.get(code, '')}\n💰 {r['close'].iloc[-1]:.2f}\n⏱ {INTERVAL} | {bar_id[:16]}\n<a href='{tv_link}'>📊 TradingView</a>")
            except Exception as e:
                print(t, "error:", e)
    json.dump(seen, open(SEEN_FILE, "w"))


# =====================================================================
# إضافة: تقرير السهم عند الطلب (أرسل رمز السهم مثل 2222 في التلغرام)
# تقرير شامل + شارتات: يومي، ساعتين، أسبوعي، 15 دقيقة
# =====================================================================
import html
import io
import math
import re
import signal
from datetime import datetime, timedelta, timezone
from typing import List, Optional, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pytz
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

PROCESS_START = time.time()
SA_TZ = pytz.timezone("Asia/Riyadh")
STATE_FILE = os.getenv("RADAR_STATE_FILE", "radar_state.json")
MAX_RUN_SECONDS = int(os.getenv("RADAR_MAX_RUN_SECONDS", "3300"))

FAST_POLL_SECONDS = int(os.getenv("FAST_POLL_SECONDS", "5"))
ENABLE_AI_ANALYSIS = os.getenv("ENABLE_AI_ANALYSIS", "1") == "1"
GEMINI_API_KEY = (os.getenv("GEMINI_API_KEY") or "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

CURRENCY = "ر.س"

# ---------------------------------------------------------------------------
# الجلسات والشبكة
# ---------------------------------------------------------------------------
def _make_session(retry):
    s = requests.Session()
    adapter = HTTPAdapter(max_retries=retry, pool_connections=10, pool_maxsize=10)
    s.mount("https://", adapter)
    s.mount("http://", adapter)
    return s

net = _make_session(Retry(total=3, connect=3, read=0, status=0, backoff_factor=0.5,
                           raise_on_status=False, respect_retry_after_header=False))

_tr_cache = {}
_state = None
_last_tick = 0.0
_busy = False

# ---------------------------------------------------------------------------
# أدوات مساعدة أساسية
# ---------------------------------------------------------------------------
def to_float(value) -> Optional[float]:
    if value is None:
        return None
    try:
        raw = str(value).strip()
        if not raw or raw in {"-", "N/A", "nan", "NaN", "None"}:
            return None
        multiplier = 1.0
        upper = raw.upper()
        if upper.endswith("B"):
            multiplier = 1_000_000_000.0
            upper = upper[:-1]
        elif upper.endswith("M"):
            multiplier = 1_000_000.0
            upper = upper[:-1]
        elif upper.endswith("K"):
            multiplier = 1_000.0
            upper = upper[:-1]
        cleaned = upper.replace(",", "").replace("%", "").replace("x", "").replace("$", "").replace("+", "").strip()
        return float(cleaned) * multiplier
    except (TypeError, ValueError):
        return None


def to_yahoo_symbol(code: str) -> str:
    """2222 → 2222.SR"""
    code = str(code or "").strip().upper()
    if code in ("TASI", "TASI.SR", "^TASI.SR"):
        return "^TASI.SR"
    if code.endswith(".SR"):
        return code
    return f"{code}.SR"


_tv = None

def _history(tk, code: str, period: str, interval: str):
    """تاسي من TradingView، وبقية الأسهم من yfinance كما كانت."""
    global _tv
    if code != "TASI":
        return tk.history(period=period, interval=interval, auto_adjust=False)
    try:
        from tvDatafeed import TvDatafeed, Interval
        if _tv is None:
            _tv = TvDatafeed()
        cfg = {
            "1d":  (Interval.in_daily, 260),
            "1m":  (Interval.in_1_minute, 400),
            "15m": (Interval.in_15_minute, 600),
            "1h":  (Interval.in_1_hour, 300),
            "1wk": (Interval.in_weekly, 110),
        }
        iv, n = cfg[interval]
        df = _tv.get_hist(symbol="TASI", exchange="TADAWUL", interval=iv, n_bars=n)
        if df is None or df.empty:
            return pd.DataFrame()
        df = df.rename(columns={"open": "Open", "high": "High", "low": "Low",
                                "close": "Close", "volume": "Volume"})
        df = df[["Open", "High", "Low", "Close", "Volume"]]
        if interval == "1m":
            df = df[df.index.date == df.index[-1].date()]
        return df
    except Exception as e:
        print(f"⚠️ TradingView TASI {interval}: {type(e).__name__}: {e}")
        return pd.DataFrame()


# ---------------------------------------------------------------------------
# الحالة
# ---------------------------------------------------------------------------
def load_state() -> dict:
    global _state
    default_state = {"tg_offset": 0}
    if not os.path.exists(STATE_FILE):
        _state = default_state
        return _state
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        _state = {"tg_offset": data.get("tg_offset", 0)}
        return _state
    except Exception as e:
        print(f"⚠️ تعذر قراءة ملف الحالة {STATE_FILE}: {e}")
        _state = default_state
        return _state


def save_state(state: dict) -> None:
    try:
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"⚠️ تعذر حفظ ملف الحالة {STATE_FILE}: {e}")


# ---------------------------------------------------------------------------
# تلغرام
# ---------------------------------------------------------------------------
def send_telegram_message(message: str, parse_mode: str = "HTML") -> bool:
    if not BOT_TOKEN or not CHAT_ID:
        print("❌ خطأ: لم يتم العثور على إعدادات BOT_TOKEN أو CHAT_ID.")
        return False
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": parse_mode,
        "disable_web_page_preview": True,
    }
    try:
        response = requests.post(url, json=payload, timeout=15)
        if response.status_code != 200:
            print(f"❌ فشل إرسال رسالة التلغرام: {response.text[:200]}")
            return False
        return True
    except Exception as e:
        print(f"❌ خطأ أثناء الاتصال بالتلغرام: {e}")
        return False


def _send_long(lines):
    chunk = ""
    for line in lines:
        if len(chunk) + len(line) > 3800:
            send_telegram_message(chunk)
            chunk = ""
        chunk += line + "\n"
    if chunk.strip():
        send_telegram_message(chunk)


# ---------------------------------------------------------------------------
# مترجم عربي
# ---------------------------------------------------------------------------
def _has_arabic(text):
    return bool(re.search(r"[\u0600-\u06FF]", str(text or "")))


def _translate_ar(text):
    text = str(text or "").strip()
    if not text or text in {"لايوجد", "لا يوجد خبر جديد اليوم"} or _has_arabic(text):
        return text or "لا يوجد خبر جديد اليوم"
    if text in _tr_cache:
        return _tr_cache[text]
    try:
        r = net.get(
            "https://translate.googleapis.com/translate_a/single",
            params={"client": "gtx", "sl": "auto", "tl": "ar", "dt": "t", "q": text},
            timeout=10,
        )
        if r.status_code == 200:
            data = r.json()
            translated = "".join(seg[0] for seg in (data[0] or []) if seg and seg[0]).strip()
            if translated:
                _tr_cache[text] = translated
                return translated
    except Exception as exc:
        print(f"⚠️ تعذر الترجمة: {type(exc).__name__}")
    return text


def fetch_recent_reverse_split(ticker: str) -> Optional[dict]:
    """يرجع أحدث تقسيم عكسي (إن وجد) + عدد مرات التقسيم العكسي تاريخياً."""
    try:
        tk = yf.Ticker(ticker)
        actions = tk.actions
        if actions is None or actions.empty:
            return None

        all_splits = actions[actions["Stock Splits"] != 0]
        if all_splits.empty:
            return None

        reverse_splits = all_splits[all_splits["Stock Splits"] < 1]
        reverse_count = len(reverse_splits)

        if reverse_splits.empty:
            return None

        last = reverse_splits.iloc[-1]
        ratio = float(last["Stock Splits"])
        date = last.name
        if hasattr(date, "to_pydatetime"):
            date = date.to_pydatetime()
        elif not hasattr(date, "date"):
            date = pd.to_datetime(date)

        days_ago = (datetime.now(timezone.utc).date() - date.date()).days

        inv = int(round(1 / ratio)) if ratio > 0 else 0
        if inv >= 2:
            ratio_text = f"دمج {inv} سهم في 1"
        else:
            ratio_text = f"تقسيم عكسي 1:{inv}"

        return {
            "ratio_text": ratio_text,
            "date_str": date.strftime("%d/%m/%Y"),
            "days_ago": days_ago,
            "reverse_count": reverse_count,
            "is_recent": days_ago <= 180,
        }
    except Exception as e:
        print(f"⚠️ reverse split {ticker}: {type(e).__name__}")
        return None


# ---------------------------------------------------------------------------
# تحليل فني وخطة التداول
# ---------------------------------------------------------------------------
def _pct(now, then):
    return f"{(now - then) / then * 100:+.1f}%" if then else "غير متاح"


def _fmt_p(val):
    if val is None:
        return "غير متاح"
    return f"{val:.2f} {CURRENCY}"


def _zones(df, price, supply_limit: int = 2):
    if df is None or len(df) < 10:
        return [], [], price * 0.03
    h, l, c = df["High"], df["Low"], df["Close"].shift()
    tr = (h - l).combine((h - c).abs(), max).combine((l - c).abs(), max)
    atr = float(tr.tail(14).mean())
    if math.isnan(atr) or atr <= 0:
        atr = price * 0.03
    band = atr * 0.25
    pivots = []
    for i in range(3, len(df) - 3):
        if l.iloc[i] == l.iloc[i - 3:i + 4].min():
            pivots.append(float(l.iloc[i]))
        if h.iloc[i] == h.iloc[i - 3:i + 4].max():
            pivots.append(float(h.iloc[i]))

    def pick(levels, limit=None):
        out = []
        for x in levels:
            if all(abs(x - y) > band * 2 for y in out):
                out.append(x)
        result = [(max(x - band, 0), x + band) for x in out]
        return result[:limit] if limit else result

    demand = pick(sorted((x for x in pivots if x < price), reverse=True), limit=2)
    supply = pick(sorted(x for x in pivots if x > price), limit=supply_limit)
    return demand, supply, atr


def _build_trade_plan(daily, minute, price, demand, supply, atr):
    atr = atr if (atr and atr > 0) else price * 0.04
    decimals = 2

    if len(demand) >= 2:
        sup_1 = round((demand[0][0] + demand[0][1]) / 2, decimals)
        sup_strong = round((demand[1][0] + demand[1][1]) / 2, decimals)
        demand_floor_1 = demand[0][0]
        demand_floor_2 = demand[1][0]
    elif len(demand) == 1:
        sup_1 = round((demand[0][0] + demand[0][1]) / 2, decimals)
        sup_strong = round(max(sup_1 - atr * 1.2, daily["Low"].tail(30).min()), decimals)
        demand_floor_1 = demand[0][0]
        demand_floor_2 = sup_strong
    else:
        sup_1 = round(max(price - atr * 0.8, daily["Low"].tail(10).min()), decimals)
        sup_strong = round(max(price - atr * 1.8, daily["Low"].tail(30).min()), decimals)
        demand_floor_1 = sup_1
        demand_floor_2 = sup_strong

    recent_high = float(daily["High"].tail(10).max())
    if len(minute) > 0:
        recent_high = max(recent_high, float(minute["High"].max()))
    if supply:
        breakout = round(supply[0][1], decimals)
    else:
        breakout = round(max(recent_high, price * 1.015), decimals)

    base = max(price, breakout)
    t1 = round(base + atr * 1.0, decimals)
    t2 = round(base + atr * 2.0, decimals)
    t3 = round(base + atr * 3.2, decimals)
    t4 = round(base + atr * 4.5, decimals)
    t_ext = round(base + atr * 6.0, decimals)

    stop_1 = round(max(demand_floor_1 - atr * 0.2, price - atr * 1.1), decimals)
    stop_2 = round(max(demand_floor_2 - atr * 0.3, stop_1 - atr * 0.8), decimals)
    stop_3 = round(max(stop_2 - atr * 1.0, daily["Low"].tail(60).min() * 0.98), decimals)

    if stop_1 >= price:
        stop_1 = round(price * 0.95, decimals)
    if stop_2 >= stop_1:
        stop_2 = round(stop_1 * 0.95, decimals)
    if stop_3 >= stop_2:
        stop_3 = round(stop_2 * 0.94, decimals)

    return {
        "sup_1": sup_1, "sup_strong": sup_strong, "breakout": breakout,
        "t1": t1, "t2": t2, "t3": t3, "t4": t4, "t_ext": t_ext,
        "stop_1": stop_1, "stop_2": stop_2, "stop_3": stop_3,
    }


def _detect_gaps(daily, hourly):
    gaps = []
    if len(daily) >= 3:
        for i in range(max(1, len(daily) - 15), len(daily)):
            prev_h = float(daily["High"].iloc[i - 1])
            prev_l = float(daily["Low"].iloc[i - 1])
            cur_l = float(daily["Low"].iloc[i])
            cur_h = float(daily["High"].iloc[i])
            dt = daily.index[i].strftime("%Y-%m-%d")
            if cur_l > prev_h * 1.005:
                gaps.append(f"فجوة صاعدة يومية ({dt}): {_fmt_p(prev_h)} - {_fmt_p(cur_l)}")
            elif cur_h < prev_l * 0.995:
                gaps.append(f"فجوة هابطة يومية ({dt}): {_fmt_p(cur_h)} - {_fmt_p(prev_l)}")

    if hourly is not None and len(hourly) >= 3:
        for i in range(max(1, len(hourly) - 20), len(hourly)):
            prev_h = float(hourly["High"].iloc[i - 1])
            prev_l = float(hourly["Low"].iloc[i - 1])
            cur_l = float(hourly["Low"].iloc[i])
            cur_h = float(hourly["High"].iloc[i])
            if cur_l > prev_h * 1.006:
                gaps.append(f"فجوة صاعدة (1H): {_fmt_p(prev_h)} - {_fmt_p(cur_l)}")
                break
            elif cur_h < prev_l * 0.994:
                gaps.append(f"فجوة هابطة (1H): {_fmt_p(cur_h)} - {_fmt_p(prev_l)}")
                break

    return gaps[-3:] if gaps else ["لا توجد فجوات سعرية واضحة على الفريمات المفحوصة"]


def _news_arabic(tk, daily, ticker):
    out = []
    raw_items = []
    seen_titles = set()
    today_sa = datetime.now(SA_TZ).date()

    for item in (tk.news or [])[:5]:
        content = item.get("content") or item
        title = (content.get("title") or "").strip()
        if not title:
            continue
        norm_title = re.sub(r"\W+", "", title.lower())
        if norm_title in seen_titles:
            continue
        seen_titles.add(norm_title)

        try:
            if content.get("pubDate"):
                when = datetime.fromisoformat(content["pubDate"].replace("Z", "+00:00"))
            else:
                when = datetime.fromtimestamp(item["providerPublishTime"], timezone.utc)
            when = when.astimezone(SA_TZ)
        except Exception:
            when = None

        reaction = ""
        if when:
            after = [i for i, d in enumerate(daily.index)
                     if d.date() > when.date() or (d.date() == when.date() and when.hour < 10)]
            if after and after[0] > 0:
                base = float(daily["Close"].iloc[after[0] - 1])
                reaction = f" · الأثر {_pct(float(daily['Close'].iloc[-1]), base)}"

        ar_title = _translate_ar(title[:250])
        if when and when.date() == today_sa:
            date_text = f"خبر اليوم{reaction}"
        elif when:
            date_text = f"{when.strftime('%Y-%m-%d')}{reaction}"
        else:
            date_text = "حديث"

        out.append(f"• {html.escape(ar_title)} ({date_text})")
        raw_items.append({"en": title, "ar": ar_title, "date": when.strftime("%Y-%m-%d") if when else ""})
        if len(out) >= 4:
            break

    return out, raw_items


def _build_two_hour_df(hourly: pd.DataFrame) -> pd.DataFrame:
    """تجميع شموع الساعة إلى شموع ساعتين (2H)."""
    if hourly is None or hourly.empty:
        return pd.DataFrame()
    df = hourly.dropna(subset=["Open", "High", "Low", "Close"]).copy()
    if df.empty:
        return pd.DataFrame()
    agg = {
        "Open": "first",
        "High": "max",
        "Low": "min",
        "Close": "last",
    }
    if "Volume" in df.columns:
        agg["Volume"] = "sum"
    df_2h = df.resample("2h").agg(agg).dropna(subset=["Open", "Close"])
    return df_2h


def _chart(ticker: str, df: pd.DataFrame, title: str, date_fmt: str = "%d %b",
           bars_limit: int = 126, plan: Optional[dict] = None,
           full_supply: bool = False) -> bytes:
    data = df.tail(bars_limit)
    price_now = float(data["Close"].iloc[-1])

    if full_supply:
        # الطلب والـ ATR كما كانا، أما العرض فنحدده من كل الشموع الظاهرة على الشارت
        demand, _, atr = _zones(df, price_now)
        _, supply, _ = _zones(data, price_now, supply_limit=None)
        if plan is None:
            plan = _build_trade_plan(df, pd.DataFrame(), price_now, demand, supply, atr)
        supply.sort(key=lambda z: z[0])
    else:
        # شارت الساعتين و15 دقيقة بدون تعديل
        demand, supply, atr = _zones(data, price_now)
        if plan is None:
            plan = _build_trade_plan(data, pd.DataFrame(), price_now, demand, supply, atr)

    fig, ax = plt.subplots(figsize=(10, 6), dpi=130)
    for x, (_, r) in enumerate(data.iterrows()):
        color = "#22c55e" if r["Close"] >= r["Open"] else "#ef4444"
        ax.vlines(x, r["Low"], r["High"], color=color, linewidth=1)
        ax.vlines(x, min(r["Open"], r["Close"]), max(r["Open"], r["Close"]),
                  color=color, linewidth=4)

    for zones, color, label in ((demand, "#22c55e", "Demand"), (supply, "#ef4444", "Supply")):
        for i, (low, high) in enumerate(zones):
            ax.axhspan(low, high, color=color, alpha=0.18, label=label if i == 0 else None)
            if label == "Supply":
                mid = (low + high) / 2
                price_txt = f"{mid:.2f}"
                ax.text(
                    len(data) - 0.5, mid, f" {price_txt}",
                    color="#b91c1c", fontsize=8, fontweight="bold",
                    va="center", ha="left"
                )

    if plan:
        stops = [
            (plan.get("stop_1"), "#f59e0b", "SL1"),
            (plan.get("stop_2"), "#ea580c", "SL2"),
            (plan.get("stop_3"), "#991b1b", "SL3"),
        ]
        for idx, (s_val, s_color, s_tag) in enumerate(stops):
            if s_val is not None:
                ax.axhline(
                    s_val, color=s_color, linestyle="--", linewidth=1.1, alpha=0.85,
                    label="Stop Loss" if idx == 0 else None
                )
                s_txt = f"{s_val:.2f}"
                ax.text(
                    len(data) - 0.5, s_val, f" {s_txt} ({s_tag})",
                    color=s_color, fontsize=7.5, fontweight="bold",
                    va="center", ha="left"
                )

    ax.set_xlim(-1, len(data) + 12)
    step = max(len(data) // 6, 1)
    ax.set_xticks(range(0, len(data), step))
    ax.set_xticklabels([d.strftime(date_fmt) for d in data.index[::step]])
    ax.set_title(title)
    if demand or supply or plan:
        ax.legend(loc="upper left")
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", bbox_inches="tight")
    plt.close(fig)
    return buffer.getvalue()


def _extract_catalysts_free(tk, ticker: str, info: dict,
                            raw_news: list, recent_split: Optional[dict]) -> str:
    """استخراج المحفزات الحالية والمستقبلية تلقائياً بدون الحاجة لمفتاح API."""
    current_cats = []
    future_cats = []

    catalyst_keywords = [
        ("contract", "عقد جديد / اتفاقية تجارية"),
        ("acqui", "استحواذ / اندماج"),
        ("merger", "اندماج استراتيجي"),
        ("approv", "موافقة رسمية / ترخيص"),
        ("partner", "شراكة استراتيجية"),
        ("revenue", "نتائج إيرادات ونمو مالي"),
        ("earnings", "إعلان نتائج مالية"),
        ("profit", "أرباح الشركة"),
        ("dividend", "توزيعات أرباح"),
        ("patent", "براءة اختراع جديدة"),
        ("ai ", "توسع في الذكاء الاصطناعي"),
        ("launch", "إطلاق منتج أو خدمة جديدة"),
        ("offering", "طرح أسهم / تمويل"),
        ("rights issue", "زيادة رأس المال / حقوق أولوية"),
        ("split", "إعادة هيكلة الأسهم (تقسيم)"),
        ("tadawul", "إشعار أو تحديث من تداول"),
        ("cma", "قرار من هيئة السوق المالية"),
    ]

    for item in raw_news[:3]:
        en_low = item["en"].lower()
        tag = ""
        for kw, ar_tag in catalyst_keywords:
            if kw in en_low:
                tag = f"[{ar_tag}] "
                break
        dt_str = f" ({item['date']})" if item["date"] else ""
        current_cats.append(f"• {tag}{item['ar']}{dt_str}")

    if recent_split and recent_split.get("is_recent"):
        current_cats.append(
            f"• هيكلة رأس المال: {recent_split['ratio_text']} بتاريخ {recent_split['date_str']}."
        )

    if not current_cats:
        current_cats.append("• حركة سعرية مدفوعة بالسيولة والمضاربة الفنية دون إعلان جوهري جديد اليوم.")

    # المحفزات المستقبلية (موعد الأرباح القادم + مستهدفات المحللين)
    try:
        cal = tk.calendar
        earnings_date_str = None
        if isinstance(cal, dict) and "Earnings Date" in cal:
            ed = cal["Earnings Date"]
            if isinstance(ed, list) and ed:
                earnings_date_str = str(ed[0])[:10]
            elif ed:
                earnings_date_str = str(ed)[:10]
        elif hasattr(cal, "empty") and not cal.empty and "Earnings Date" in cal.index:
            val = cal.loc["Earnings Date"].iloc[0]
            earnings_date_str = str(val)[:10]

        if earnings_date_str:
            future_cats.append(f"• موعد إعلان النتائج المالية القادمة (Earnings): {earnings_date_str}")
    except Exception:
        pass

    target_mean = to_float(info.get("targetMeanPrice"))
    rec_key = info.get("recommendationKey")
    if target_mean and target_mean > 0:
        rec_ar = _translate_ar(str(rec_key).replace("_", " ")) if rec_key else ""
        rec_part = f" (التقييم: {rec_ar})" if rec_ar else ""
        future_cats.append(f"• متوسط السعر المستهدف للمحللين: {_fmt_p(target_mean)}{rec_part}")

    if not future_cats:
        future_cats.append("• ترقب إعلان النتائج الربعية القادمة أو بيانات تحديث الأعمال من الشركة.")

    lines = ["<b>المحفزات الحالية:</b>"] + current_cats[:3] + [
        "\n<b>المحفزات المستقبلية:</b>"
    ] + future_cats[:3]
    return "\n".join(lines)


def _ai_reading_with_search(tk, ticker, facts, info, raw_news, recent_split):
    # إذا توفر مفتاح Gemini نستخدمه مع بحث جوجل
    if ENABLE_AI_ANALYSIS and GEMINI_API_KEY:
        prompt = (
            f"أنت محلل أسهم خبير بالسوق السعودي (تداول). حدد للسهم {ticker} باللغة العربية ما هي المحفزات (Catalysts) "
            "الحالية والمستقبلية، في 6 إلى 9 أسطر مركزة، اعتماداً على البيانات المرفقة أدناه ونتائج بحث جوجل الحية فقط. "
            "قسّم الإجابة إلى قسمين: «المحفزات الحالية» و«المحفزات المستقبلية». "
            "لا تخترع أرقاماً سعرية من عندك والتزم بالمستويات المذكورة في البيانات.\n\n" + facts
        )
        config = {"temperature": 0.2, "maxOutputTokens": 1000}
        if "2.5-flash" in GEMINI_MODEL:
            config["thinkingConfig"] = {"thinkingBudget": 0}
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"
        headers = {"x-goog-api-key": GEMINI_API_KEY}
        for use_search in (True, False):
            payload = {
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": config,
            }
            if use_search:
                payload["tools"] = [{"google_search": {}}]
            try:
                r = net.post(url, headers=headers, json=payload, timeout=30)
                if r.status_code != 200:
                    continue
                candidates = r.json().get("candidates") or []
                if not candidates:
                    continue
                parts = (candidates[0].get("content") or {}).get("parts") or []
                text = "\n".join(p.get("text", "") for p in parts if p.get("text")).strip()
                if text:
                    return html.escape(text)
            except Exception as exc:
                print(f"⚠️ Gemini ({'search' if use_search else 'base'}): {type(exc).__name__}")

    # البديل المجاني التلقائي بدون أي مفتاح API
    return _extract_catalysts_free(tk, ticker, info, raw_news, recent_split)


# ---------------------------------------------------------------------------
# التقرير الشامل
# ---------------------------------------------------------------------------
def send_report(code: str):
    code = code.upper().replace(".SR", "")
    ticker = to_yahoo_symbol(code)
    send_telegram_message(f"⏳ جاري إعداد التقرير الشامل لـ <b>{html.escape(code)}</b>…")
    try:
        tk = yf.Ticker(ticker)
        daily = _history(tk, code, "1y", "1d")
        daily = daily.dropna(subset=["Close"])
        if len(daily) < 2:
            send_telegram_message(f"❌ لا توجد بيانات كافية للسهم {code}")
            return

        minute = _history(tk, code, "1d", "1m")
        m15 = _history(tk, code, "30d", "15m")
        hourly = _history(tk, code, "60d", "1h")
        weekly = _history(tk, code, "2y", "1wk").dropna(subset=["Close"])
        two_hour = _build_two_hour_df(hourly)
        m15 = m15.dropna(subset=["Open", "High", "Low", "Close"]) if m15 is not None and not m15.empty else pd.DataFrame()

        close = daily["Close"]
        price = float(minute["Close"].dropna().iloc[-1]) if len(minute) else float(close.iloc[-1])
        today = datetime.now(SA_TZ).date()
        prev = float(close.iloc[-2] if daily.index[-1].date() == today else close.iloc[-1])

        try:
            info = tk.info or {}
        except Exception:
            info = {}

        company_name = STOCKS.get(code) or info.get("shortName") or info.get("longName") or code
        country = info.get("country") or "Saudi Arabia"
        exchange = info.get("exchange") or info.get("fullExchangeName") or "Tadawul"
        sector = info.get("sector") or "غير متاح"
        industry = info.get("industry") or "غير متاح"
        beta_raw = info.get("beta")
        beta_str = f"{float(beta_raw):+.2f}" if beta_raw is not None else "غير متاح"

        summary_en = (info.get("longBusinessSummary") or "").strip()
        if summary_en:
            sentences = re.split(r'(?<=[.!?])\s+', summary_en)
            short_en = " ".join(sentences[:2])
            if len(short_en) > 450:
                short_en = short_en[:450].rsplit(" ", 1)[0] + "."
            summary_ar = _translate_ar(short_en)
        else:
            summary_ar = "لا يتوفر وصف مفصل لنشاط الشركة."

        f_val = to_float(info.get("floatShares"))
        f_valid = f_val is not None and not math.isnan(f_val) and f_val > 0
        float_str = f"{int(f_val):,}" if f_valid else "غير متاح"

        demand, supply, atr = _zones(daily, price)
        plan = _build_trade_plan(daily, minute, price, demand, supply, atr)
        gaps = _detect_gaps(daily, hourly)
        news_lines, raw_news = _news_arabic(tk, daily, ticker)
        recent_split = fetch_recent_reverse_split(ticker)

        sections = [
            f"📊 <b>تقرير السهم الشامل · {html.escape(code)}</b> ({html.escape(company_name)})",
            f"💵 السعر اللحظي: <code>{_fmt_p(price)}</code> · الحركة: <code>{_pct(price, prev)}</code>",
            f"📈 حجم آخر جلسة ({daily.index[-1]:%Y-%m-%d}): <code>{int(daily['Volume'].fillna(0).iloc[-1]):,}</code>"
            f" · متوسط 20 يوماً: <code>{int(daily['Volume'].fillna(0).tail(20).mean()):,}</code>",
        ]

        perf = []
        if len(minute):
            older = minute[minute.index <= minute.index[-1] - timedelta(hours=1)]
            if len(older):
                perf.append(f"ساعة {_pct(price, float(older['Close'].iloc[-1]))}")
        for label, bars in (("يوم", 1), ("أسبوع", 5), ("شهر", 21),
                            ("3 أشهر", 63), ("6 أشهر", 126), ("سنة", 250)):
            if label == "يوم":
                perf.append(f"يوم {_pct(price, prev)}")
            elif len(close) > bars:
                perf.append(f"{label} {_pct(price, float(close.iloc[-1 - bars]))}")
        sections.append("⏱️ الأداء: " + " · ".join(perf))

        sections.extend([
            "\n📋 <b>خطة الدخول والأهداف (حسابية):</b>",
            f"🛡️ الدخول من الدعم: <code>{_fmt_p(plan['sup_1'])}</code> · "
            f"الدعم القوي: <code>{_fmt_p(plan['sup_strong'])}</code>",
            f"📍 أو الاختراق أعلى: <code>{_fmt_p(plan['breakout'])}</code>",
            f"🎯 هدف أول: <code>{_fmt_p(plan['t1'])}</code> · "
            f"هدف ثاني: <code>{_fmt_p(plan['t2'])}</code>",
            f"🎯 هدف ثالث: <code>{_fmt_p(plan['t3'])}</code> · "
            f"هدف رابع: <code>{_fmt_p(plan['t4'])}</code>",
            f"🟢 <b>وقد يصل إلى:</b> <code>{_fmt_p(plan['t_ext'])}</code>",
            f"⛔ <b>وقف الخسارة:</b> أولي <code>{_fmt_p(plan['stop_1'])}</code> · "
            f"ثاني <code>{_fmt_p(plan['stop_2'])}</code> · "
            f"دموي <code>{_fmt_p(plan['stop_3'])}</code>",
        ])

        fmt_z = lambda z: " | ".join(f"{_fmt_p(a)}-{_fmt_p(b)}" for a, b in z) or "لا توجد"
        sections.extend([
            "\n🧭 <b>مناطق السيولة وسلوك السعر:</b>",
            f"🟢 مناطق الطلب: <code>{fmt_z(demand)}</code>",
            f"🔴 مناطق العرض: <code>{fmt_z(supply[:2])}</code>",
            f"📌 أعلى/أدنى سنة: <code>{_fmt_p(daily['High'].max())}</code> / "
            f"<code>{_fmt_p(daily['Low'].min())}</code>",
            "🕳️ <b>فحص الفجوات السعرية (Gaps):</b>",
        ])
        sections.extend(f"• {html.escape(g)}" for g in gaps)

        if recent_split:
            is_recent = recent_split.get("is_recent", False)
            title = "تحذير: تقسيم عكسي حديث" if is_recent else "معلومة: تقسيم عكسي سابق"
            count = recent_split.get("reverse_count", 1)
            sections.extend([
                f"\n🔴 <b>{title}</b>",
                f"📊 {html.escape(recent_split['ratio_text'])}",
                f"📅 تاريخ التقسيم: <code>{recent_split['date_str']}</code>",
                f"⏳ عدد الأيام منذ التقسيم: <code>{recent_split['days_ago']}</code>",
                f"🔁 عدد مرات التقسيم العكسي: <code>{count}</code>",
            ])

        sections.extend([
            "\n🏢 <b>بطاقة الشركة:</b>",
            f"📝 النشاط: {html.escape(summary_ar)}",
            f"🌍 الدولة: <code>{html.escape(str(country))}</code> · "
            f"🏛️ البورصة الرئيسية: <code>{html.escape(str(exchange))}</code>",
            f"🏭 القطاع: <code>{html.escape(str(sector))}</code> · "
            f"🏷️ الصناعة: <code>{html.escape(str(industry))}</code>",
            f"⚡ معامل بيتا (Beta): <code>{beta_str}</code> · "
            f"🌊 الفلوت: <code>{float_str}</code>",
        ])

        sections.append("\n📰 <b>آخر الأخبار (مترجمة للعربية):</b>")
        sections.extend(news_lines or ["• لا توجد أخبار حديثة متاحة"])

        facts = re.sub(r"<[^>]+>", "", "\n".join(sections))
        reading = _ai_reading_with_search(tk, ticker, facts, info, raw_news, recent_split)
        sections.extend([
            "\n🤖 <b>ماهي المحفزات الحالية أو المستقبلية Catalysts:</b>",
            reading,
        ])

        _send_long(sections)

        # إرسال 4 شارتات مستقلة: اليومي، الساعتين، الأسبوعي، 15 دقيقة
        charts_to_send = [
            (daily, f"{code} - Daily (6M)", "%d %b", 126, plan, f"📈 {code} · الشارت اليومي ومناطق العرض والطلب", True),
        ]
        if len(two_hour) >= 10:
            charts_to_send.append(
                (two_hour, f"{code} - 2H", "%d %b %H:%M", 100, None, f"⏱️ {code} · شارت الساعتين (2H) ومناطق العرض والطلب", False)
            )
        if len(weekly) >= 10:
            charts_to_send.append(
                (weekly, f"{code} - Weekly (2Y)", "%b %y", 104, None, f"🗓️ {code} · الشارت الأسبوعي (Weekly) ومناطق العرض والطلب", True)
            )
        if len(m15) >= 10:
            charts_to_send.append(
                (m15, f"{code} - 15m", "%d %b %H:%M", 100, None, f"⚡ {code} · شارت 15 دقيقة ومناطق العرض والطلب", False)
            )

        for df_chart, chart_title, dt_fmt, limit_bars, custom_plan, caption_txt, use_full_supply in charts_to_send:
            try:
                img_bytes = _chart(
                    code, df_chart, chart_title,
                    date_fmt=dt_fmt, bars_limit=limit_bars,
                    plan=custom_plan, full_supply=use_full_supply
                )
                net.post(
                    f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto",
                    data={"chat_id": CHAT_ID, "caption": caption_txt},
                    files={"photo": ("chart.png", img_bytes, "image/png")},
                    timeout=30,
                ).raise_for_status()
            except Exception as exc:
                print(f"⚠️ شارت {chart_title}: {type(exc).__name__}")

    except Exception as exc:
        print(f"⚠️ تقرير {code}: {exc}")
        send_telegram_message(f"❌ تعذر إعداد تقرير {code}")


# ---------------------------------------------------------------------------
# أوامر التلغرام (يعمل 24/7)
# ---------------------------------------------------------------------------
def check_commands():
    if not BOT_TOKEN or not CHAT_ID or _state is None:
        return
    try:
        r = net.get(
            f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates",
            params={"offset": _state.get("tg_offset", 0), "timeout": 0},
            timeout=8,
        )
        updates = r.json().get("result") or []
    except Exception as e:
        print(f"⚠️ getUpdates: {type(e).__name__}")
        return

    for update in updates:
        _state["tg_offset"] = update["update_id"] + 1
        msg = update.get("message") or update.get("channel_post") or {}
        chat = msg.get("chat") or {}
        if CHAT_ID not in (str(chat.get("id")), "@" + str(chat.get("username") or "")):
            continue
        if time.time() - msg.get("date", 0) > 600:
            continue
        text = (msg.get("text") or "").strip()
        match = re.fullmatch(
            r"(?:/report(?:@\w+)?\s+)?(\d{4}|TASI)(?:\.SR)?",
            text,
            flags=re.IGNORECASE,
        )
        if match:
            save_state(_state)
            send_report(match.group(1))


# ---------------------------------------------------------------------------
# الحلقة الرئيسية
# ---------------------------------------------------------------------------
def tick_commands():
    """فحص الأوامر بشكل دوري."""
    global _last_tick, _busy
    if _busy or time.time() - _last_tick < FAST_POLL_SECONDS:
        return
    _busy = True
    try:
        check_commands()
    except Exception as e:
        print(f"⚠️ أوامر: {e}")
    finally:
        _last_tick = time.time()
        _busy = False


def run_session_batch():
    print("🚀 تشغيل رادار السوق السعودي (تقرير عند الطلب فقط)...")
    if not BOT_TOKEN or not CHAT_ID:
        print("❌ يجب تعيين BOT_TOKEN و CHAT_ID")
        return

    start_time = PROCESS_START
    state = load_state()

    try:
        while True:
            tick_commands()
            if time.time() - start_time >= MAX_RUN_SECONDS:
                print("⏱️ تم الوصول للحد الزمني الآمن للدفعة الحالية.")
                break
            time.sleep(2.0)
    finally:
        save_state(state)


if __name__ == "__main__":
    # RUN_MODE: scan = الفحص فقط | report = أوامر التقرير فقط | both = الاثنان (الافتراضي)
    mode = os.getenv("RUN_MODE", "both").strip().lower()
    if mode in ("scan", "both"):
        main()
    if mode in ("report", "both"):
        def stop(*_):
            raise KeyboardInterrupt
        signal.signal(signal.SIGTERM, stop)
        run_session_batch()
