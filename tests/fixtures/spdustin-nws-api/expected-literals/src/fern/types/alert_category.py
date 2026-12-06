

import typing

AlertCategory = typing.Union[
    typing.Literal[
        "Met", "Geo", "Safety", "Security", "Rescue", "Fire", "Health", "Env", "Transport", "Infra", "CBRNE", "Other"
    ],
    typing.Any,
]
