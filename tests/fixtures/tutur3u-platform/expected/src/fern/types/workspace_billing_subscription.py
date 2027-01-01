

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workspace_billing_json_value import WorkspaceBillingJsonValue
from .workspace_billing_product import WorkspaceBillingProduct


class WorkspaceBillingSubscription(UniversalBaseModel):
    id: typing.Optional[WorkspaceBillingJsonValue] = None
    status: typing.Optional[WorkspaceBillingJsonValue] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[WorkspaceBillingJsonValue], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    current_period_start: typing_extensions.Annotated[
        typing.Optional[WorkspaceBillingJsonValue],
        FieldMetadata(alias="currentPeriodStart"),
        pydantic.Field(alias="currentPeriodStart"),
    ] = None
    current_period_end: typing_extensions.Annotated[
        typing.Optional[WorkspaceBillingJsonValue],
        FieldMetadata(alias="currentPeriodEnd"),
        pydantic.Field(alias="currentPeriodEnd"),
    ] = None
    cancel_at_period_end: typing_extensions.Annotated[
        typing.Optional[WorkspaceBillingJsonValue],
        FieldMetadata(alias="cancelAtPeriodEnd"),
        pydantic.Field(alias="cancelAtPeriodEnd"),
    ] = None
    product: WorkspaceBillingProduct
    seat_count: typing_extensions.Annotated[
        typing.Optional[WorkspaceBillingJsonValue], FieldMetadata(alias="seatCount"), pydantic.Field(alias="seatCount")
    ] = None
    seat_list: typing_extensions.Annotated[
        typing.Optional[WorkspaceBillingJsonValue], FieldMetadata(alias="seatList"), pydantic.Field(alias="seatList")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
