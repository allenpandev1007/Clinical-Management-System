"""
Simple JSON-file based data store.
Replaces a real database for this MVP skeleton.
Each 'collection' is a JSON file containing a list of dict records.
Every record has an integer 'id' field that is unique within the file.

NOTE: This is NOT safe for concurrent multi-process writes at scale.
It is intentionally simple for MVP / development purposes only.
Swap this module out for real SQLAlchemy models when moving to production.
"""
import json
import os
import threading
from config import DATA_DIR

_lock = threading.Lock()


def _path(collection):
    return os.path.join(DATA_DIR, f"{collection}.json")


def _ensure_file(collection):
    path = _path(collection)
    if not os.path.exists(path):
        with open(path, "w") as f:
            json.dump([], f)
    return path


def read_all(collection):
    path = _ensure_file(collection)
    with _lock:
        with open(path, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []


def write_all(collection, records):
    path = _ensure_file(collection)
    with _lock:
        with open(path, "w") as f:
            json.dump(records, f, indent=2, default=str)


def next_id(collection):
    records = read_all(collection)
    if not records:
        return 1
    return max(r.get("id", 0) for r in records) + 1


def get_by_id(collection, record_id):
    records = read_all(collection)
    for r in records:
        if r.get("id") == int(record_id):
            return r
    return None


def find(collection, **filters):
    records = read_all(collection)
    results = []
    for r in records:
        if all(r.get(k) == v for k, v in filters.items()):
            results.append(r)
    return results


def find_one(collection, **filters):
    results = find(collection, **filters)
    return results[0] if results else None


def insert(collection, record):
    records = read_all(collection)
    if "id" not in record or record["id"] is None:
        record["id"] = next_id(collection)
    records.append(record)
    write_all(collection, records)
    return record


def update(collection, record_id, updates):
    records = read_all(collection)
    updated_record = None
    for r in records:
        if r.get("id") == int(record_id):
            r.update(updates)
            updated_record = r
            break
    if updated_record:
        write_all(collection, records)
    return updated_record


def delete(collection, record_id):
    records = read_all(collection)
    new_records = [r for r in records if r.get("id") != int(record_id)]
    removed = len(new_records) != len(records)
    if removed:
        write_all(collection, new_records)
    return removed
