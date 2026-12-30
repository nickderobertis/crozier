

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCoreTypesLocationCoordinates(UniversalBaseModel):
    """
    Geographic coordinate information for location.
    """

    accuracy_meters: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="accuracyMeters"),
        pydantic.Field(alias="accuracyMeters", description="The accuracy of the coordinates in meters."),
    ] = None
    """
    The accuracy of the coordinates in meters.
    """

    lat_degrees: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="latDegrees"),
        pydantic.Field(alias="latDegrees", description="Latitude degrees."),
    ] = None
    """
    Latitude degrees.
    """

    lng_degrees: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="lngDegrees"),
        pydantic.Field(alias="lngDegrees", description="Longitude degrees."),
    ] = None
    """
    Longitude degrees.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
