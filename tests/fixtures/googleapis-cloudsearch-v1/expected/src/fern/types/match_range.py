

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MatchRange(UniversalBaseModel):
    """
    Matched range of a snippet [start, end).
    """

    end: typing.Optional[int] = pydantic.Field(default=None)
    """
    End of the match in the snippet.
    """

    start: typing.Optional[int] = pydantic.Field(default=None)
    """
    Starting position of the match in the snippet.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
