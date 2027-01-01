

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .topology_sync_job_result_job_state import TopologySyncJobResultJobState
from .topology_sync_job_result_job_steps_item import TopologySyncJobResultJobStepsItem


class TopologySyncJobResultJob(UniversalBaseModel):
    id: str
    topology_id: typing_extensions.Annotated[str, FieldMetadata(alias="topologyId"), pydantic.Field(alias="topologyId")]
    state: TopologySyncJobResultJobState
    started_at: typing_extensions.Annotated[int, FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")]
    finished_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="finishedAt"), pydantic.Field(alias="finishedAt")
    ] = None
    steps: typing.List[TopologySyncJobResultJobStepsItem]
    cancel_requested: typing_extensions.Annotated[
        bool, FieldMetadata(alias="cancelRequested"), pydantic.Field(alias="cancelRequested")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
