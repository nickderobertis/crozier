

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .content_id_settings_content_id_application import ContentIdSettingsContentIdApplication


class ContentIdSettingsContentId(UniversalBaseModel):
    allow_forward_decrypted_content: typing.Optional[bool] = None
    extended_capture_segment: typing.Optional[int] = None
    application: typing.Optional[ContentIdSettingsContentIdApplication] = None
    tcp_bypass_exceed_queue: typing.Optional[bool] = None
    udp_bypass_exceed_queue: typing.Optional[bool] = None
    allow_http_range: typing.Optional[bool] = None
    x_forwarded_for: typing.Optional[str] = None
    strip_x_fwd_for: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
