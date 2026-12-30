

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_internal_apps_waldo_v1alpha_user_location import GoogleInternalAppsWaldoV1AlphaUserLocation


class GoogleInternalAppsWaldoV1AlphaWorkingElsewhereContext(UniversalBaseModel):
    """
    The context providing the User Location (not just Elsewhere). This is a legacy name from when it was only set for users working remotely, now it is also set when the user is working from the office.
    """

    location: typing.Optional[GoogleInternalAppsWaldoV1AlphaUserLocation] = pydantic.Field(default=None)
    """
    The new location of the user. Might represent home, office, or a custom address on the map.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
