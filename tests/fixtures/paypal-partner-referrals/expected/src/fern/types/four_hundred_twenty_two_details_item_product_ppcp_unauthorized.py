

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .four_hundred_twenty_two_details_item_product_ppcp_unauthorized_description import (
    FourHundredTwentyTwoDetailsItemProductPpcpUnauthorizedDescription,
)


class FourHundredTwentyTwoDetailsItemProductPpcpUnauthorized(UniversalBaseModel):
    description: typing.Optional[FourHundredTwentyTwoDetailsItemProductPpcpUnauthorizedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
