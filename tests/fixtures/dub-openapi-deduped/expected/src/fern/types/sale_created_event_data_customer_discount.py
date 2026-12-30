

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sale_created_event_data_customer_discount_interval import SaleCreatedEventDataCustomerDiscountInterval
from .sale_created_event_data_customer_discount_type import SaleCreatedEventDataCustomerDiscountType


class SaleCreatedEventDataCustomerDiscount(UniversalBaseModel):
    id: str
    coupon_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="couponId"), pydantic.Field(alias="couponId")
    ] = None
    coupon_test_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="couponTestId"), pydantic.Field(alias="couponTestId")
    ] = None
    amount: float
    type: SaleCreatedEventDataCustomerDiscountType
    duration: typing.Optional[float] = None
    interval: typing.Optional[SaleCreatedEventDataCustomerDiscountInterval] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
