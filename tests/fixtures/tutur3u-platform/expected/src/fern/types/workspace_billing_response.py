

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workspace_billing_credit_pack import WorkspaceBillingCreditPack
from .workspace_billing_json_value import WorkspaceBillingJsonValue
from .workspace_billing_order import WorkspaceBillingOrder
from .workspace_billing_seat_status import WorkspaceBillingSeatStatus
from .workspace_billing_subscription import WorkspaceBillingSubscription


class WorkspaceBillingResponse(UniversalBaseModel):
    is_personal_workspace: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isPersonalWorkspace"), pydantic.Field(alias="isPersonalWorkspace")
    ]
    subscription: WorkspaceBillingSubscription
    products: typing.List[typing.Optional[WorkspaceBillingJsonValue]]
    credit_packs: typing_extensions.Annotated[
        typing.List[WorkspaceBillingCreditPack], FieldMetadata(alias="creditPacks"), pydantic.Field(alias="creditPacks")
    ]
    orders: typing.List[WorkspaceBillingOrder]
    seat_list: typing_extensions.Annotated[
        typing.Optional[WorkspaceBillingJsonValue], FieldMetadata(alias="seatList"), pydantic.Field(alias="seatList")
    ] = None
    seat_status: typing_extensions.Annotated[
        WorkspaceBillingSeatStatus, FieldMetadata(alias="seatStatus"), pydantic.Field(alias="seatStatus")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
