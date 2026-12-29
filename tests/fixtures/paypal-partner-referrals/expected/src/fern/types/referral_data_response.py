

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .referral_data import ReferralData
from .referral_data_response_definitions_link_description_list import ReferralDataResponseDefinitionsLinkDescriptionList


class ReferralDataResponse(UniversalBaseModel):
    """
    The share referral data response.
    """

    partner_referral_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID to access the customer's data shared by the partner with PayPal.
    """

    submitter_payer_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The payer ID of the partner who shared the referral data.
    """

    submitter_client_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The client ID of the partner who shared the referral data. This cliend ID will be returned only when the caller is determined as an internal partner, which means the scope of the caller's security context only have "https://uri.paypal.com/services/customer/partner-referrals", For more information, see <a href="https://github.paypal.com/Customers-R/partnselleronbnodeserv/blob/b0a631c43e80a4dd43d34c01f479c272b3287796/src/helpers/securityContextHelpers.js#L143">Api Actor type in Typhoon service</a>.
    """

    referral_data: typing.Optional[ReferralData] = None
    links: typing.Optional[ReferralDataResponseDefinitionsLinkDescriptionList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
