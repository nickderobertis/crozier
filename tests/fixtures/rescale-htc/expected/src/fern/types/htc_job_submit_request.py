

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cloud_provider import CloudProvider
from .experimental_fields import ExperimentalFields
from .htc_job_definition import HtcJobDefinition
from .htc_retry_strategy import HtcRetryStrategy
from .rescale_region import RescaleRegion
from .tag import Tag


class HtcJobSubmitRequest(UniversalBaseModel):
    job_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="jobName"), pydantic.Field(alias="jobName")
    ] = None
    task_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="taskId"), pydantic.Field(alias="taskId")
    ] = None
    project_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="projectId"), pydantic.Field(alias="projectId")
    ] = None
    parent_job_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="parentJobId"), pydantic.Field(alias="parentJobId")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None
    workspace_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="workspaceId"), pydantic.Field(alias="workspaceId")
    ] = None
    group: typing.Optional[str] = None
    batch_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="batchSize"), pydantic.Field(alias="batchSize")
    ] = None
    regions: typing.Optional[typing.List[RescaleRegion]] = None
    rescale_time_received: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="rescaleTimeReceived"), pydantic.Field(alias="rescaleTimeReceived")
    ] = None
    htc_job_definition: typing_extensions.Annotated[
        HtcJobDefinition, FieldMetadata(alias="htcJobDefinition"), pydantic.Field(alias="htcJobDefinition")
    ]
    tags: typing.Optional[typing.List[Tag]] = None
    retry_strategy: typing_extensions.Annotated[
        typing.Optional[HtcRetryStrategy], FieldMetadata(alias="retryStrategy"), pydantic.Field(alias="retryStrategy")
    ] = None
    experimental: typing.Optional[ExperimentalFields] = None
    rescale_project_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="rescaleProjectId"), pydantic.Field(alias="rescaleProjectId")
    ] = None
    job_definition_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="jobDefinitionName"), pydantic.Field(alias="jobDefinitionName")
    ] = None
    cloud_provider: typing_extensions.Annotated[
        typing.Optional[CloudProvider], FieldMetadata(alias="cloudProvider"), pydantic.Field(alias="cloudProvider")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
