

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_lifecycle_state import AgentLifecycleState
from .provider import Provider


class AgentSnapshot(UniversalBaseModel):
    """
    Wire projection of the canonical agent descriptor within a snapshot.

    Mirrors ``thread.snapshots.AgentData``.
    """

    thread_id: str
    agent_id: str
    node_name: str
    state: AgentLifecycleState
    provider: typing.Optional[Provider] = None
    model_name: typing.Optional[str] = None
    role: typing.Optional[str] = None
    display_name: typing.Optional[str] = None
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
