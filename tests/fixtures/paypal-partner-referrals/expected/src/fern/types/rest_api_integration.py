

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .first_party_details import FirstPartyDetails
from .rest_api_integration_integration_method import RestApiIntegrationIntegrationMethod
from .rest_api_integration_integration_type import RestApiIntegrationIntegrationType
from .third_party_details import ThirdPartyDetails


class RestApiIntegration(UniversalBaseModel):
    """
    The integration details for PayPal REST endpoints.
    """

    integration_method: typing.Optional[RestApiIntegrationIntegrationMethod] = pydantic.Field(default=None)
    """
    The REST-credential integration method.
    """

    integration_type: RestApiIntegrationIntegrationType = pydantic.Field()
    """
    The type of REST-endpoint integration. To integrate with Braintree v.zero for PayPal REST endpoints, specify `third_party_details`.
    """

    first_party_details: typing.Optional[FirstPartyDetails] = None
    third_party_details: typing.Optional[ThirdPartyDetails] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
