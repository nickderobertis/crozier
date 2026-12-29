

import typing

SystemComplianceData = typing.Dict[str, typing.Any]
"""
Legacy fields requireClientToken and strictServerAccess are removed from the product. MCP interceptor HTTP requires `Authorization: Bearer` with a tenant API key (`keyLookupId.secret`); see `/mcp/interceptor`.
"""
