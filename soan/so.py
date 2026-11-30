"""Số đếm bằng chữ, dùng chung cho các tuần có số, giá tiền, giờ, ngày tháng."""
ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
        "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = {20: "twenty", 30: "thirty", 40: "forty", 50: "fifty", 60: "sixty", 70: "seventy", 80: "eighty", 90: "ninety"}

# Phiên âm hiện cho người học (tiếng Anh Mỹ, theo cách ghi của các bài trước).
SHOW = {
    "eleven": "/ɪˈlɛvən/", "twelve": "/twɛlv/", "thirteen": "/ˌθɜːrˈtiːn/", "fourteen": "/ˌfɔːrˈtiːn/",
    "fifteen": "/ˌfɪfˈtiːn/", "sixteen": "/ˌsɪksˈtiːn/", "seventeen": "/ˌsɛvənˈtiːn/", "eighteen": "/ˌeɪˈtiːn/",
    "nineteen": "/ˌnaɪnˈtiːn/", "twenty": "/ˈtwɛnti/", "thirty": "/ˈθɜːrti/", "forty": "/ˈfɔːrti/",
    "fifty": "/ˈfɪfti/", "sixty": "/ˈsɪksti/", "seventy": "/ˈsɛvənti/", "eighty": "/ˈeɪti/", "ninety": "/ˈnaɪnti/",
}


def words(n):
    """Số từ 0 đến 100 viết bằng chữ: 24 thành twenty-four."""
    if n < 20: return ONES[n]
    if n == 100: return "one hundred"
    tens, one = n - n % 10, n % 10
    return TENS[tens] + (f"-{ONES[one]}" if one else "")


def price(dollars, cents):
    """Cách đọc gọn một giá tiền: (12, 50) thành twelve fifty, (3, 5) thành three oh five."""
    if cents == 0: return f"{words(dollars)} dollars"
    if dollars == 0: return f"{words(cents)} cents"
    return f"{words(dollars)} {'oh ' if cents < 10 else ''}{words(cents)}"


def clock(hour, minute=0):
    """Cách đọc giờ kiểu đồng hồ số: (7, 0) thành seven o'clock, (7, 30) thành seven thirty, (7, 5) thành seven oh five."""
    if minute == 0: return f"{words(hour)} o'clock"
    return f"{words(hour)} {'oh ' if minute < 10 else ''}{words(minute)}"


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
MONTH_SHOW = ["/ˈdʒænjuɛri/", "/ˈfɛbruɛri/", "/mɑːrtʃ/", "/ˈeɪprəl/", "/meɪ/", "/dʒuːn/", "/dʒuˈlaɪ/", "/ˈɔːɡəst/", "/sɛpˈtɛmbər/", "/ɑːkˈtoʊbər/", "/noʊˈvɛmbər/", "/dɪˈsɛmbər/"]
ORD = ["", "first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth", "eleventh", "twelfth",
       "thirteenth", "fourteenth", "fifteenth", "sixteenth", "seventeenth", "eighteenth", "nineteenth"]


def ordinal(n):
    """Số thứ tự từ 1 đến 31 viết bằng chữ: 21 thành twenty-first."""
    if n < 20: return ORD[n]
    if n % 10 == 0: return {20: "twentieth", 30: "thirtieth"}[n]
    return f"{TENS[n - n % 10]}-{ORD[n % 10]}"


def nth(n):
    """Số thứ tự viết bằng chữ số: 1st, 2nd, 3rd, 4th, 21st."""
    if 10 < n % 100 < 14: return f"{n}th"
    return f"{n}{ {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def year(y):
    """Cách đọc năm: 1990 thành nineteen ninety, 2005 thành two thousand five, 2015 thành twenty fifteen."""
    if y == 2000: return "two thousand"
    if 2000 < y < 2010: return f"two thousand {words(y - 2000)}"
    a, b = divmod(y, 100)
    if b == 0: return f"{words(a)} hundred"
    return f"{words(a)} {'oh ' if b < 10 else ''}{words(b)}"


def date(month, day, y=None):
    """Ngày tháng đọc kiểu Mỹ: (5, 3, 1990) thành May third, nineteen ninety."""
    return f"{MONTHS[month - 1]} {ordinal(day)}" + (f", {year(y)}" if y else "")


def house(n):
    """Cách đọc số nhà: 25 thành twenty-five, 125 thành one twenty-five, 1408 thành fourteen oh eight, 4500 thành forty-five hundred."""
    if n < 100: return words(n)
    a, b = divmod(n, 100)
    if b == 0: return f"{words(a)} hundred"
    return f"{words(a)} {'oh ' if b < 10 else ''}{words(b)}"


def digits(s, zero="oh"):
    """Đọc từng chữ số: 77036 thành seven seven oh three six."""
    return " ".join(zero if c == "0" else ONES[int(c)] for c in str(s))
