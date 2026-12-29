

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ConfigExperimentalTryBest(UniversalBaseModel):
    """
    Try-best loop detector thresholds.
    """

    edit_window: typing.Optional[int] = pydantic.Field(default=None)
    """
    Recent edit events to compare (default 12).
    """

    edit_similarity: typing.Optional[float] = pydantic.Field(default=None)
    """
    Jaccard threshold for near-identical edit detection (default 0.8).
    """

    edit_matches: typing.Optional[int] = pydantic.Field(default=None)
    """
    Prior similar edits required before pausing (default 2).
    """

    action_streak: typing.Optional[int] = pydantic.Field(default=None)
    """
    Consecutive edit or verify actions without progress before pausing (default 4).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
