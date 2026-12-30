

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_internal_apps_waldo_v1alpha_user_availabilities import GoogleInternalAppsWaldoV1AlphaUserAvailabilities


class SocialGraphWireProtoPeopleapiExtensionAppsWaldoExtendedData(UniversalBaseModel):
    """
    Waldo-related extension data.
    """

    availabilities: typing.Optional[GoogleInternalAppsWaldoV1AlphaUserAvailabilities] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
