

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_item_group_memory_disclosure_mode import AgentItemGroupMemoryDisclosureMode
from .agent_item_status import AgentItemStatus
from .agent_item_type import AgentItemType


class AgentItem(UniversalBaseModel):
    avatar_url: typing.Optional[str] = None
    created_by_principal_uid: typing.Optional[str] = None
    display_name: str
    group_memory_disclosure_mode: AgentItemGroupMemoryDisclosureMode
    inserted_at: str
    options: typing.Dict[str, typing.Any]
    owner_principal_uid: str
    role: str
    status: AgentItemStatus
    type: AgentItemType
    uid: str
    updated_at: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
