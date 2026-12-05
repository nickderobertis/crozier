

import typing

AttitudeMode = typing.Union[
    typing.Literal[
        "manual",
        "Prograde",
        "Retrograde",
        "Normal",
        "AntiNormal",
        "RadialOut",
        "RadialIn",
        "Toward",
        "Away",
        "Antivel",
        "Align",
        "Forward",
        "Backward",
        "Up",
        "Down",
        "Ahead",
        "Behind",
        "Outward",
        "Inward",
        "PositiveDv",
        "NegativeDv",
        "Custom",
        "None",
    ],
    typing.Any,
]
