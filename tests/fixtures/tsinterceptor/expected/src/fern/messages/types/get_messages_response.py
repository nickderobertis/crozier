

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.message import Message
from ...types.meta import Meta


class GetMessagesResponse(UniversalBaseModel):
    meta: typing.Optional[Meta] = None
    messages: typing.Optional[typing.List[Message]] = None
    pagination: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
