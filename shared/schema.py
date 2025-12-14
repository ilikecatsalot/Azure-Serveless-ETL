def validate_record(record: dict) -> bool:
    required_fields = ["id", "name", "amount"]
    return all(field in record for field in required_fields)


def normalize_record(record: dict) -> dict:
    record["amount"] = float(record["amount"])
    record["name"] = record["name"].strip().lower()
    return record
