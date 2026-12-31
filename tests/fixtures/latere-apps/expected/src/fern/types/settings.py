

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .preview_settings import PreviewSettings


class Settings(UniversalBaseModel):
    """
    The app's settings with the defaults applied. The platform may add keys of its own, `paused_by`, `ready_health` and `preview_last_request_at`, which an update may not write.
    """

    always_on: bool = pydantic.Field()
    """
    Whether the app never sleeps. False unless set.
    """

    previews: PreviewSettings
    sleep_after_seconds: int = pydantic.Field()
    """
    How long the app runs without a request before it sleeps, in seconds. 1800 unless set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
