

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vpn_settings_vpn_ikev2 import VpnSettingsVpnIkev2


class VpnSettingsVpn(UniversalBaseModel):
    ikev2: typing.Optional[VpnSettingsVpnIkev2] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
