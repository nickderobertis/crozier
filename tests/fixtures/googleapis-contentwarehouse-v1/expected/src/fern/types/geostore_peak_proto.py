

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeostorePeakProto(UniversalBaseModel):
    """
    This protocol buffer holds related data for features of type TYPE_PEAK and TYPE_VOLCANO.
    """

    prominence_meters: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="prominenceMeters"),
        pydantic.Field(
            alias="prominenceMeters",
            description="Topographic prominence in meters: the height of the peak’s summit above the lowest contour line encircling it and no higher summit.",
        ),
    ] = None
    """
    Topographic prominence in meters: the height of the peak’s summit above the lowest contour line encircling it and no higher summit.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
