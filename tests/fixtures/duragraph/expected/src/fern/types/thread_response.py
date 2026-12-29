

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .message_response import MessageResponse


class ThreadResponse(UniversalBaseModel):
    id: typing.Optional[str] = None
    messages: typing.Optional[typing.List[MessageResponse]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    created_at: typing.Optional[int] = None
    updated_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
