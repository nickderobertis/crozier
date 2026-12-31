

import typing

StatsResponse = typing.Dict[str, typing.Any]
"""
Shape varies per stats endpoint (`/api/stats/matrix`, `/api/stats/radar`,
`/api/stats/timeline`). Each is a typed payload consumed by the matching
chart component in `app/components/charts/`.
"""
