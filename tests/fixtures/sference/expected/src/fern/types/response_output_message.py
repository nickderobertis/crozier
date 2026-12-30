

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .response_output_message_role import ResponseOutputMessageRole
from .response_output_message_status import ResponseOutputMessageStatus
from .response_output_text import ResponseOutputText


class ResponseOutputMessage(UniversalBaseModel):
    id: str
    role: typing.Optional[ResponseOutputMessageRole] = None
    status: typing.Optional[ResponseOutputMessageStatus] = None
    content: typing.List[ResponseOutputText]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
