

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .conversation_status import ConversationStatus
from .conversation_trigger import ConversationTrigger
from .provider_type import ProviderType
from .runtime_status import RuntimeStatus


class ConversationInfo(UniversalBaseModel):
    conversation_id: str
    title: str
    last_updated_at: typing.Optional[dt.datetime] = None
    status: typing.Optional[ConversationStatus] = None
    runtime_status: typing.Optional[RuntimeStatus] = None
    selected_repository: typing.Optional[str] = None
    selected_branch: typing.Optional[str] = None
    git_provider: typing.Optional[ProviderType] = None
    trigger: typing.Optional[ConversationTrigger] = None
    num_connections: typing.Optional[int] = None
    url: typing.Optional[str] = None
    session_api_key: typing.Optional[str] = None
    created_at: typing.Optional[dt.datetime] = None
    pr_number: typing.Optional[typing.List[int]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
