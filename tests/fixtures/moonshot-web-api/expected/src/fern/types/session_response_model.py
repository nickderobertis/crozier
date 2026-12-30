

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_record import ChatRecord
from .session_metadata_model import SessionMetadataModel


class SessionResponseModel(UniversalBaseModel):
    session_name: str
    session_description: str
    session: SessionMetadataModel
    chat_records: typing.Optional[typing.Dict[str, typing.Optional[typing.List[ChatRecord]]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
