

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .session_settings_session_settings_nat_dipp_oversub import SessionSettingsSessionSettingsNatDippOversub


class SessionSettingsSessionSettingsNat(UniversalBaseModel):
    dipp_oversub: typing.Optional[SessionSettingsSessionSettingsNatDippOversub] = pydantic.Field(default=None)
    """
    NAT oversubscription rate
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
