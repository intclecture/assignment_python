import logging
from datetime import datetime
import requests

APIURL = "https://open.er-api.com/v6/latest/"


def get_rate(base, target):
    start = datetime.now()
    url = APIURL + base
    response = requests.get(url, timeout=5)
    elapsed = datetime.now() - start
    logging.debug(f"API 소요시간: {elapsed}")
    rates = response.json()["rates"]
    # TODO: target 없으면 ValueError
    return rates[target]
