

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workspace_billing_json_value import WorkspaceBillingJsonValue


class WorkspaceBillingProduct(UniversalBaseModel):
    id: typing.Optional[WorkspaceBillingJsonValue] = None
    name: typing.Optional[WorkspaceBillingJsonValue] = None
    description: typing.Optional[WorkspaceBillingJsonValue] = None
    price: typing.Optional[WorkspaceBillingJsonValue] = None
    recurring_interval: typing.Optional[WorkspaceBillingJsonValue] = None
    tier: typing.Optional[WorkspaceBillingJsonValue] = None
    pricing_model: typing.Optional[WorkspaceBillingJsonValue] = None
    price_per_seat: typing.Optional[WorkspaceBillingJsonValue] = None
    max_seats: typing.Optional[WorkspaceBillingJsonValue] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
