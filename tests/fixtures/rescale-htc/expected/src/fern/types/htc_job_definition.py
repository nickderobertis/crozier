

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .architecture import Architecture
from .htc_job_definition_envs_item import HtcJobDefinitionEnvsItem
from .name_value_pair import NameValuePair


class HtcJobDefinition(UniversalBaseModel):
    image_name: typing_extensions.Annotated[str, FieldMetadata(alias="imageName"), pydantic.Field(alias="imageName")]
    max_v_cpus: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxVCpus"), pydantic.Field(alias="maxVCpus")
    ] = None
    max_memory: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxMemory"), pydantic.Field(alias="maxMemory")
    ] = None
    max_disk_gi_b: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxDiskGiB"),
        pydantic.Field(alias="maxDiskGiB", description="maxDiskGiB is supported on GCP only."),
    ] = None
    """
    maxDiskGiB is supported on GCP only.
    """

    max_swap: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxSwap"),
        pydantic.Field(
            alias="maxSwap", description="Deprecated. This field has no effect and may be removed at any time."
        ),
    ] = None
    """
    Deprecated. This field has no effect and may be removed at any time.
    """

    tags: typing.Optional[typing.Dict[str, str]] = None
    commands: typing.Optional[typing.List[str]] = None
    envs: typing.Optional[typing.List[HtcJobDefinitionEnvsItem]] = pydantic.Field(default=None)
    """
    Must not be reserved environment variable:AWS_BATCH_CE_NAME |AWS_BATCH_JOB_ARRAY_INDEX |AWS_BATCH_JOB_ATTEMPT |AWS_BATCH_JOB_ID |AWS_BATCH_JOB_MAIN_NODE_INDEX |AWS_BATCH_JOB_MAIN_NODE_PRIVATE_IPV4_ADDRESS |AWS_BATCH_JOB_NODE_INDEX |AWS_BATCH_JOB_NUM_NODES |AWS_BATCH_JQ_NAME |RESCALE_PROJECT_ID |RESCALE_TASK_ID |RESCALE_JOB_ID |RESCALE_HTC_REGION |RESCALE_HTC_TASK_ID |RESCALE_HTC_PROJECT_ID |RESCALE_HTC_BEARER_TOKEN |PROJECT_SHARED_FOLDER |TASK_SHARED_FOLDER |AWS_SESSION_TOKEN |AWS_ACCESS_KEY_ID |AWS_SECRET_ACCESS_KEY
    """

    claims: typing.Optional[typing.List[NameValuePair]] = None
    exec_timeout_seconds: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="execTimeoutSeconds"), pydantic.Field(alias="execTimeoutSeconds")
    ] = None
    architecture: typing.Optional[Architecture] = None
    priority: typing.Optional[str] = pydantic.Field(default=None)
    """
    ON_DEMAND_ECONOMY uses spot instances and may be preempted.
    """

    working_dir: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="workingDir"), pydantic.Field(alias="workingDir", description="")
    ] = None
    """
    
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
