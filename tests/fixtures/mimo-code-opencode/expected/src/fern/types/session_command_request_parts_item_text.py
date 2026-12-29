

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .session_command_request_parts_item_text_time import SessionCommandRequestPartsItemTextTime


class SessionCommandRequestPartsItemText(UniversalBaseModel):
    id: typing.Optional[str] = None
    text: str
    synthetic: typing.Optional[bool] = None
    ignored: typing.Optional[bool] = None
    time: typing.Optional[SessionCommandRequestPartsItemTextTime] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
