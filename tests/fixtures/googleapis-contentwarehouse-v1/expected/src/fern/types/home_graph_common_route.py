

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .home_graph_common_route_target_type import HomeGraphCommonRouteTargetType


class HomeGraphCommonRoute(UniversalBaseModel):
    agent_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="agentDeviceId"),
        pydantic.Field(alias="agentDeviceId", description="The device ID defined by the agent."),
    ] = None
    """
    The device ID defined by the agent.
    """

    agent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="agentId"),
        pydantic.Field(
            alias="agentId", description="The agent's ID. Generally it is the agent's Google cloud project id."
        ),
    ] = None
    """
    The agent's ID. Generally it is the agent's Google cloud project id.
    """

    chip_endpoint: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="chipEndpoint"),
        pydantic.Field(
            alias="chipEndpoint",
            description="chip endpoint index (if the target is CHIP). Set packed = true to handle error caused by b/32953375 when exporting this data. Note that we should never change this to non-repeated: a packed field will not work properly if you change the field to non-repeated later.",
        ),
    ] = None
    """
    chip endpoint index (if the target is CHIP). Set packed = true to handle error caused by b/32953375 when exporting this data. Note that we should never change this to non-repeated: a packed field will not work properly if you change the field to non-repeated later.
    """

    target_type: typing_extensions.Annotated[
        typing.Optional[HomeGraphCommonRouteTargetType],
        FieldMetadata(alias="targetType"),
        pydantic.Field(alias="targetType", description="Execution routing target."),
    ] = None
    """
    Execution routing target.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
