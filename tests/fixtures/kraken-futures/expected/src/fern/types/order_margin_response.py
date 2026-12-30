

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .order_margin_response_error import OrderMarginResponseError
from .order_margin_response_result import OrderMarginResponseResult


class OrderMarginResponse(UniversalBaseModel):
    server_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serverTime"),
        pydantic.Field(alias="serverTime", description="Server time in Coordinated Universal Time (UTC)"),
    ] = None
    """
    Server time in Coordinated Universal Time (UTC)
    """

    result: typing.Optional[OrderMarginResponseResult] = None
    initial_margin: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="initialMargin"),
        pydantic.Field(
            alias="initialMargin", description="The initial margin requirement or null if there is no market"
        ),
    ] = None
    """
    The initial margin requirement or null if there is no market
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    The limit price of the order or null if the order type was mkt and there is no market
    """

    error: typing.Optional[OrderMarginResponseError] = pydantic.Field(default=None)
    """
    Possible error values related to the order.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
