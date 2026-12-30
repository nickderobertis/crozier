

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ImageRepositoryApiXtag(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Names are all stored case-sensitive, and no case-folding is done for comparisons.
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The value associated with this Xtag. Values are all stored case-sensitive, and no case-folding is done for comparisons.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
