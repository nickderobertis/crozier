

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .home_graph_common_route import HomeGraphCommonRoute


class HomeGraphCommonRoutingTable(UniversalBaseModel):
    """
    Defines execution routing information for Traits, which will be used to be mapped for each Trait as following: map traits_to_routing_table_map = X; We'll use this for CHIP first. And expect to migrate the existing routing logic to this gradually.
    """

    supported_routes: typing_extensions.Annotated[
        typing.Optional[typing.List[HomeGraphCommonRoute]],
        FieldMetadata(alias="supportedRoutes"),
        pydantic.Field(alias="supportedRoutes", description="List of supported execution route."),
    ] = None
    """
    List of supported execution route.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
