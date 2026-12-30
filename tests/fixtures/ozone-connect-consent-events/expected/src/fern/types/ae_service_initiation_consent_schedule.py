

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_service_initiation_file_payment_consent import AeServiceInitiationFilePaymentConsent
from .ae_service_initiation_long_lived_payment_consent import AeServiceInitiationLongLivedPaymentConsent
from .ae_service_initiation_single_payment import AeServiceInitiationSinglePayment


class AeServiceInitiationConsentSchedule(UniversalBaseModel):
    """
    The various payment types that can be initiated:
    * A Single Payment
    * A Multi-Payment
    * A Combined Payment (one SinglePayment and one MultiPayment)
    """

    single_payment: typing_extensions.Annotated[
        typing.Optional[AeServiceInitiationSinglePayment],
        FieldMetadata(alias="SinglePayment"),
        pydantic.Field(alias="SinglePayment"),
    ] = None
    multi_payment: typing_extensions.Annotated[
        typing.Optional[AeServiceInitiationLongLivedPaymentConsent],
        FieldMetadata(alias="MultiPayment"),
        pydantic.Field(alias="MultiPayment"),
    ] = None
    file_payment: typing_extensions.Annotated[
        typing.Optional[AeServiceInitiationFilePaymentConsent],
        FieldMetadata(alias="FilePayment"),
        pydantic.Field(alias="FilePayment"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
