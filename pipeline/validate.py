REQUIRED_COLUMNS = [
    "order_id",
    "order_date",
    "customer_id",
    "country",
    "product",
    "quantity",
    "unit_price",
]
MAX_REJECT_RATE = 0.20


class DataQualityError(Exception):
    """Raised when data is not good enough to continue."""


def check_schema(df):
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise DataQualityError(f"Missing columns: {missing}")
    if len(df) == 0:
        raise DataQualityError("The file contains no rows")


def check_reject_rate(n_total, n_rejected, max_rate=MAX_REJECT_RATE):
    if n_total == 0:
        raise DataQualityError("Cannot calculate reject rate: no rows")
    rate = n_rejected / n_total
    if rate > max_rate:
        raise DataQualityError(
            f"Reject rate {rate:.0%} exceeds limit {max_rate:.0%} "
            f"({n_rejected}/{n_total} rows rejected)"
        )
