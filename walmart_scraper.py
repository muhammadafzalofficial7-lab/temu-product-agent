
import requests
from bs4 import BeautifulSoup

def check_product(url):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        print("Status Code:", response.status_code)

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            print("Page Title:", soup.title.string if soup.title else "Not found")
            print("Page access successful.")
        elif response.status_code == 403 or response.status_code == 412:
            print("Walmart is blocking automated access.")
        else:
            print("Page could not be accessed.")

    except requests.RequestException as error:
        print("Request error:", error)


if __name__ == "__main__":
    url = input("Enter Walmart Product URL: ")
    check_product(url)
