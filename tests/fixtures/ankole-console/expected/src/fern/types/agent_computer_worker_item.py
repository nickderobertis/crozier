

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_computer_worker_item_status import AgentComputerWorkerItemStatus


class AgentComputerWorkerItem(UniversalBaseModel):
    capacity: typing.Dict[str, typing.Any]
    inserted_at: str
    last_worker_heartbeat_at: typing.Optional[str] = None
    load: typing.Dict[str, typing.Any]
    started_at: typing.Optional[str] = None
    status: AgentComputerWorkerItemStatus
    stop_reason: typing.Optional[str] = None
    stopped_at: typing.Optional[str] = None
    updated_at: str
    version: str
    worker_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
