

PayloadUri = str
"""
The URI to access the payload. May have hostname that is different from
the API server, as payloads may be served from a different server or CDN.
Clients MUST use provided URI as is without any modifications.
If event embeds payload directly, this field would be absent.
"""
