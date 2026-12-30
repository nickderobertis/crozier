

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fills_fill_type import FillsFillType
from .fills_side import FillsSide


class Fills(UniversalBaseModel):
    cli_ord_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cliOrdId"),
        pydantic.Field(
            alias="cliOrdId",
            description="The unique client order identifier. This field is returned only if the order has a client order ID.",
        ),
    ] = None
    """
    The unique client order identifier. This field is returned only if the order has a client order ID.
    """

    fill_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fillTime"),
        pydantic.Field(alias="fillTime", description="The date and time the order was filled."),
    ] = None
    """
    The date and time the order was filled.
    """

    fill_type: typing_extensions.Annotated[
        typing.Optional[FillsFillType],
        FieldMetadata(alias="fillType"),
        pydantic.Field(alias="fillType", description="The classification of the fill."),
    ] = None
    """
    The classification of the fill.
    """

    fill_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of the fill. Note that several fill_id can pertain to one order_id (but not vice versa).
    """

    order_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of the order.
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    The price of the fill.
    """

    side: typing.Optional[FillsSide] = pydantic.Field(default=None)
    """
    The direction of the order.
    """

    size: typing.Optional[float] = pydantic.Field(default=None)
    """
    The size of the fill.
    """

    symbol: typing.Optional[str] = pydantic.Field(default=None)
    """
    The symbol of the futures the fill occurred in.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
