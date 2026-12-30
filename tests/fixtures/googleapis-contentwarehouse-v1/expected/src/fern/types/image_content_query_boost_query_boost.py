

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ImageContentQueryBoostQueryBoost(UniversalBaseModel):
    boost: typing.Optional[float] = pydantic.Field(default=None)
    """
    Score multiplier (fully normalized 1 is nop).
    """

    query: typing.Optional[str] = pydantic.Field(default=None)
    """
    Canonicalized query string.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
