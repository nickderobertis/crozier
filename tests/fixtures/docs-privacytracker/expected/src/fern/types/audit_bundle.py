

import typing

AuditBundle = typing.Dict[str, typing.Any]
"""
Curated export for sharing apps + labels + AI summaries + exportable
annotations. Private notes (`visibility = 'private'`) are excluded by
SQL filter at build time. Recipient imports via
`POST /api/import/audit-bundle`. See [Security & trust → Audit-bundle
export threat model](/security#audit-bundle-export-threat-model).
"""
