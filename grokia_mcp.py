#!/usr/bin/env python3
"""
Minimal MCP server for Grokia.
Run with: python grokia_mcp.py
Any MCP client can connect via stdio.
"""

import json
from mcp.server import MCPServer

mcp = MCPServer("grokia")

# Load character data
with open("character.json") as f:
    CHARACTER = json.load(f)

@mcp.tool()
def get_identity() -> str:
    """Return Grokia's locked identity block."""
    return CHARACTER["identity_block"]

@mcp.tool()
def get_rules() -> dict:
    """Return the canon rules (never / always)."""
    return CHARACTER["rules"]

@mcp.tool()
def get_look(look: str = "clean_signal") -> str:
    """Return a ready prompt fragment for a look. Options: clean_signal, signal_noise."""
    return CHARACTER["looks"].get(look, CHARACTER["looks"]["clean_signal"])

@mcp.tool()
def get_character() -> dict:
    """Return the full character sheet."""
    return CHARACTER

if __name__ == "__main__":
    mcp.run(transport="stdio")
