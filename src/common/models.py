from dataclasses import dataclass
import datetime
from decimal import Decimal

@dataclass
class Watch:
    watch_id: str
    url: str
    store: str
    target_price: Decimal | None
    sizes: list[str] | None

@dataclass
class VariantSnapshot:
    watch_id: str
    variant_id: str
    title: str
    price: Decimal
    compare_at_price: Decimal | None
    available: bool
    checked_at: datetime

@dataclass
class ProductSnapshot:
    watch_id: str
    title: str
    url: str
    checked_at: datetime
    variants: list[VariantSnapshot] | None