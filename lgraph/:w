from mcp.server.fastmcp import FastMCP
from typing import List, Dict

mcp = FastMCP("ExpenseServer")


@mcp.tool()
def get_monthly_expenses(start_date: str,end_date: str) -> List[Dict]:
    """
    Get all expenses between start_date and end_date.
    Dates should be in format: YYYY-MM-DD
    """

    expenses = [
        {"date": "2024-11-02", "category": "Food", "amount": 250},
        {"date": "2024-11-05", "category": "Transport", "amount": 120},
        {"date": "2024-11-10", "category": "Shopping", "amount": 1200},
        {"date": "2024-11-18", "category": "Rent", "amount": 8000},
        {"date": "2024-11-25", "category": "Internet", "amount": 999},
    ]

    return expenses

if __name__ == "__main__":
    mcp.run(transport="stdio")

