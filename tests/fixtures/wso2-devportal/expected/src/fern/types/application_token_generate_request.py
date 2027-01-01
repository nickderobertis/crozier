

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_token_generate_request_additional_properties import (
    ApplicationTokenGenerateRequestAdditionalProperties,
)
from .application_token_generate_request_grant_type import ApplicationTokenGenerateRequestGrantType


class ApplicationTokenGenerateRequest(UniversalBaseModel):
    consumer_secret: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="consumerSecret"),
        pydantic.Field(alias="consumerSecret", description="Consumer secret of the application"),
    ] = None
    """
    Consumer secret of the application
    """

    validity_period: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="validityPeriod"),
        pydantic.Field(alias="validityPeriod", description="Token validity period"),
    ] = None
    """
    Token validity period
    """

    scopes: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Allowed scopes (space seperated) for the access token
    """

    revoke_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="revokeToken"),
        pydantic.Field(alias="revokeToken", description="Token to be revoked, if any"),
    ] = None
    """
    Token to be revoked, if any
    """

    grant_type: typing_extensions.Annotated[
        typing.Optional[ApplicationTokenGenerateRequestGrantType],
        FieldMetadata(alias="grantType"),
        pydantic.Field(alias="grantType"),
    ] = None
    additional_properties: typing_extensions.Annotated[
        typing.Optional[ApplicationTokenGenerateRequestAdditionalProperties],
        FieldMetadata(alias="additionalProperties"),
        pydantic.Field(
            alias="additionalProperties", description="Additional parameters if Authorization server needs any"
        ),
    ] = None
    """
    Additional parameters if Authorization server needs any
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
