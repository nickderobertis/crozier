

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .output_message_role import OutputMessageRole
from .output_message_status import OutputMessageStatus
from .output_message_type import OutputMessageType
from .output_text_content import OutputTextContent


class OutputMessage(UniversalBaseModel):
    type: typing.Optional[OutputMessageType] = None
    id: str
    status: OutputMessageStatus
    role: typing.Optional[OutputMessageRole] = None
    content: typing.List[OutputTextContent]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
