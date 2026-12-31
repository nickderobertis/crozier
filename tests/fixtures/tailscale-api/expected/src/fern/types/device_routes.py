

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DeviceRoutes(UniversalBaseModel):
    advertised_routes: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="advertisedRoutes"),
        pydantic.Field(alias="advertisedRoutes", description="The subnets this device requests to expose."),
    ] = None
    """
    The subnets this device requests to expose.
    """

    enabled_routes: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="enabledRoutes"),
        pydantic.Field(
            alias="enabledRoutes",
            description="The subnet routes for this device that have been approved by a tailnet admin.",
        ),
    ] = None
    """
    The subnet routes for this device that have been approved by a tailnet admin.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
