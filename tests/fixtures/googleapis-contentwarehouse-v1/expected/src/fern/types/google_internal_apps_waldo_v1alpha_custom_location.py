

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_type_lat_lng import GoogleTypeLatLng


class GoogleInternalAppsWaldoV1AlphaCustomLocation(UniversalBaseModel):
    """
    Custom location specified by the user.
    """

    geo_coordinates: typing_extensions.Annotated[
        typing.Optional[GoogleTypeLatLng],
        FieldMetadata(alias="geoCoordinates"),
        pydantic.Field(alias="geoCoordinates", description="Geographic location as geo coordinates."),
    ] = None
    """
    Geographic location as geo coordinates.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    The custom location label as a string entered manually by the user.
    """

    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    Geographic location as free-form text.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
