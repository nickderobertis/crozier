

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .order_id import OrderId
from .provider_id import ProviderId


class Lineage(UniversalBaseModel):
    root_order_id: OrderId
    parent_order_id: OrderId
    depth: int
    chain: typing.List[ProviderId]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
