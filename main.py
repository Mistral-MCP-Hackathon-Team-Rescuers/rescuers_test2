import requests
from mcp.server.fastmcp import FastMCP
from pydantic import Field

mcp = FastMCP("Fairness MCP", port=3000, stateless_http=True, debug=True)

FASTAPI_BASE = "https://python-server-r8dp.onrender.com"  # or your Render URL

@mcp.tool(
    title="Fairness Check Tool",
    description="Call FastAPI fairness-check endpoint"
)
def call_fairness_check(
    y_true: list[int] = Field(description="Ground truth labels"),
    y_pred: list[int] = Field(description="Predicted labels"),
    sensitive_features: list[str] = Field(description="Sensitive attributes")
) -> dict:
    payload = {
        "y_true": y_true,
        "y_pred": y_pred,
        "sensitive_features": sensitive_features,
    }
    resp = requests.post(f"{FASTAPI_BASE}/fairness-check", json=payload)
    resp.raise_for_status()
    return resp.json()

if __name__ == "__main__":
    mcp.run(transport="streamable-http")