

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rest_endpoint_features_enum_list import RestEndpointFeaturesEnumList


class FirstPartyDetails(UniversalBaseModel):
    """
    The integration details for PayPal first party REST endpoints.
    """

    features: RestEndpointFeaturesEnumList
    seller_nonce: str = pydantic.Field()
    """
    S256 - The code verifier must be high-entropy cryptographic random string with a byte length of 43-128 range.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
