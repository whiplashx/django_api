from django.shortcuts import render
import requests
from django.shortcuts import render

def btc_php(request):
    error_btc = None
    error_php = None
    btc_price = "n/a"
    php_usd = "n/a"

    # Bitcoin API
    btc_url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
    btc_response = requests.get(btc_url)
    if btc_response.status_code == 429:
        error_btc = "Rate limited. Please try again later."
    elif btc_response.ok:
        btc_data = btc_response.json()
        btc_price = btc_data.get("bitcoin", {}).get("usd", "n/a")
    else:
        error_btc = f"Error: {btc_response.status_code}"

    # PHP/USD API
    currency_url = "https://api.frankfurter.dev/v1/latest?base=USD&symbols=PHP"
    currency_response = requests.get(currency_url)
    if currency_response.status_code == 429:
        error_php = "Rate limited. Please try again later."
    elif currency_response.ok:
        currency_data = currency_response.json()
        php_usd = currency_data.get("rates", {}).get("PHP", "n/a")
    else:
        error_php = f"Error: {currency_response.status_code}"

    return render(request, "dashboard/home.html", {
        "bitcoin_price": btc_price,
        "php_usd": php_usd,
        "error_btc": error_btc,
        "error_php": error_php,
    })

