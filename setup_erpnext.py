import json
import os

import httpx
from dotenv import load_dotenv
from fastmcp import FastMCP

load_dotenv()

ERPNEXT_URL = os.environ["ERPNEXT_URL"].rstrip("/")
AUTH_HEADER = f"token {os.environ['ERPNEXT_API_KEY']}:{os.environ['ERPNEXT_API_SECRET']}"

mcp = FastMCP("elbrit-erpnext")

client = httpx.Client(
    base_url=ERPNEXT_URL,
    headers={"Authorization": AUTH_HEADER},
    timeout=30.0,
)


@mcp.tool()
def list_doctype_records(
    doctype: str,
    limit: int = 20,
    filters: dict | None = None,
    fields: list[str] | None = None,
) -> list[dict]:
    """
    List records of any DocType. Read-only.

    Args:
        doctype: e.g. "Employee"
        limit: max records to return (capped at 100)
        filters: Frappe filter dict, e.g. {"status": "A"}
        fields: fieldnames to return, defaults to ["name"]
    """
    limit = min(limit, 100)
    params = {
        "doctype": doctype,
        "limit_page_length": limit,
        "fields": json.dumps(fields or ["name"]),
    }
    if filters:
        params["filters"] = json.dumps(filters)

    r = client.get("/api/method/frappe.client.get_list", params=params)
    r.raise_for_status()
    return r.json()["message"]


if __name__ == "__main__":
    mcp.run(transport="stdio")
