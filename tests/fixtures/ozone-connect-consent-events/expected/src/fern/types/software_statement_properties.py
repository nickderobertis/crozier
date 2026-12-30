

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SoftwareStatementProperties(UniversalBaseModel):
    """
    The decoded software statement retrieved from the Trust Framework that provides
    the properties of the Client.

    Please note:

      - The JSON payload will contain other properties in addition to those listed
        here. The properties listed here are considered most relevant for activities
        such as TPP logo retrieval and JWS verification.
      - The content reflects elements of discovery metadata, which in generally
        defined as a file rather than an API. Providing constraints such as
        `minLength` and `maxLength` is impractical in this context

    The full software statement record is also available in the Trust Framework.
    Please also refer the Registration Framework page in the CBUAE standards for
    additional guidance on these properties.
    """

    redirect_uris: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The redirect URIs registered by the TPP at the Trust Framework
    """

    client_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the Client to be presented to the End-User.
    """

    client_uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL of the home page of the Client.
    """

    logo_uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL of the Client logo.
    """

    jwks_uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL of the Client JSON Web Key Set (JWKS) at the Trust Framework.
    """

    client_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique Client Identifier.
    """

    roles: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The roles under which the organization is registered at the Trust Framework.
    """

    sector_identifier_uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL using the https scheme to be used in calculating Pseudonymous Identifiers by the OP. Allows redirect URI values to be grouped, easing registration management.
    """

    application_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Client application type.
    """

    organisation_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Organization identifier for organization that owns the Client.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
