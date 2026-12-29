

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .shopping_webentity_shopping_annotation_offer_availability_info_availability import (
    ShoppingWebentityShoppingAnnotationOfferAvailabilityInfoAvailability,
)


class ShoppingWebentityShoppingAnnotationOfferAvailabilityInfo(UniversalBaseModel):
    availability: typing.Optional[ShoppingWebentityShoppingAnnotationOfferAvailabilityInfoAvailability] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
