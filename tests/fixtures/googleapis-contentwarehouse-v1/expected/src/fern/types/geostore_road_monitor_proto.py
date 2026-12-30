

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto


class GeostoreRoadMonitorProto(UniversalBaseModel):
    """
    A road monitor is a device that observes traffic for road violations like speeding or running a red light. These are modeled within MapFacts so that navigation services can warn users when they drive along road segments that are monitored.
    """

    monitored_road: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="monitoredRoad"),
        pydantic.Field(
            alias="monitoredRoad", description="The TYPE_ROAD segment features that this road monitor may observe."
        ),
    ] = None
    """
    The TYPE_ROAD segment features that this road monitor may observe.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
