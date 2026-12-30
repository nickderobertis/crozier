

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_insurance_consent_body_data import AeInsuranceConsentBodyData
from .ae_insurance_consent_body_meta import AeInsuranceConsentBodyMeta
from .ae_insurance_consent_body_subscription import AeInsuranceConsentBodySubscription


class AeInsuranceConsentBody(UniversalBaseModel):
    data: typing_extensions.Annotated[
        AeInsuranceConsentBodyData, FieldMetadata(alias="Data"), pydantic.Field(alias="Data")
    ]
    meta: typing_extensions.Annotated[
        typing.Optional[AeInsuranceConsentBodyMeta], FieldMetadata(alias="Meta"), pydantic.Field(alias="Meta")
    ] = None
    subscription: typing_extensions.Annotated[
        typing.Optional[AeInsuranceConsentBodySubscription],
        FieldMetadata(alias="Subscription"),
        pydantic.Field(alias="Subscription"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
