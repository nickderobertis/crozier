

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sku_name import SkuName
from .sku_tier import SkuTier


class Sku(UniversalBaseModel):
    """
    The SKU type.
    """

    name: typing.Optional[SkuName] = pydantic.Field(default=None)
    """
    SKU name.
    """

    tier: typing.Optional[SkuTier] = pydantic.Field(default=None)
    """
    The SKU tier. This is based on the SKU name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
