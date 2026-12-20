def convert(amount, rate):
    return round(amount * rate, 2)


def format_money(amount, code):
    return f"{amount:,.2f} {code}"


if __name__ == "__main__":
    print(convert(100, 1385.5))
    print(format_money(138550, "KRW"))
