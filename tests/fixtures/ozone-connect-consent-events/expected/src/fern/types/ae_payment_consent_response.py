

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_event_notification import AeEventNotification
from .ae_meta_multi_authorization import AeMetaMultiAuthorization
from .ae_payment_consent_response_data import AePaymentConsentResponseData


class AePaymentConsentResponse(UniversalBaseModel):
    """
    Payment Consent Response Schema
    """

    data: typing_extensions.Annotated[
        AePaymentConsentResponseData, FieldMetadata(alias="Data"), pydantic.Field(alias="Data")
    ]
    subscription: typing_extensions.Annotated[
        typing.Optional[AeEventNotification], FieldMetadata(alias="Subscription"), pydantic.Field(alias="Subscription")
    ] = None
    meta: typing_extensions.Annotated[
        typing.Optional[AeMetaMultiAuthorization], FieldMetadata(alias="Meta"), pydantic.Field(alias="Meta")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
