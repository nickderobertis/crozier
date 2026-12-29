

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .background_agent_job_list_item_status import BackgroundAgentJobListItemStatus


class BackgroundAgentJobListItem(UniversalBaseModel):
    agent_uid: str
    attempts: int
    duration_seconds: int
    execution_failures: int
    id: int
    inserted_at: str
    status: BackgroundAgentJobListItemStatus
    title: str
    workspace_template_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
