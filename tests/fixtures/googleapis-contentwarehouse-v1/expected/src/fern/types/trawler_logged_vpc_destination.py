

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .net_fabric_rpc_virtual_network_id import NetFabricRpcVirtualNetworkId


class TrawlerLoggedVpcDestination(UniversalBaseModel):
    """
    Information about VPC fetches tracked for logging purposes.
    """

    cloud_region: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cloudRegion"), pydantic.Field(alias="cloudRegion")
    ] = None
    vnid: typing.Optional[NetFabricRpcVirtualNetworkId] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
