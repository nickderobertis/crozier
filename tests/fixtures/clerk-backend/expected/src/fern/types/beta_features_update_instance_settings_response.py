

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .beta_features_update_instance_settings_response_object import BetaFeaturesUpdateInstanceSettingsResponseObject


class BetaFeaturesUpdateInstanceSettingsResponse(UniversalBaseModel):
    object: typing.Optional[BetaFeaturesUpdateInstanceSettingsResponseObject] = pydantic.Field(default=None)
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    id: typing.Optional[str] = None
    restricted_to_allowlist: typing.Optional[bool] = None
    from_email_address: typing.Optional[str] = None
    progressive_sign_up: typing.Optional[bool] = None
    enhanced_email_deliverability: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
