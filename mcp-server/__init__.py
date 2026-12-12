#!/usr/bin/env python3
"""
融智 MCP Server Package

A Model Context Protocol server that provides access to the 融智 knowledge management API.
"""

__version__ = "1.1.1"
__author__ = "融智 Team"
__description__ = "融智 MCP Server - Model Context Protocol server for 融智 API"

from weknora_mcp_server import WeKnoraClient, run

__all__ = ["WeKnoraClient", "run"]
