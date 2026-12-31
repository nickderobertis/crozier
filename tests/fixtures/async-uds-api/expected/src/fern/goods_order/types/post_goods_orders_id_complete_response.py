

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.goods_order_detailed import GoodsOrderDetailed
from .post_goods_orders_id_complete_response_transaction import PostGoodsOrdersIdCompleteResponseTransaction


class PostGoodsOrdersIdCompleteResponse(UniversalBaseModel):
    transaction: typing.Optional[PostGoodsOrdersIdCompleteResponseTransaction] = pydantic.Field(default=None)
    """
    Transaction information.
    """

    order: typing.Optional[GoodsOrderDetailed] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
