"""
Rest countries API practice (v5)
"""


import requests
import json

user_input = input("국가를 입력하세요: ")
response = requests.get(
  'https://api.restcountries.com/countries/v5',
  headers={'Authorization': 'Bearer rc_live_273e042a8fbe4772ab417e933ad55ee7'},
  params={'q': user_input}
)
result = response.json()
countries = result["data"]["objects"]
print(f"{user_input}(으)로 검색된 국가의 갯수: {len(countries)}\n")

for cr in countries:
    print(f"국가명: {cr["names"]["official"]}")
    print(f"\t인구: {cr["population"]:,}")

    for cu in cr["currencies"]:
        print(f"\t화폐단위: {cu["name"]}")
