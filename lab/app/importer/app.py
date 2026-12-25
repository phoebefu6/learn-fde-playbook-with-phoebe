"""Reads each new export of the old letter system and saves the letters. Built from the session 3 drill.

Writes one log line for each file. The line never contains anything from a letter, only counts, line numbers and reasons.
"""
import csv
import json
import os
import re
from datetime import datetime
from urllib.parse import unquote_plus

import boto3

s3 = boto3.client("s3")
table = boto3.resource("dynamodb").Table(os.environ["TABLE"])
# Our name for a field, and the names that the old system has used for it, in small letters
COLUMNS = {"id": ["letter no", "reference"], "patient": ["patient no"], "received": ["received"],
           "wants": ["wants"], "missing": ["missing"], "changed": ["changed"]}


def find_columns(header):
    names = [name.strip().lower() for name in header]
    found = {field: names.index(name) for field, known in COLUMNS.items() for name in known if name in names}
    lost = [field for field in COLUMNS if field not in found]
    if lost:
        raise ValueError("no column for: " + ", ".join(lost))
    return found


def iso(text):
    """05/01/2027 becomes 2027-01-05, so that later dates are also larger as text. None if it is not a date."""
    try:
        return datetime.strptime(text, "%d/%m/%Y").date().isoformat()
    except ValueError:
        return None


def problem(letter):
    if not re.fullmatch(r"L-\d{3}", letter["id"]):
        return "bad letter number"
    if not letter["patient"]:
        return "no patient number"
    if not letter["received"] or not letter["changed"]:
        return "bad date"
    return None


def save(letter):
    """True if it was saved. A copy that is not newer changes nothing, so the same file can safely come twice."""
    try:
        table.put_item(Item=letter, ConditionExpression="attribute_not_exists(id) OR changed < :new",
                       ExpressionAttributeValues={":new": letter["changed"]})
        return True
    except table.meta.client.exceptions.ConditionalCheckFailedException:
        return False


def read_file(text):
    lines = text.splitlines()
    rows = list(csv.reader(lines, delimiter=";" if lines and ";" in lines[0] else ","))
    header = rows[0] if rows else []
    try:
        where = find_columns(header)
    except ValueError as error:
        return {"result": "file refused", "why": str(error), "columns": header}
    saved, not_newer, refused = 0, 0, []
    for number, row in enumerate(rows[1:], start=2):
        letter = {field: row[at].strip() if at < len(row) else "" for field, at in where.items()}
        letter["received"], letter["changed"] = iso(letter["received"]), iso(letter["changed"])
        reason = problem(letter)
        if reason:
            refused.append([number, reason])
        elif save(letter):
            saved += 1
        else:
            not_newer += 1
    return {"result": "done", "rows": len(rows) - 1, "saved": saved, "not_newer": not_newer, "refused": refused}


def lambda_handler(event, context):
    for record in event["Records"]:
        bucket, key = record["s3"]["bucket"]["name"], unquote_plus(record["s3"]["object"]["key"])
        text = s3.get_object(Bucket=bucket, Key=key)["Body"].read().decode("utf-8-sig")
        print(json.dumps({"file": key, **read_file(text)}))
