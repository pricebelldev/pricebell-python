"""Generated from the PriceBell OpenAPI document. Do not edit by hand."""

from __future__ import annotations

from .models import EndpointDefinition

ENDPOINTS: dict[str, EndpointDefinition] = {
    "check_product": EndpointDefinition(
        path="/products/{id}/check",
        methods=("POST",),
        response="json",
        required=("id",),
    ),
    "compare_regions": EndpointDefinition(
        path="/products/{id}/compare",
        methods=("GET",),
        response="json",
        required=("id",),
    ),
    "delete_product": EndpointDefinition(
        path="/products/{id}",
        methods=("DELETE",),
        response="json",
        required=("id",),
    ),
    "get_account": EndpointDefinition(
        path="/account",
        methods=("GET",),
        response="json",
        required=(),
    ),
    "get_google_product_history": EndpointDefinition(
        path="/history",
        methods=("GET",),
        response="json",
        required=("google_product_id",),
    ),
    "get_product": EndpointDefinition(
        path="/products/{id}",
        methods=("GET",),
        response="json",
        required=("id",),
    ),
    "get_sellers": EndpointDefinition(
        path="/products/{id}/sellers",
        methods=("GET",),
        response="json",
        required=("id",),
    ),
    "leave_comparison": EndpointDefinition(
        path="/products/{id}/compare",
        methods=("DELETE",),
        response="json",
        required=("id",),
    ),
    "list_products": EndpointDefinition(
        path="/products",
        methods=("GET",),
        response="json",
        required=(),
    ),
    "search_google_shopping": EndpointDefinition(
        path="/search",
        methods=("GET",),
        response="json",
        required=("query",),
    ),
    "track_in_regions": EndpointDefinition(
        path="/products/{id}/compare",
        methods=("POST",),
        response="json",
        required=(
            "id",
            "regions",
        ),
    ),
    "track_product": EndpointDefinition(
        path="/products",
        methods=("POST",),
        response="json",
        required=("product",),
    ),
    "update_comparison": EndpointDefinition(
        path="/products/{id}/compare",
        methods=("PATCH",),
        response="json",
        required=("id",),
    ),
    "update_product": EndpointDefinition(
        path="/products/{id}",
        methods=("PATCH",),
        response="json",
        required=("id",),
    ),
}
