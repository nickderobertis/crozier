

from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from .json_dict_output import JsonDictOutput
JsonValueOutput = typing.Union[str, int, float, bool, typing.List[typing.Optional["JsonValueOutput"]], "JsonDictOutput"]
