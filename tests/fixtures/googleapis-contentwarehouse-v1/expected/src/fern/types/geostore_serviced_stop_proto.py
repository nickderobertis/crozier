

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_feature_id_proto import GeostoreFeatureIdProto


class GeostoreServicedStopProto(UniversalBaseModel):
    """
    Defines an ordered reference to a line variant’s stop.
    """

    id: typing.Optional[GeostoreFeatureIdProto] = pydantic.Field(default=None)
    """
    Reference to a Transit POI feature (gcid:transit_station) or platform compound section (gcid:railway_platform) serviced by the line variant.
    """

    index: typing.Optional[int] = pydantic.Field(default=None)
    """
    An index representing the order in which the above station is serviced by the line variant.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
