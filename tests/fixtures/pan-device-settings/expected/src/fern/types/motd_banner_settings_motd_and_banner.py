

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .motd_banner_settings_motd_and_banner_severity import MotdBannerSettingsMotdAndBannerSeverity
from .motd_color import MotdColor


class MotdBannerSettingsMotdAndBanner(UniversalBaseModel):
    motd_enable: typing.Optional[bool] = None
    message: typing.Optional[str] = None
    motd_do_not_display_again: typing.Optional[bool] = None
    motd_title: typing.Optional[str] = None
    motd_color: typing.Optional[MotdColor] = None
    severity: typing.Optional[MotdBannerSettingsMotdAndBannerSeverity] = None
    banner_header: typing.Optional[str] = None
    banner_header_color: typing.Optional[MotdColor] = None
    banner_header_text_color: typing.Optional[MotdColor] = None
    banner_header_footer_match: typing.Optional[bool] = None
    banner_footer: typing.Optional[str] = None
    banner_footer_color: typing.Optional[MotdColor] = None
    banner_footer_text_color: typing.Optional[MotdColor] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
