

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .auction_item_dto import AuctionItemDto
from .listings_query_params import ListingsQueryParams


class ListingsVm(UniversalBaseModel):
    auctions: typing.Optional[typing.List[AuctionItemDto]] = None
    query_params: typing_extensions.Annotated[
        typing.Optional[ListingsQueryParams], FieldMetadata(alias="queryParams"), pydantic.Field(alias="queryParams")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
