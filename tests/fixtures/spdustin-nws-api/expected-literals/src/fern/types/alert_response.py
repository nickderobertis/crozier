

import typing

AlertResponse = typing.Union[
    typing.Literal["Shelter", "Evacuate", "Prepare", "Execute", "Avoid", "Monitor", "Assess", "AllClear", "None"],
    typing.Any,
]
