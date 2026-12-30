

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BidDtoAuctionTitle(UniversalBaseModel):
    id: typing.Optional[int] = None
    auction_item_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="auctionItemId"), pydantic.Field(alias="auctionItemId")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None
    amount: typing.Optional[float] = None
    currency_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="currencyId"), pydantic.Field(alias="currencyId")
    ] = None
    created_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdUtc"), pydantic.Field(alias="createdUtc")
    ] = None
    title: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
