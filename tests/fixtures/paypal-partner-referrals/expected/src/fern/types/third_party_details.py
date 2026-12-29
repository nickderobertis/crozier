

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rest_api_integration_rest_endpoint_features_enum_list import RestApiIntegrationRestEndpointFeaturesEnumList
from .signup_mode import SignupMode


class ThirdPartyDetails(UniversalBaseModel):
    """
    The integration details for PayPal REST endpoints.
    """

    features: typing.Optional[RestApiIntegrationRestEndpointFeaturesEnumList] = None
    signup_mode: typing.Optional[SignupMode] = None
    organization: typing.Optional[str] = pydantic.Field(default=None)
    """
    The organization to which the account will belong in the partner’s hierarchy, as a path.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
