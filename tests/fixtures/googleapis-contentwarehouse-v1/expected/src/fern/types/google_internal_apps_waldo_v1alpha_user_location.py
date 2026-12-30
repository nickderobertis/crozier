

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_internal_apps_waldo_v1alpha_custom_location import GoogleInternalAppsWaldoV1AlphaCustomLocation
from .google_internal_apps_waldo_v1alpha_home_location import GoogleInternalAppsWaldoV1AlphaHomeLocation
from .google_internal_apps_waldo_v1alpha_office_location import GoogleInternalAppsWaldoV1AlphaOfficeLocation


class GoogleInternalAppsWaldoV1AlphaUserLocation(UniversalBaseModel):
    """
    Location of the user, which might be "home", for example, or an office building, as well as a custom location specified by the user.
    """

    custom_location: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaCustomLocation],
        FieldMetadata(alias="customLocation"),
        pydantic.Field(alias="customLocation", description="Indicates the user is working from some other location."),
    ] = None
    """
    Indicates the user is working from some other location.
    """

    home_location: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaHomeLocation],
        FieldMetadata(alias="homeLocation"),
        pydantic.Field(alias="homeLocation", description="Indicates the user is working from home."),
    ] = None
    """
    Indicates the user is working from home.
    """

    office_location: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaOfficeLocation],
        FieldMetadata(alias="officeLocation"),
        pydantic.Field(alias="officeLocation", description="Indicates the user is working from the office."),
    ] = None
    """
    Indicates the user is working from the office.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
