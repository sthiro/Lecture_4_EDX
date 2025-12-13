import sys
import requests


def main():
    try:

        response = requests.get(
            "https://rest.coincap.io/v3/assets/bitcoin?apiKey=64fddcdadd36c4f47a50dba0ad86a2cb4bfa3dba555849692eebe5f84f23eb27"
        )
        status = requests.status_codes

        dict_value = float(
            response.json()["data"]["priceUsd"]
        )  # Makes json into dict type
        btc_price = dict_value * float(sys.argv[1])  #

        print(f"${btc_price:,.4f}")  # Adds comma

    except requests.RequestException as e:

        sys.exit("There is error in connection" + f"{e}")
    except ValueError:
        sys.exit("Command-line argument is not a number")

# Checks whether there is argument
if len(sys.argv) == 1:  # if there is only file name
    sys.exit("Missing command-line argument")
else:
    main()
