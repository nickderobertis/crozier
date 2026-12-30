

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .legal_consent_type import LegalConsentType


class LegalConsent(UniversalBaseModel):
    """
    The customer-provided consent.
    """

    type: LegalConsentType = pydantic.Field()
    """
    The type of consent. `SHARE_DATA_CONSENT` gives consent to you to share your customer's data with PayPal.
    """

    granted: bool = pydantic.Field()
    """
    Indicates whether the customer agreed to share this type of data. To give consent, specify `true`. To withhold consent, specify `false`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
