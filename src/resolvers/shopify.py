import datetime
import time
import requests
from .base import Resolver, ResolverError
from .http import get_json, make_session

class ShopifyResolver(Resolver):
    store = "shopify"

    def _json_url(self, watch) -> str:
        # Shopify product pages have a JSON endpoint at /products/<handle>.json
        # Example: https://examplestore.myshopify.com/products/example-product.json
        if not self.can_handle(watch.url):
            raise ResolverError(f"Cannot handle URL: {watch.url}")

        # Extract the product handle from the URL
        try:
            handle = watch.url.split("/products/")[1].split(".json")[0]
        except IndexError:
            raise ResolverError(f"Invalid Shopify product URL: {watch.url}")

        return f"https://{watch.url.split('/')[2]}/products/{handle}.json"

    def _to_snapshot(self, watch, product_data) -> dict:
        # Convert the Shopify product data into a ProductSnapshot
        variants = []
        for variant in product_data.get("product", {}).get("variants", []):
            variants.append({
                "watch_id": watch.watch_id,
                "variant_id": str(variant.get("id")),
                "title": variant.get("title"),
                "price": float(variant.get("price")),
                "compare_at_price": float(variant.get("compare_at_price")) if variant.get("compare_at_price") else None,
                "available": variant.get("available"),
                "checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat()
            })

        return {
            "watch_id": watch.watch_id,
            "title": product_data.get("product", {}).get("title"),
            "url": watch.url,
            "checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "variants": variants
        }

    def can_handle(self, url: str) -> bool:
        return "myshopify.com" in url

    def resolve(self, watch) -> dict:
        # Shopify product pages have a JSON endpoint at /products/<handle>.json
        # Example: https://examplestore.myshopify.com/products/example-product.json
        if not self.can_handle(watch.url):
            raise ResolverError(f"Cannot handle URL: {watch.url}")
            

        # Extract the product handle from the URL
        json_url = self._json_url(watch)
        session = make_session()

        try:
            response = get_json(session, json_url)
        except requests.RequestException as e:
            raise ResolverError(f"Failed to fetch product data: {e}")

        return self._to_snapshot(watch, response)