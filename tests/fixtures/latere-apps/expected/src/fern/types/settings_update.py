

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .preview_settings import PreviewSettings


class SettingsUpdate(UniversalBaseModel):
    """
    The settings to write, merged into the stored settings key by key. A key outside the three is refused with `setting_invalid` and the reason `unknown`, and a key the platform writes with the reason `platform_owned`. `allowed_emails` is refused with `setting_unsupported` and the reason `access_list_at_platform`.
    """

    always_on: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the app never sleeps. `true` is refused with the reason `range` unless the authorizer's answer admits it.
    """

    previews: typing.Optional[PreviewSettings] = None
    sleep_after_seconds: typing.Optional[int] = pydantic.Field(default=None)
    """
    How long the app runs without a request before it sleeps, in seconds. The least value accepted comes with the authorizer's answer and is 1800 when it names none; a lower value is refused with the reason `range`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
