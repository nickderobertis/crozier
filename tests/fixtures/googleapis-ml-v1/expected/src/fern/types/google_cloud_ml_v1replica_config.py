

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1accelerator_config import GoogleCloudMlV1AcceleratorConfig
from .google_cloud_ml_v1disk_config import GoogleCloudMlV1DiskConfig


class GoogleCloudMlV1ReplicaConfig(UniversalBaseModel):
    """
    Represents the configuration for a replica in a cluster.
    """

    accelerator_config: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1AcceleratorConfig],
        FieldMetadata(alias="acceleratorConfig"),
        pydantic.Field(
            alias="acceleratorConfig",
            description="Represents the type and number of accelerators used by the replica. [Learn about restrictions on accelerator configurations for training.](/ai-platform/training/docs/using-gpus#compute-engine-machine-types-with-gpu)",
        ),
    ] = None
    """
    Represents the type and number of accelerators used by the replica. [Learn about restrictions on accelerator configurations for training.](/ai-platform/training/docs/using-gpus#compute-engine-machine-types-with-gpu)
    """

    container_args: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="containerArgs"),
        pydantic.Field(
            alias="containerArgs",
            description="Arguments to the entrypoint command. The following rules apply for container_command and container_args: - If you do not supply command or args: The defaults defined in the Docker image are used. - If you supply a command but no args: The default EntryPoint and the default Cmd defined in the Docker image are ignored. Your command is run without any arguments. - If you supply only args: The default Entrypoint defined in the Docker image is run with the args that you supplied. - If you supply a command and args: The default Entrypoint and the default Cmd defined in the Docker image are ignored. Your command is run with your args. It cannot be set if custom container image is not provided. Note that this field and [TrainingInput.args] are mutually exclusive, i.e., both cannot be set at the same time.",
        ),
    ] = None
    """
    Arguments to the entrypoint command. The following rules apply for container_command and container_args: - If you do not supply command or args: The defaults defined in the Docker image are used. - If you supply a command but no args: The default EntryPoint and the default Cmd defined in the Docker image are ignored. Your command is run without any arguments. - If you supply only args: The default Entrypoint defined in the Docker image is run with the args that you supplied. - If you supply a command and args: The default Entrypoint and the default Cmd defined in the Docker image are ignored. Your command is run with your args. It cannot be set if custom container image is not provided. Note that this field and [TrainingInput.args] are mutually exclusive, i.e., both cannot be set at the same time.
    """

    container_command: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="containerCommand"),
        pydantic.Field(
            alias="containerCommand",
            description="The command with which the replica's custom container is run. If provided, it will override default ENTRYPOINT of the docker image. If not provided, the docker image's ENTRYPOINT is used. It cannot be set if custom container image is not provided. Note that this field and [TrainingInput.args] are mutually exclusive, i.e., both cannot be set at the same time.",
        ),
    ] = None
    """
    The command with which the replica's custom container is run. If provided, it will override default ENTRYPOINT of the docker image. If not provided, the docker image's ENTRYPOINT is used. It cannot be set if custom container image is not provided. Note that this field and [TrainingInput.args] are mutually exclusive, i.e., both cannot be set at the same time.
    """

    disk_config: typing_extensions.Annotated[
        typing.Optional[GoogleCloudMlV1DiskConfig],
        FieldMetadata(alias="diskConfig"),
        pydantic.Field(alias="diskConfig", description="Represents the configuration of disk options."),
    ] = None
    """
    Represents the configuration of disk options.
    """

    image_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imageUri"),
        pydantic.Field(
            alias="imageUri",
            description="The Docker image to run on the replica. This image must be in Container Registry. Learn more about [configuring custom containers](/ai-platform/training/docs/distributed-training-containers).",
        ),
    ] = None
    """
    The Docker image to run on the replica. This image must be in Container Registry. Learn more about [configuring custom containers](/ai-platform/training/docs/distributed-training-containers).
    """

    tpu_tf_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tpuTfVersion"),
        pydantic.Field(
            alias="tpuTfVersion",
            description="The AI Platform runtime version that includes a TensorFlow version matching the one used in the custom container. This field is required if the replica is a TPU worker that uses a custom container. Otherwise, do not specify this field. This must be a [runtime version that currently supports training with TPUs](/ml-engine/docs/tensorflow/runtime-version-list#tpu-support). Note that the version of TensorFlow included in a runtime version may differ from the numbering of the runtime version itself, because it may have a different [patch version](https://www.tensorflow.org/guide/version_compat#semantic_versioning_20). In this field, you must specify the runtime version (TensorFlow minor version). For example, if your custom container runs TensorFlow `1.x.y`, specify `1.x`.",
        ),
    ] = None
    """
    The AI Platform runtime version that includes a TensorFlow version matching the one used in the custom container. This field is required if the replica is a TPU worker that uses a custom container. Otherwise, do not specify this field. This must be a [runtime version that currently supports training with TPUs](/ml-engine/docs/tensorflow/runtime-version-list#tpu-support). Note that the version of TensorFlow included in a runtime version may differ from the numbering of the runtime version itself, because it may have a different [patch version](https://www.tensorflow.org/guide/version_compat#semantic_versioning_20). In this field, you must specify the runtime version (TensorFlow minor version). For example, if your custom container runs TensorFlow `1.x.y`, specify `1.x`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
