

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_peak_proto import GeostorePeakProto


class GeostoreElevationProto(UniversalBaseModel):
    """
    This protocol buffer holds elevation and related data.
    """

    average_elevation_meters: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageElevationMeters"),
        pydantic.Field(
            alias="averageElevationMeters",
            description="The average elevation of the feature in meters above the local mean sea level.",
        ),
    ] = None
    """
    The average elevation of the feature in meters above the local mean sea level.
    """

    peak: typing.Optional[GeostorePeakProto] = pydantic.Field(default=None)
    """
    Additional details for TYPE_PEAK and TYPE_VOLCANO features.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
