

import typing

from .base_model import BaseModel
from .playground_event_input import PlaygroundEventInput

LogInputMessage = typing.Union[
    str, typing.Dict[str, typing.Any], typing.List[typing.Any], int, float, bool, BaseModel, PlaygroundEventInput
]
