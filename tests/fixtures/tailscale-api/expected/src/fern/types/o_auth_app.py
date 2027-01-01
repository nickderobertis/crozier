

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OAuthApp(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for the OAuth app.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the OAuth app.
    Must be between 3 and 50 characters and contain only alphanumeric characters, dashes, periods, and underscores.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable description of the OAuth app.
    Must be at most 300 characters.
    """

    redirect_ur_is: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="redirectURIs"),
        pydantic.Field(
            alias="redirectURIs",
            description="The list of permitted redirect URIs for the OAuth authorization code flow.\nAt least one redirect URI is required.\n\nEach URI must use the `https` scheme, except for `localhost`, `127.0.0.1`, and `::1`,\nwhich may use any scheme. Raw IP address hosts are not permitted.",
        ),
    ] = None
    """
    The list of permitted redirect URIs for the OAuth authorization code flow.
    At least one redirect URI is required.
    
    Each URI must use the `https` scheme, except for `localhost`, `127.0.0.1`, and `::1`,
    which may use any scheme. Raw IP address hosts are not permitted.
    """

    scopes: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of OAuth scopes granted to the app.
    Must be non-empty.
    Learn more about [OAuth clients and scopes](/kb/1215/oauth-clients).
    """

    allowed_node_attributes: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="allowedNodeAttributes"),
        pydantic.Field(
            alias="allowedNodeAttributes",
            description="The list of custom node attributes that the OAuth app is allowed to set.",
        ),
    ] = None
    """
    The list of custom node attributes that the OAuth app is allowed to set.
    """

    client_secret: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientSecret"),
        pydantic.Field(
            alias="clientSecret",
            description="The client secret for the OAuth app.\nOnly populated when the app is created and cannot be retrieved afterwards.",
        ),
    ] = None
    """
    The client secret for the OAuth app.
    Only populated when the app is created and cannot be retrieved afterwards.
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time the OAuth app was created.
    """

    updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time the OAuth app was last updated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
