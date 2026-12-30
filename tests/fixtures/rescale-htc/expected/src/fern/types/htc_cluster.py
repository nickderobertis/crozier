

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .autoscaling_profile import AutoscalingProfile
from .htc_node_pool import HtcNodePool
from .rescale_region import RescaleRegion


class HtcCluster(UniversalBaseModel):
    name: typing.Optional[str] = None
    region: typing.Optional[RescaleRegion] = None
    version: typing.Optional[str] = None
    status: typing.Optional[str] = None
    node_pools: typing_extensions.Annotated[
        typing.Optional[typing.List[HtcNodePool]], FieldMetadata(alias="nodePools"), pydantic.Field(alias="nodePools")
    ] = None
    subnetwork: typing.Optional[str] = None
    autoscaling: typing.Optional[AutoscalingProfile] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
