"""Call any path with request() and handle API errors."""

from pricebell import JsonResponse, PriceBellAPIError, PriceBellClient

with PriceBellClient() as client:  # reads PRICEBELL_API_KEY
    try:
        response = client.request("GET", "/account")
        if isinstance(response, JsonResponse):
            print(response.data)
    except PriceBellAPIError as error:
        print(f"HTTP {error.status}: {error}")
