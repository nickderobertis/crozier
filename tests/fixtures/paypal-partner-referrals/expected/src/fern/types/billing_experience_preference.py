

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BillingExperiencePreference(UniversalBaseModel):
    """
    The preference that customizes the billing experience of the customer.
    """

    experience_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the payment web experience profile.
    """

    billing_context_set: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether the partner has already displayed the billing context to the seller.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
