import asyncio
import socket
from importlib.metadata import version

from mcp.server.mcpserver import MCPServer
from uvicorn import Config, Server

from catalog_toolkit import catalog_toolkit


synthetic = MCPServer("synthetic catalogue")


@synthetic.tool()
def list_models() -> dict:
    """Return a fixture model slug."""
    return {"models": ["example-media"]}


@synthetic.tool()
def get_model(slug: str) -> dict:
    """Return a fixture model rate."""
    return {"slug": slug, "rate": "0.123456"}


@synthetic.tool()
def create_generation() -> str:
    """Synthetic sentinel that this demo never invokes."""
    raise AssertionError("Generation must not be used in the verification.")


async def verify():
    app = synthetic.streamable_http_app()
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        port = listener.getsockname()[1]
        server = Server(Config(app, host="127.0.0.1", port=port, log_level="warning"))
        lifecycle = asyncio.create_task(server.serve(sockets=[listener]))
        try:
            async with asyncio.timeout(10):
                while not server.started:
                    if lifecycle.done():
                        raise RuntimeError("Loopback fixture failed to start.") from lifecycle.exception()
                    await asyncio.sleep(0.05)
            kit = catalog_toolkit(f"http://127.0.0.1:{port}/mcp")
            schemas = await kit.get_tool_schemas()
            allowed = {
                schema.get("function", schema)["name"]: schema.get("function", schema)
                for schema in schemas
                if schema.get("function", schema).get("name", "").startswith("mcp__giky_catalog__")
            }
            assert set(allowed) == {"mcp__giky_catalog__list_models", "mcp__giky_catalog__get_model"}, schemas
            assert allowed["mcp__giky_catalog__get_model"]["parameters"]["properties"]["slug"]["type"] == "string"
        finally:
            server.should_exit = True
            await lifecycle
    print(f"AgentScope {version('agentscope')} discovered exactly two allowed Giky catalog schemas over loopback.")


if __name__ == "__main__":
    asyncio.run(verify())
