

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_output_response_message import ChatOutputResponseMessage
from .lfx_utils_schemas_file import LfxUtilsSchemasFile


class ChatOutputResponse(UniversalBaseModel):
    """
    Chat output response schema.
    """

    message: ChatOutputResponseMessage
    sender: typing.Optional[str] = None
    sender_name: typing.Optional[str] = None
    session_id: typing.Optional[str] = None
    stream_url: typing.Optional[str] = None
    component_id: typing.Optional[str] = None
    files: typing.Optional[typing.List[LfxUtilsSchemasFile]] = None
    type: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
