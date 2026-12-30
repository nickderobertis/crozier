

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .billing_experience_preference import BillingExperiencePreference


class BillingAgreement(UniversalBaseModel):
    """
    The details of the billing agreement between the partner and a seller.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The billing agreement description.
    """

    billing_experience_preference: typing.Optional[BillingExperiencePreference] = None
    merchant_custom_data: typing.Optional[str] = pydantic.Field(default=None)
    """
    The custom data for the billing agreement.
    """

    approval_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL to which to redirect seller to accept the billing agreement.
    """

    ec_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    The billing agreement token for the agreement.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
