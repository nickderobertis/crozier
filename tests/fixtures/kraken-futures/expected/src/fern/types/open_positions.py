

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .open_positions_side import OpenPositionsSide


class OpenPositions(UniversalBaseModel):
    side: typing.Optional[OpenPositionsSide] = pydantic.Field(default=None)
    """
    The side of the trade.
    """

    symbol: typing.Optional[str] = pydantic.Field(default=None)
    """
    The trading symbol.
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    The price at which the trade was executed.
    """

    fill_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="fillTime"),
        pydantic.Field(alias="fillTime", description="The timestamp when the trade was filled."),
    ] = None
    """
    The timestamp when the trade was filled.
    """

    size: typing.Optional[float] = pydantic.Field(default=None)
    """
    The size of the trade.
    """

    unrealized_funding: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="unrealizedFunding"),
        pydantic.Field(alias="unrealizedFunding", description="The unrealized funding related to the trade."),
    ] = None
    """
    The unrealized funding related to the trade.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
