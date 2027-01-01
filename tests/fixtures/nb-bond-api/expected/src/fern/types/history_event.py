

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .auction_id import AuctionId
from .hex_string import HexString
from .isin import Isin


class HistoryEvent(UniversalBaseModel):
    """
    Immutable projected bond or auction event
    """

    isin: Isin
    auction_id: typing_extensions.Annotated[
        typing.Optional[AuctionId], FieldMetadata(alias="auctionId"), pydantic.Field(alias="auctionId")
    ] = None
    type: str
    block: int
    tx_hash: typing_extensions.Annotated[HexString, FieldMetadata(alias="txHash"), pydantic.Field(alias="txHash")]
    payload: typing.Any

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
