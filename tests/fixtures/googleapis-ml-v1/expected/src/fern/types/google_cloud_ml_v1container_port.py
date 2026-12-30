

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudMlV1ContainerPort(UniversalBaseModel):
    """
    Represents a network port in a single container. This message is a subset of the [Kubernetes ContainerPort v1 core specification](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.18/#containerport-v1-core).
    """

    container_port: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="containerPort"),
        pydantic.Field(
            alias="containerPort",
            description="Number of the port to expose on the container. This must be a valid port number: 0 < PORT_NUMBER < 65536.",
        ),
    ] = None
    """
    Number of the port to expose on the container. This must be a valid port number: 0 < PORT_NUMBER < 65536.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
