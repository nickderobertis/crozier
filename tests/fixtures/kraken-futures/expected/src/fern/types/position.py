

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Position(UniversalBaseModel):
    symbol: typing.Optional[str] = pydantic.Field(default=None)
    """
    The symbol of the futures to which the order refers.
    """

    percentile: typing.Optional[float] = pydantic.Field(default=None)
    """
    The percentile rank of the trader's position in the unwind queue.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
