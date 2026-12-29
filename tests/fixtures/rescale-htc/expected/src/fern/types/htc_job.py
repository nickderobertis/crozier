

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .architecture import Architecture
from .container_details import ContainerDetails
from .env_pair import EnvPair
from .instance_labels import InstanceLabels
from .instant import Instant
from .job_execution_environment import JobExecutionEnvironment
from .rescale_job_status import RescaleJobStatus
from .rescale_region import RescaleRegion
from .tag import Tag


class HtcJob(UniversalBaseModel):
    job_uuid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="jobUUID"), pydantic.Field(alias="jobUUID")
    ] = None
    provider_job_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="providerJobId"), pydantic.Field(alias="providerJobId")
    ] = None
    region: typing.Optional[RescaleRegion] = None
    task_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="taskId"), pydantic.Field(alias="taskId")
    ] = None
    project_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="projectId"), pydantic.Field(alias="projectId")
    ] = None
    status: typing.Optional[RescaleJobStatus] = None
    status_reason: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="statusReason"), pydantic.Field(alias="statusReason")
    ] = None
    container: typing.Optional[ContainerDetails] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[Instant], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None
    failure_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="failureCode"), pydantic.Field(alias="failureCode")
    ] = None
    workspace_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="workspaceId"), pydantic.Field(alias="workspaceId")
    ] = None
    group: typing.Optional[str] = None
    commands: typing.Optional[typing.List[str]] = None
    envs: typing.Optional[typing.List[EnvPair]] = None
    job_execution_environment: typing_extensions.Annotated[
        typing.Optional[JobExecutionEnvironment],
        FieldMetadata(alias="jobExecutionEnvironment"),
        pydantic.Field(alias="jobExecutionEnvironment"),
    ] = None
    tags: typing.Optional[typing.List[Tag]] = None
    architecture: typing.Optional[Architecture] = None
    max_v_cpus: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxVCpus"), pydantic.Field(alias="maxVCpus")
    ] = None
    max_memory: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxMemory"), pydantic.Field(alias="maxMemory")
    ] = None
    max_disk_gi_b: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxDiskGiB"), pydantic.Field(alias="maxDiskGiB")
    ] = None
    max_swap: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxSwap"), pydantic.Field(alias="maxSwap")
    ] = None
    max_gpus: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxGpus"), pydantic.Field(alias="maxGpus")
    ] = None
    image_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="imageName"), pydantic.Field(alias="imageName")
    ] = None
    exec_timeout_seconds: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="execTimeoutSeconds"), pydantic.Field(alias="execTimeoutSeconds")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[Instant], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    instance_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="instanceId"), pydantic.Field(alias="instanceId")
    ] = None
    instance_labels: typing_extensions.Annotated[
        typing.Optional[InstanceLabels], FieldMetadata(alias="instanceLabels"), pydantic.Field(alias="instanceLabels")
    ] = None
    started_at: typing_extensions.Annotated[
        typing.Optional[Instant], FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")
    ] = None
    completed_at: typing_extensions.Annotated[
        typing.Optional[Instant], FieldMetadata(alias="completedAt"), pydantic.Field(alias="completedAt")
    ] = None
    min_v_cpus: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="minVCpus"), pydantic.Field(alias="minVCpus")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
