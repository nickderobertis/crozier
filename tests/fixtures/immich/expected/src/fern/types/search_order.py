

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .asset_order import AssetOrder
from .search_order_field import SearchOrderField


class SearchOrder(UniversalBaseModel):
    direction: typing.Optional[AssetOrder] = None
    field: typing.Optional[SearchOrderField] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
