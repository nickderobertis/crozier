

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ConfigExperimentalLoopStreakRecovery(UniversalBaseModel):
    """
    Loop-streak request-layer recovery (experimental).
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Crop repeated thinking/tool streaks from the next request and inject a recovery note.
    """

    trigger_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Consecutive identical streak keys required to trigger (default 3).
    """

    max_span: typing.Optional[int] = pydantic.Field(default=None)
    """
    Max assistant messages cropped from the trailing streak (default 64).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
