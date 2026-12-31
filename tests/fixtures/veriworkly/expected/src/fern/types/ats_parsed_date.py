

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AtsParsedDate(UniversalBaseModel):
    year: typing.Optional[int] = None
    month: typing.Optional[int] = pydantic.Field(default=None)
    """
    Null when the resume gave only a year.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
