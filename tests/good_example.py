from typing import Annotated, Optional
from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel, BeforeValidator, Field, ValidationError

# 1. Reusable cleaning helpers for messy scraped strings
def clean_price(value: object) -> object:
    if isinstance(value, str):
        # Turn "₹ 1,499.50" or "$29.99" into "1499.50"
        cleaned = value.replace("₹", "").replace("$", "").replace(",", "").strip()
        return cleaned if cleaned else None
    return value

def empty_str_to_none(value: object) -> object:
    if isinstance(value, str) and value.strip().lower() in ("", "n/a", "none", "-"):
        return None
    return value

# 2. Custom annotated types you can reuse across all your models
CleanPrice = Annotated[Decimal, BeforeValidator(clean_price)]
OptionalText = Annotated[Optional[str], BeforeValidator(empty_str_to_none)]

# 3. Database-ready Pydantic schema
class ProductDBSchema(BaseModel):
    sku: str = Field(min_length=3, max_length=50)
    title: str = Field(min_length=1)
    price: CleanPrice = Field(gt=0)  # Must be > 0 after cleaning
    rating: Annotated[Optional[float], BeforeValidator(empty_str_to_none)] = Field(
        default=None, ge=0.0, le=5.0
    )
    brand: OptionalText = None
    scraped_at: datetime = Field(default_factory=datetime.utcnow)

# --- Example Usage ---
raw_scraped_item = {
    "sku": "IPH-16-128",
    "title": "  iPhone 16 (128 GB)  ",
    "price": "₹ 79,900.00",
    "rating": "N/A",
    "brand": "",
    "random_html_junk": "<div>ignore me</div>",
}

try:
    clean_record = ProductDBSchema.model_validate(raw_scraped_item)
    # Ready for SQLAlchemy, psycopg, PyMongo, or Supabase!
    db_dict = clean_record.model_dump()
    print(db_dict)
    # {'sku': 'IPH-16-128', 'title': '  iPhone 16 (128 GB)  ', 'price': Decimal('79900.00'), ...}
except ValidationError as e:
    # Log bad scraped rows without crashing the whole scraper
    print("Skipped invalid row:", e.errors())
