

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bid_dto import BidDto
from .category import Category
from .delivery_method import DeliveryMethod
from .public_status import PublicStatus


class AuctionItemDto(UniversalBaseModel):
    id: typing.Optional[int] = None
    public_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicId"), pydantic.Field(alias="publicId")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None
    title: str
    description: str
    images: typing.List[str]
    start_date: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="startDate"), pydantic.Field(alias="startDate")
    ]
    end_date: typing_extensions.Annotated[dt.datetime, FieldMetadata(alias="endDate"), pydantic.Field(alias="endDate")]
    category: Category
    starting_bid_amount: typing_extensions.Annotated[
        float, FieldMetadata(alias="startingBidAmount"), pydantic.Field(alias="startingBidAmount")
    ]
    currency_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="currencyId"), pydantic.Field(alias="currencyId")
    ] = None
    current_bid_amount: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="currentBidAmount"), pydantic.Field(alias="currentBidAmount")
    ] = None
    buy_it_now_price: typing_extensions.Annotated[
        float, FieldMetadata(alias="buyItNowPrice"), pydantic.Field(alias="buyItNowPrice")
    ]
    reserve_price: typing_extensions.Annotated[
        float, FieldMetadata(alias="reservePrice"), pydantic.Field(alias="reservePrice")
    ]
    delivery_method: typing_extensions.Annotated[
        DeliveryMethod, FieldMetadata(alias="deliveryMethod"), pydantic.Field(alias="deliveryMethod")
    ]
    status: typing.Optional[int] = None
    public_status: typing_extensions.Annotated[
        typing.Optional[PublicStatus], FieldMetadata(alias="publicStatus"), pydantic.Field(alias="publicStatus")
    ] = None
    bidding_history: typing_extensions.Annotated[
        typing.Optional[typing.List[BidDto]],
        FieldMetadata(alias="biddingHistory"),
        pydantic.Field(alias="biddingHistory"),
    ] = None
    lat: typing.Optional[float] = None
    lon: typing.Optional[float] = None
    winning_bidder: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="winningBidder"), pydantic.Field(alias="winningBidder")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
