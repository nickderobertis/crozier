

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .output_format import OutputFormat
from .provenance import Provenance
from .user_message_harness import UserMessageHarness
from .user_message_model import UserMessageModel
from .user_message_summary import UserMessageSummary
from .user_message_system_mode import UserMessageSystemMode
from .user_message_time import UserMessageTime


class UserMessage(UniversalBaseModel):
    id: str
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    agent_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="agentID"), pydantic.Field(alias="agentID")
    ] = None
    time: UserMessageTime
    format: typing.Optional[OutputFormat] = None
    summary: typing.Optional[UserMessageSummary] = None
    agent: str
    model: UserMessageModel
    system: typing.Optional[str] = None
    system_mode: typing_extensions.Annotated[
        typing.Optional[UserMessageSystemMode], FieldMetadata(alias="systemMode"), pydantic.Field(alias="systemMode")
    ] = None
    harness: typing.Optional[UserMessageHarness] = None
    tools: typing.Optional[typing.Dict[str, bool]] = None
    provenance: typing.Optional[Provenance] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
