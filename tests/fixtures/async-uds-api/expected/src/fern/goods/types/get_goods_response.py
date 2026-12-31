

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.goods_info_type import GoodsInfoType


class GetGoodsResponse(UniversalBaseModel):
    rows: typing.Optional[typing.List[GoodsInfoType]] = pydantic.Field(default=None)
    """
    Goods information.
    """

    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Goods amount.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
