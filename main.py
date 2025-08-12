import requests
from bs4 import BeautifulSoup

# The Hindu के होमपेज का URL
url = "https://www.thehindu.com/latest-news/"

print(f"Fetching news from: {url}")

# वेबसाइट को एक रिक्वेस्ट भेजें
try:
    response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
    response.raise_for_status() # अगर कोई एरर है (जैसे 404), तो यह उसे बताएगा

    # HTML कंटेंट को पार्स करने के लिए BeautifulSoup का उपयोग करें
    soup = BeautifulSoup(response.content, 'html.parser')

    # headlines को ढूंढें
    # The Hindu की वेबसाइट पर, ताज़ा ख़बरें अक्सर 'h3' टैग के अंदर होती हैं।
    # यह वेबसाइट की बनावट के साथ बदल सकता है।
    # हम उन सभी 'h3' टैग्स को ढूंढ रहे हैं।
    headlines = soup.find_all('h3')

    print("\n--- Today's Latest News from The Hindu ---")

    # headlines को एक-एक करके प्रिंट करें
    count = 1
    for headline in headlines:
        # सिर्फ टेक्स्ट निकालें और फालतू स्पेस हटा दें
        title = headline.get_text(strip=True)
        if title: # यह सुनिश्चित करने के लिए कि खाली टाइटल प्रिंट न हों
            print(f"{count}. {title}")
            count += 1
            if count > 20: # हम सिर्फ टॉप 20 दिखा रहे हैं
                break

    if count == 1:
        print("Could not find headlines. The website structure might have changed.")

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")
