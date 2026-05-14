import asyncio
import sys
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport

SERVER_SCRIPT = Path(__file__).with_name("setup_erpnext.py")


async def main():
    transport = PythonStdioTransport(
        script_path=str(SERVER_SCRIPT),
        python_cmd=sys.executable,
    )

    async with Client(transport) as client:
        tools = await client.list_tools()
        print(f"Connected. {len(tools)} tool(s):")
        for t in tools:
            print(f"  - {t.name}: {t.description.splitlines()[0] if t.description else ''}")

        print("\nCalling list_doctype_records(doctype='Employee', limit=5) ...")
        result = await client.call_tool(
            "list_doctype_records",
            {"doctype": "Employee", "limit": 5},
        )
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
