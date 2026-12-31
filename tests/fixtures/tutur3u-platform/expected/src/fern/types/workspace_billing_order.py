

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workspace_billing_json_value import WorkspaceBillingJsonValue


class WorkspaceBillingOrder(UniversalBaseModel):
    id: typing.Optional[WorkspaceBillingJsonValue] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[WorkspaceBillingJsonValue], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    billing_reason: typing_extensions.Annotated[
        str, FieldMetadata(alias="billingReason"), pydantic.Field(alias="billingReason")
    ]
    total_amount: typing_extensions.Annotated[
        typing.Optional[WorkspaceBillingJsonValue],
        FieldMetadata(alias="totalAmount"),
        pydantic.Field(alias="totalAmount"),
    ] = None
    original_amount: typing_extensions.Annotated[
        float, FieldMetadata(alias="originalAmount"), pydantic.Field(alias="originalAmount")
    ]
    currency: str
    status: typing.Optional[WorkspaceBillingJsonValue] = None
    product_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="productName"), pydantic.Field(alias="productName")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
