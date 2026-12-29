

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Page(UniversalBaseModel):
    paths: typing.List[str]
    truncated: bool
    next_cursor: typing.Optional[int] = None
    next_offset: typing.Optional[int] = pydantic.Field(default=None)
    """
    Present only when truncated; equal to next_cursor. Prefer next_cursor.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
