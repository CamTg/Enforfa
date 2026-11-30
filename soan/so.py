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
