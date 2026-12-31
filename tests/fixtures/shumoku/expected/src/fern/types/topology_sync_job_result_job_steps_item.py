

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .topology_sync_job_result_job_steps_item_status import TopologySyncJobResultJobStepsItemStatus


class TopologySyncJobResultJobStepsItem(UniversalBaseModel):
    key: str
    label: str
    status: TopologySyncJobResultJobStepsItemStatus
    message: typing.Optional[str] = None
    node_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="nodeCount"), pydantic.Field(alias="nodeCount")
    ] = None
    link_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="linkCount"), pydantic.Field(alias="linkCount")
    ] = None
    stage: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
