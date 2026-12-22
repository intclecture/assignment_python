"""
Rest countries API practice (v5)
"""


import logging
import time
from os import environ

import requests

# SHOW_LOG이 선언되어 있으면 로그 출력 (기본값 WARNING에서는 info가 출력되지 않음)
if "SHOW_LOG" in environ:
    logging.basicConfig(level=10)

user_input = input("국가를 입력하세요: ")
start = time.perf_counter()
response = requests.get(
  'https://api.restcountries.com/countries/v5',
  headers={'Authorization': 'Bearer rc_live_273e042a8fbe4772ab417e933ad55ee7'},
  params={'q': user_input}
)
elapsed = time.perf_counter() - start

logging.info(f"Networking에 소요된 시간: {elapsed:.3f}초")
for key, value in response.headers.items():
    logging.info(f"{key}: {value}")

result = response.json()
countries = result["data"]["objects"]
print(f"{user_input}(으)로 검색된 국가의 갯수: {len(countries)}\n")

for cr in countries:
    print(f"국가명: {cr["names"]["official"]}")
    print(f"\t인구: {cr["population"]:,}")

    for cu in cr["currencies"]:
        print(f"\t화폐단위: {cu["name"]}")
