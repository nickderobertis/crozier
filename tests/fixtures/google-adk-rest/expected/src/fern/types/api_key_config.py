

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .http_element_location import HttpElementLocation


class ApiKeyConfig(UniversalBaseModel):
    """
    Config for authentication with API key.

    This data type is not supported in Gemini API.
    """

    api_key_secret: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiKeySecret"),
        pydantic.Field(
            alias="apiKeySecret",
            description="Optional. The name of the SecretManager secret version resource storing the API key. Format: `projects/{project}/secrets/{secrete}/versions/{version}` - If both `api_key_secret` and `api_key_string` are specified, this field takes precedence over `api_key_string`. - If specified, the `secretmanager.versions.access` permission should be granted to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) on the specified resource.",
        ),
    ] = None
    """
    Optional. The name of the SecretManager secret version resource storing the API key. Format: `projects/{project}/secrets/{secrete}/versions/{version}` - If both `api_key_secret` and `api_key_string` are specified, this field takes precedence over `api_key_string`. - If specified, the `secretmanager.versions.access` permission should be granted to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) on the specified resource.
    """

    api_key_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiKeyString"),
        pydantic.Field(alias="apiKeyString", description="Optional. The API key to be used in the request directly."),
    ] = None
    """
    Optional. The API key to be used in the request directly.
    """

    http_element_location: typing_extensions.Annotated[
        typing.Optional[HttpElementLocation],
        FieldMetadata(alias="httpElementLocation"),
        pydantic.Field(alias="httpElementLocation", description="Optional. The location of the API key."),
    ] = None
    """
    Optional. The location of the API key.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. The parameter name of the API key. E.g. If the API request is "https://example.com/act?api_key=", "api_key" would be the parameter name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
