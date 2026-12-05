"""Call the featured endpoint and print the JSON result."""

import json
import os

from pricebell import PriceBellClient

with PriceBellClient(os.environ["PRICEBELL_API_KEY"]) as client:
    response = client.search_google_shopping(query="airpods pro 2")
    print(json.dumps(response.data, indent=2))
