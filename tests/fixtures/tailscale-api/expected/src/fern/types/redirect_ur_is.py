

import typing

RedirectUrIs = typing.List[str]
"""
The list of permitted redirect URIs for the OAuth authorization code flow.
At least one redirect URI is required.

Each URI must use the `https` scheme, except for `localhost`, `127.0.0.1`, and `::1`,
which may use any scheme. Raw IP address hosts are not permitted.
"""
