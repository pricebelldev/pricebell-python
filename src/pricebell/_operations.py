"""Generated from the PriceBell OpenAPI document. Do not edit by hand."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any, Literal, cast

from ._serialization import JSON_NULL
from .models import APIResponse, JsonResponse, RequestOptions


class _SyncOperations:
    """Generated PriceBell endpoint methods."""

    __slots__ = ()

    def _call(
        self, name: str, params: dict[str, Any], options: RequestOptions | None
    ) -> APIResponse:
        raise NotImplementedError

    def check_product(
        self,
        *,
        id: str,
        wait: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Check the price now. Asks for a check right away (1 credit), at most once per 5 minutes; earlier calls return the product unchanged. A paused product has to be resumed first. The check runs in the background; with wait=true the answer waits for it. Read last_e…

        ``POST /products/{id}/check``

        Args:
            id: product_id returned when the product was added
            wait: Answer once the check is done (up to 45 seconds)
        """
        return cast(
            JsonResponse, self._call("check_product", {"id": id, "wait": wait}, request_options)
        )

    def compare_regions(
        self,
        *,
        id: str,
        currency: Literal["EUR", "USD", "GBP"] | str | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Compare a product across countries. The same product tracked in several countries, cheapest first: each country's local price, the price converted into the comparison's currency, and how much dearer it is than the cheapest (gap_percent). home is the country the comparison st…

        ``GET /products/{id}/compare``

        Args:
            id: product_id of any of the compared products
            currency: Currency the prices are converted into; the comparison keeps the last one chosen (EUR or USD at first, after the account's language)
        """
        return cast(
            JsonResponse,
            self._call("compare_regions", {"id": id, "currency": currency}, request_options),
        )

    def delete_product(
        self,
        *,
        id: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Stop tracking a product. Removes the product and its price history.

        ``DELETE /products/{id}``

        Args:
            id: product_id returned when the product was added
        """
        return cast(JsonResponse, self._call("delete_product", {"id": id}, request_options))

    def get_account(
        self,
        *,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Plan and remaining credits. Your plan, the credits left (monthly allowance and packs), how many products you track and the credits they use per month, the credits each alert email costs, the days of history you can read and, on the free plan, the API and MCP requests…

        ``GET /account``
        """
        return cast(JsonResponse, self._call("get_account", {}, request_options))

    def get_google_product_history(
        self,
        *,
        google_product_id: str,
        marketplace: Literal[
            "us",
            "gb",
            "fr",
            "de",
            "es",
            "it",
            "nl",
            "be",
            "at",
            "ch",
            "ie",
            "pt",
            "pl",
            "se",
            "dk",
            "no",
            "fi",
            "cz",
            "hu",
            "ro",
            "gr",
            "ca",
            "mx",
            "br",
            "ar",
            "cl",
            "co",
            "au",
            "nz",
            "in",
            "sg",
            "ae",
            "za",
        ]
        | str
        | None = None,
        days: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Price history of any product ID. Every price PriceBell read for a product ID on a marketplace over the period, whoever tracks it, oldest first, with the lowest, highest and average of those prices. A price the store gave in another currency than the marketplace's isn't pa…

        ``GET /history``

        Args:
            google_product_id: Google Shopping product ID (the catalogid in a Google Shopping link)
            marketplace: Country whose Google Shopping results are read, in its currency, e.g. us (US): us (USD), gb (GBP), fr (EUR), de (EUR), es (EUR), it (EUR), nl (EUR), be (EUR), at (EUR), ch (CHF), ie (EUR), pt (EUR),…
            days: History period in days. The free plan reads the last 30: history_days says which period was returned.
        """
        return cast(
            JsonResponse,
            self._call(
                "get_google_product_history",
                {"google_product_id": google_product_id, "marketplace": marketplace, "days": days},
                request_options,
            ),
        )

    def get_product(
        self,
        *,
        id: str,
        days: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Get a product and its price history. The product's latest state and every price read of the period, oldest first. The history covers every read of this product ID on this marketplace, including those made before you added it, so a product added today can come with months of p…

        ``GET /products/{id}``

        Args:
            id: product_id returned when the product was added
            days: History period in days. The free plan reads the last 30: history_days says which period was returned.
        """
        return cast(
            JsonResponse, self._call("get_product", {"id": id, "days": days}, request_options)
        )

    def get_sellers(
        self,
        *,
        id: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Get a product's sellers. The sellers of a tracked product at its latest check, cheapest first: each offer that is the product as sold new (accessories, used, refurbished and rental offers, copies and multipacks are left out by the check), who sells it, its price a…

        ``GET /products/{id}/sellers``

        Args:
            id: product_id
        """
        return cast(JsonResponse, self._call("get_sellers", {"id": id}, request_options))

    def leave_comparison(
        self,
        *,
        id: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Take a product out of its comparison. The product leaves its comparison and stays tracked on its own.

        ``DELETE /products/{id}/compare``

        Args:
            id: product_id of any of the compared products
        """
        return cast(JsonResponse, self._call("leave_comparison", {"id": id}, request_options))

    def list_products(
        self,
        *,
        google_product_id: str | None = None,
        marketplace: Literal[
            "us",
            "gb",
            "fr",
            "de",
            "es",
            "it",
            "nl",
            "be",
            "at",
            "ch",
            "ie",
            "pt",
            "pl",
            "se",
            "dk",
            "no",
            "fi",
            "cz",
            "hu",
            "ro",
            "gr",
            "ca",
            "mx",
            "br",
            "ar",
            "cl",
            "co",
            "au",
            "nz",
            "in",
            "sg",
            "ae",
            "za",
        ]
        | str
        | None = None,
        filter: Literal["all", "drops", "target", "out_of_stock", "attention", "paused"]
        | str
        | None = None,
        page: int | None = None,
        limit: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """List tracked products. Your watchlist, newest first, with each product's latest state and its recent prices (trend). Filter with google_product_id (and marketplace) to know if a product is tracked, or with filter to get the same lists as the app's tabs.

        ``GET /products``

        Args:
            google_product_id: Only this product ID
            marketplace: Only this Google Shopping store
            filter: Only the products of one of the app's watchlist filters. all: Every tracked product (default). drops: Cheaper now than when the product was added. target: At or below its target price. out_of_stock:…
            page: Page number
            limit: Products per page
        """
        return cast(
            JsonResponse,
            self._call(
                "list_products",
                {
                    "google_product_id": google_product_id,
                    "marketplace": marketplace,
                    "filter": filter,
                    "page": page,
                    "limit": limit,
                },
                request_options,
            ),
        )

    def search_google_shopping(
        self,
        *,
        query: str,
        marketplace: Literal[
            "us",
            "gb",
            "fr",
            "de",
            "es",
            "it",
            "nl",
            "be",
            "at",
            "ch",
            "ie",
            "pt",
            "pl",
            "se",
            "dk",
            "no",
            "fi",
            "cz",
            "hu",
            "ro",
            "gr",
            "ca",
            "mx",
            "br",
            "ar",
            "cl",
            "co",
            "au",
            "nz",
            "in",
            "sg",
            "ae",
            "za",
        ]
        | str
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Search Google Shopping. Google Shopping search results (sponsored included), to find the product ID of a product. Free, limited to 30 searches per hour.

        ``GET /search``

        Args:
            query: Keywords
            marketplace: Country whose Google Shopping results are read, in its currency, e.g. us (US): us (USD), gb (GBP), fr (EUR), de (EUR), es (EUR), it (EUR), nl (EUR), be (EUR), at (EUR), ch (CHF), ie (EUR), pt (EUR),…
        """
        return cast(
            JsonResponse,
            self._call(
                "search_google_shopping",
                {"query": query, "marketplace": marketplace},
                request_options,
            ),
        )

    def track_in_regions(
        self,
        *,
        id: str,
        regions: Sequence[
            Literal[
                "us",
                "gb",
                "fr",
                "de",
                "es",
                "it",
                "nl",
                "be",
                "at",
                "ch",
                "ie",
                "pt",
                "pl",
                "se",
                "dk",
                "no",
                "fi",
                "cz",
                "hu",
                "ro",
                "gr",
                "ca",
                "mx",
                "br",
                "ar",
                "cl",
                "co",
                "au",
                "nz",
                "in",
                "sg",
                "ae",
                "za",
            ]
            | str
        ],
        currency: Literal["EUR", "USD", "GBP"] | str | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Also track a product in other countries. Tracks the same product in other countries, each one a product of your watchlist (its own checks and credits, within your plan's product limit: all of them fit, or none is added), searched there with the product's title, with its drop aler…

        ``POST /products/{id}/compare``

        Args:
            id: product_id of any of the compared products
            regions: Countries (marketplace ids) to also track the product in
            currency: Currency the prices are converted into; the comparison keeps the last one chosen (EUR or USD at first, after the account's language)
        """
        return cast(
            JsonResponse,
            self._call(
                "track_in_regions",
                {"id": id, "regions": regions, "currency": currency},
                request_options,
            ),
        )

    def track_product(
        self,
        *,
        product: str,
        marketplace: Literal[
            "us",
            "gb",
            "fr",
            "de",
            "es",
            "it",
            "nl",
            "be",
            "at",
            "ch",
            "ie",
            "pt",
            "pl",
            "se",
            "dk",
            "no",
            "fi",
            "cz",
            "hu",
            "ro",
            "gr",
            "ca",
            "mx",
            "br",
            "ar",
            "cl",
            "co",
            "au",
            "nz",
            "in",
            "sg",
            "ae",
            "za",
        ]
        | str
        | None = None,
        target_price: int | float | None = None,
        interval_minutes: int | None = None,
        wait: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Track a product. Adds a product ID or a Google Shopping link to your watchlist. A product ID alone works only for a product PriceBell already knows in that country (a search result, or one added by its link before): otherwise send its Google Shopping link.…

        ``POST /products``

        Args:
            product: product ID (6883422599141817139) or Google Shopping product link. A product ID alone works only for a product PriceBell already knows in that country (a search result, or one added by its link before…
            marketplace: Country whose Google Shopping results are read, in its currency, e.g. us (US): us (USD), gb (GBP), fr (EUR), de (EUR), es (EUR), it (EUR), nl (EUR), be (EUR), at (EUR), ch (CHF), ie (EUR), pt (EUR),…
            target_price: Email the owner when the price goes at or below this amount (on the free plan, for the first 5 products with an alert). null removes it.
            interval_minutes: Minutes between two checks (1440 = daily). Checks faster than daily need a plan or a credit pack: every 60 minutes with a pack or Starter, 30 with Pro, 30 with Business, 5 with Scale, 5 with Volume,…
            wait: Answer once the first check is done (up to 45 seconds)
        """
        return cast(
            JsonResponse,
            self._call(
                "track_product",
                {
                    "product": product,
                    "marketplace": marketplace,
                    "target_price": target_price,
                    "interval_minutes": interval_minutes,
                    "wait": wait,
                },
                request_options,
            ),
        )

    def update_comparison(
        self,
        *,
        id: str,
        currency: Literal["EUR", "USD", "GBP"] | str | None = None,
        alert: bool | None = None,
        alert_percent: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Set the comparison's currency and alert. The currency prices are converted into, and the "cheaper in another country" alert: an email (and chat channels) when another country's converted price is at least alert_percent below home's, once when it gets there, then again only after…

        ``PATCH /products/{id}/compare``

        Args:
            id: product_id of any of the compared products
            currency: Currency the prices are converted into; the comparison keeps the last one chosen (EUR or USD at first, after the account's language)
            alert: Turn the alert on or off
            alert_percent: How much cheaper, in %, another country has to be
        """
        return cast(
            JsonResponse,
            self._call(
                "update_comparison",
                {"id": id, "currency": currency, "alert": alert, "alert_percent": alert_percent},
                request_options,
            ),
        )

    def update_product(
        self,
        *,
        id: str,
        target_price: int | float | None = None,
        interval_minutes: int | None = None,
        alert_on_drop: bool | None = None,
        paused: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Change alerts and checks. Target price, drop alerts, check interval, or pause. Send only what changes. On the free plan, alerts (price drop, offered again, target price) email for the first 5 products added among the active ones with an alert set; the others stay t…

        ``PATCH /products/{id}``

        Args:
            id: product_id returned when the product was added
            target_price: Email the owner when the price goes at or below this amount (on the free plan, for the first 5 products with an alert). null removes it.
            interval_minutes: Minutes between two checks (1440 = daily). Checks faster than daily need a plan or a credit pack: every 60 minutes with a pack or Starter, 30 with Pro, 30 with Business, 5 with Scale, 5 with Volume,…
            alert_on_drop: Email when the price drops or the product is offered again (on the free plan, for the first 5 products with an alert)
            paused: Stop checking (and charging) for now; false resumes, unless our team paused it (paused_by_team)
        """
        return cast(
            JsonResponse,
            self._call(
                "update_product",
                {
                    "id": id,
                    "target_price": target_price,
                    "interval_minutes": interval_minutes,
                    "alert_on_drop": alert_on_drop,
                    "paused": paused,
                },
                request_options,
            ),
        )

    def clear_target_price(
        self, *, id: str, request_options: RequestOptions | None = None
    ) -> JsonResponse:
        """Remove the product's target price.

        ``PATCH /products/{id}`` with the body ``{"target_price": null}``. ``update_product(target_price=None)``
        cannot do it, because ``None`` values are never sent.

        Args:
            id: product_id returned when the product was added
        """
        return cast(
            JsonResponse,
            self._call("update_product", {"id": id, "target_price": JSON_NULL}, request_options),
        )


class _AsyncOperations:
    """Generated PriceBell endpoint methods."""

    __slots__ = ()

    async def _call(
        self, name: str, params: dict[str, Any], options: RequestOptions | None
    ) -> APIResponse:
        raise NotImplementedError

    async def check_product(
        self,
        *,
        id: str,
        wait: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Check the price now. Asks for a check right away (1 credit), at most once per 5 minutes; earlier calls return the product unchanged. A paused product has to be resumed first. The check runs in the background; with wait=true the answer waits for it. Read last_e…

        ``POST /products/{id}/check``

        Args:
            id: product_id returned when the product was added
            wait: Answer once the check is done (up to 45 seconds)
        """
        return cast(
            JsonResponse,
            await self._call("check_product", {"id": id, "wait": wait}, request_options),
        )

    async def compare_regions(
        self,
        *,
        id: str,
        currency: Literal["EUR", "USD", "GBP"] | str | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Compare a product across countries. The same product tracked in several countries, cheapest first: each country's local price, the price converted into the comparison's currency, and how much dearer it is than the cheapest (gap_percent). home is the country the comparison st…

        ``GET /products/{id}/compare``

        Args:
            id: product_id of any of the compared products
            currency: Currency the prices are converted into; the comparison keeps the last one chosen (EUR or USD at first, after the account's language)
        """
        return cast(
            JsonResponse,
            await self._call("compare_regions", {"id": id, "currency": currency}, request_options),
        )

    async def delete_product(
        self,
        *,
        id: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Stop tracking a product. Removes the product and its price history.

        ``DELETE /products/{id}``

        Args:
            id: product_id returned when the product was added
        """
        return cast(JsonResponse, await self._call("delete_product", {"id": id}, request_options))

    async def get_account(
        self,
        *,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Plan and remaining credits. Your plan, the credits left (monthly allowance and packs), how many products you track and the credits they use per month, the credits each alert email costs, the days of history you can read and, on the free plan, the API and MCP requests…

        ``GET /account``
        """
        return cast(JsonResponse, await self._call("get_account", {}, request_options))

    async def get_google_product_history(
        self,
        *,
        google_product_id: str,
        marketplace: Literal[
            "us",
            "gb",
            "fr",
            "de",
            "es",
            "it",
            "nl",
            "be",
            "at",
            "ch",
            "ie",
            "pt",
            "pl",
            "se",
            "dk",
            "no",
            "fi",
            "cz",
            "hu",
            "ro",
            "gr",
            "ca",
            "mx",
            "br",
            "ar",
            "cl",
            "co",
            "au",
            "nz",
            "in",
            "sg",
            "ae",
            "za",
        ]
        | str
        | None = None,
        days: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Price history of any product ID. Every price PriceBell read for a product ID on a marketplace over the period, whoever tracks it, oldest first, with the lowest, highest and average of those prices. A price the store gave in another currency than the marketplace's isn't pa…

        ``GET /history``

        Args:
            google_product_id: Google Shopping product ID (the catalogid in a Google Shopping link)
            marketplace: Country whose Google Shopping results are read, in its currency, e.g. us (US): us (USD), gb (GBP), fr (EUR), de (EUR), es (EUR), it (EUR), nl (EUR), be (EUR), at (EUR), ch (CHF), ie (EUR), pt (EUR),…
            days: History period in days. The free plan reads the last 30: history_days says which period was returned.
        """
        return cast(
            JsonResponse,
            await self._call(
                "get_google_product_history",
                {"google_product_id": google_product_id, "marketplace": marketplace, "days": days},
                request_options,
            ),
        )

    async def get_product(
        self,
        *,
        id: str,
        days: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Get a product and its price history. The product's latest state and every price read of the period, oldest first. The history covers every read of this product ID on this marketplace, including those made before you added it, so a product added today can come with months of p…

        ``GET /products/{id}``

        Args:
            id: product_id returned when the product was added
            days: History period in days. The free plan reads the last 30: history_days says which period was returned.
        """
        return cast(
            JsonResponse, await self._call("get_product", {"id": id, "days": days}, request_options)
        )

    async def get_sellers(
        self,
        *,
        id: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Get a product's sellers. The sellers of a tracked product at its latest check, cheapest first: each offer that is the product as sold new (accessories, used, refurbished and rental offers, copies and multipacks are left out by the check), who sells it, its price a…

        ``GET /products/{id}/sellers``

        Args:
            id: product_id
        """
        return cast(JsonResponse, await self._call("get_sellers", {"id": id}, request_options))

    async def leave_comparison(
        self,
        *,
        id: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Take a product out of its comparison. The product leaves its comparison and stays tracked on its own.

        ``DELETE /products/{id}/compare``

        Args:
            id: product_id of any of the compared products
        """
        return cast(JsonResponse, await self._call("leave_comparison", {"id": id}, request_options))

    async def list_products(
        self,
        *,
        google_product_id: str | None = None,
        marketplace: Literal[
            "us",
            "gb",
            "fr",
            "de",
            "es",
            "it",
            "nl",
            "be",
            "at",
            "ch",
            "ie",
            "pt",
            "pl",
            "se",
            "dk",
            "no",
            "fi",
            "cz",
            "hu",
            "ro",
            "gr",
            "ca",
            "mx",
            "br",
            "ar",
            "cl",
            "co",
            "au",
            "nz",
            "in",
            "sg",
            "ae",
            "za",
        ]
        | str
        | None = None,
        filter: Literal["all", "drops", "target", "out_of_stock", "attention", "paused"]
        | str
        | None = None,
        page: int | None = None,
        limit: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """List tracked products. Your watchlist, newest first, with each product's latest state and its recent prices (trend). Filter with google_product_id (and marketplace) to know if a product is tracked, or with filter to get the same lists as the app's tabs.

        ``GET /products``

        Args:
            google_product_id: Only this product ID
            marketplace: Only this Google Shopping store
            filter: Only the products of one of the app's watchlist filters. all: Every tracked product (default). drops: Cheaper now than when the product was added. target: At or below its target price. out_of_stock:…
            page: Page number
            limit: Products per page
        """
        return cast(
            JsonResponse,
            await self._call(
                "list_products",
                {
                    "google_product_id": google_product_id,
                    "marketplace": marketplace,
                    "filter": filter,
                    "page": page,
                    "limit": limit,
                },
                request_options,
            ),
        )

    async def search_google_shopping(
        self,
        *,
        query: str,
        marketplace: Literal[
            "us",
            "gb",
            "fr",
            "de",
            "es",
            "it",
            "nl",
            "be",
            "at",
            "ch",
            "ie",
            "pt",
            "pl",
            "se",
            "dk",
            "no",
            "fi",
            "cz",
            "hu",
            "ro",
            "gr",
            "ca",
            "mx",
            "br",
            "ar",
            "cl",
            "co",
            "au",
            "nz",
            "in",
            "sg",
            "ae",
            "za",
        ]
        | str
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Search Google Shopping. Google Shopping search results (sponsored included), to find the product ID of a product. Free, limited to 30 searches per hour.

        ``GET /search``

        Args:
            query: Keywords
            marketplace: Country whose Google Shopping results are read, in its currency, e.g. us (US): us (USD), gb (GBP), fr (EUR), de (EUR), es (EUR), it (EUR), nl (EUR), be (EUR), at (EUR), ch (CHF), ie (EUR), pt (EUR),…
        """
        return cast(
            JsonResponse,
            await self._call(
                "search_google_shopping",
                {"query": query, "marketplace": marketplace},
                request_options,
            ),
        )

    async def track_in_regions(
        self,
        *,
        id: str,
        regions: Sequence[
            Literal[
                "us",
                "gb",
                "fr",
                "de",
                "es",
                "it",
                "nl",
                "be",
                "at",
                "ch",
                "ie",
                "pt",
                "pl",
                "se",
                "dk",
                "no",
                "fi",
                "cz",
                "hu",
                "ro",
                "gr",
                "ca",
                "mx",
                "br",
                "ar",
                "cl",
                "co",
                "au",
                "nz",
                "in",
                "sg",
                "ae",
                "za",
            ]
            | str
        ],
        currency: Literal["EUR", "USD", "GBP"] | str | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Also track a product in other countries. Tracks the same product in other countries, each one a product of your watchlist (its own checks and credits, within your plan's product limit: all of them fit, or none is added), searched there with the product's title, with its drop aler…

        ``POST /products/{id}/compare``

        Args:
            id: product_id of any of the compared products
            regions: Countries (marketplace ids) to also track the product in
            currency: Currency the prices are converted into; the comparison keeps the last one chosen (EUR or USD at first, after the account's language)
        """
        return cast(
            JsonResponse,
            await self._call(
                "track_in_regions",
                {"id": id, "regions": regions, "currency": currency},
                request_options,
            ),
        )

    async def track_product(
        self,
        *,
        product: str,
        marketplace: Literal[
            "us",
            "gb",
            "fr",
            "de",
            "es",
            "it",
            "nl",
            "be",
            "at",
            "ch",
            "ie",
            "pt",
            "pl",
            "se",
            "dk",
            "no",
            "fi",
            "cz",
            "hu",
            "ro",
            "gr",
            "ca",
            "mx",
            "br",
            "ar",
            "cl",
            "co",
            "au",
            "nz",
            "in",
            "sg",
            "ae",
            "za",
        ]
        | str
        | None = None,
        target_price: int | float | None = None,
        interval_minutes: int | None = None,
        wait: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Track a product. Adds a product ID or a Google Shopping link to your watchlist. A product ID alone works only for a product PriceBell already knows in that country (a search result, or one added by its link before): otherwise send its Google Shopping link.…

        ``POST /products``

        Args:
            product: product ID (6883422599141817139) or Google Shopping product link. A product ID alone works only for a product PriceBell already knows in that country (a search result, or one added by its link before…
            marketplace: Country whose Google Shopping results are read, in its currency, e.g. us (US): us (USD), gb (GBP), fr (EUR), de (EUR), es (EUR), it (EUR), nl (EUR), be (EUR), at (EUR), ch (CHF), ie (EUR), pt (EUR),…
            target_price: Email the owner when the price goes at or below this amount (on the free plan, for the first 5 products with an alert). null removes it.
            interval_minutes: Minutes between two checks (1440 = daily). Checks faster than daily need a plan or a credit pack: every 60 minutes with a pack or Starter, 30 with Pro, 30 with Business, 5 with Scale, 5 with Volume,…
            wait: Answer once the first check is done (up to 45 seconds)
        """
        return cast(
            JsonResponse,
            await self._call(
                "track_product",
                {
                    "product": product,
                    "marketplace": marketplace,
                    "target_price": target_price,
                    "interval_minutes": interval_minutes,
                    "wait": wait,
                },
                request_options,
            ),
        )

    async def update_comparison(
        self,
        *,
        id: str,
        currency: Literal["EUR", "USD", "GBP"] | str | None = None,
        alert: bool | None = None,
        alert_percent: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Set the comparison's currency and alert. The currency prices are converted into, and the "cheaper in another country" alert: an email (and chat channels) when another country's converted price is at least alert_percent below home's, once when it gets there, then again only after…

        ``PATCH /products/{id}/compare``

        Args:
            id: product_id of any of the compared products
            currency: Currency the prices are converted into; the comparison keeps the last one chosen (EUR or USD at first, after the account's language)
            alert: Turn the alert on or off
            alert_percent: How much cheaper, in %, another country has to be
        """
        return cast(
            JsonResponse,
            await self._call(
                "update_comparison",
                {"id": id, "currency": currency, "alert": alert, "alert_percent": alert_percent},
                request_options,
            ),
        )

    async def update_product(
        self,
        *,
        id: str,
        target_price: int | float | None = None,
        interval_minutes: int | None = None,
        alert_on_drop: bool | None = None,
        paused: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Change alerts and checks. Target price, drop alerts, check interval, or pause. Send only what changes. On the free plan, alerts (price drop, offered again, target price) email for the first 5 products added among the active ones with an alert set; the others stay t…

        ``PATCH /products/{id}``

        Args:
            id: product_id returned when the product was added
            target_price: Email the owner when the price goes at or below this amount (on the free plan, for the first 5 products with an alert). null removes it.
            interval_minutes: Minutes between two checks (1440 = daily). Checks faster than daily need a plan or a credit pack: every 60 minutes with a pack or Starter, 30 with Pro, 30 with Business, 5 with Scale, 5 with Volume,…
            alert_on_drop: Email when the price drops or the product is offered again (on the free plan, for the first 5 products with an alert)
            paused: Stop checking (and charging) for now; false resumes, unless our team paused it (paused_by_team)
        """
        return cast(
            JsonResponse,
            await self._call(
                "update_product",
                {
                    "id": id,
                    "target_price": target_price,
                    "interval_minutes": interval_minutes,
                    "alert_on_drop": alert_on_drop,
                    "paused": paused,
                },
                request_options,
            ),
        )

    async def clear_target_price(
        self, *, id: str, request_options: RequestOptions | None = None
    ) -> JsonResponse:
        """Remove the product's target price.

        ``PATCH /products/{id}`` with the body ``{"target_price": null}``. ``update_product(target_price=None)``
        cannot do it, because ``None`` values are never sent.

        Args:
            id: product_id returned when the product was added
        """
        return cast(
            JsonResponse,
            await self._call(
                "update_product", {"id": id, "target_price": JSON_NULL}, request_options
            ),
        )
