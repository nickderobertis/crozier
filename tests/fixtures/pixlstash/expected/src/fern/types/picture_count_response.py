

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PictureCountResponse(UniversalBaseModel):
    """
    Total number of pictures matching the listing filters.

    ``count`` is ``null`` for sorts where a total cannot be computed cheaply
    (e.g. CHARACTER_LIKENESS).
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total matching pictures, or null when not cheaply computable.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
