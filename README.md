# A catalog-only Giky API toolkit for AgentScope

Build a media planning step that exposes just two [Giky API](https://gikyapi.com/) MCP tools to AgentScope. The user can compare public model options and required parameters before handing a draft to a separate generation workflow.

The toolkit registers the documented `list_models` and `get_model` tools from the Streamable HTTP server. It does not supply an authorization header. Use a separate, caller-authorized integration for private task reads or generation. The toolkit's list is a capability filter for this AgentScope client. Server-side permissions protect a Giky account independently. Job creation can spend prepaid credits.

## Check it with a local fixture

Use Python 3.11 or later. Install the pinned dependencies in a virtual environment and run the verification:

    python -m pip install -r requirements.txt
    python verify.py

The fixture starts the real MCP SDK on loopback and advertises two read-only tools plus an extra synthetic tool. AgentScope should expose exactly `mcp__giky_catalog__list_models` and `mcp__giky_catalog__get_model`, while preserving the sample input schema. It invokes no fixture tool, model provider, real Giky endpoint, or generation.

## Integrate a catalog step

    from catalog_toolkit import catalog_toolkit

    toolkit = catalog_toolkit()
    schemas = await toolkit.get_tool_schemas()

Use the schemas in your own AgentScope planning logic. Review the live endpoint permission and run it only within your authorized workflow. See [Giky API MCP setup](https://gikyapi.com/docs/mcp/) and the [AgentScope project](https://github.com/agentscope-ai/agentscope) for the tool and client contracts.
