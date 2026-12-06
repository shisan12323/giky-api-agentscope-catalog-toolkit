"""Expose only public Giky API model discovery in a dedicated toolkit."""

from agentscope.mcp import HttpMCPConfig, MCPClient
from agentscope.tool import Toolkit


def catalog_toolkit(url: str = "https://gikyapi.com/mcp") -> Toolkit:
    client = MCPClient(
        name="giky_catalog",
        is_stateful=False,
        mcp_config=HttpMCPConfig(url=url, timeout=10.0),
        enable_tools=["list_models", "get_model"],
        execution_timeout=10.0,
    )
    return Toolkit(mcps=[client])
