import requests

from fxconv import convert, format_money, get_rate
from fxconv.config import BASE_CURRENCY


def main():
    usd = input(f"금액({BASE_CURRENCY})을 입력하세요: ")
    target_cur = input("변환할 통화를 입력하세요: ").strip().upper()

    try:
        amount = float(usd.replace(",", ""))
    except ValueError:
        print(f"잘못된 금액입니다: '{usd}'")
        return

    try:
        rate = get_rate(BASE_CURRENCY, target_cur)
    except KeyError:
        print(f"지원하지 않는 통화입니다: '{target_cur}'")
        return
    except requests.RequestException as e:
        print(f"환율 정보를 가져오지 못했습니다: {e}")
        return

    result = convert(amount, rate)
    print(f"{format_money(amount, BASE_CURRENCY)} = {format_money(result, target_cur)}")
    print(f"(적용 환율: 1 {BASE_CURRENCY} = {rate} {target_cur})")


if __name__ == "__main__":
    main()
