

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DeviceClientConnectivityLatencyValue(UniversalBaseModel):
    preferred: typing.Optional[bool] = pydantic.Field(default=None)
    """
    'true' for the node's preferred DERP server for incoming traffic.
    """

    latency_ms: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="latencyMs"),
        pydantic.Field(alias="latencyMs", description="Current latency to DERP server."),
    ] = None
    """
    Current latency to DERP server.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
