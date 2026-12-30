

from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from .json_dict_input import JsonDictInput
JsonValueInput = typing.Union[str, int, float, bool, typing.List[typing.Optional["JsonValueInput"]], "JsonDictInput"]
