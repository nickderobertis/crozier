

import typing

CustomFieldValue = typing.Union[
    typing.Optional[str],
    typing.Optional[float],
    typing.Optional[bool],
    typing.Optional[typing.Dict[str, typing.Any]],
    typing.List[str],
    typing.List[typing.Dict[str, typing.Any]],
]
