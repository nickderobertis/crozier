

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ApiAuthApiKeyConfig(UniversalBaseModel):
    """
    The API secret. This data type is not supported in Gemini API.
    """

    api_key_secret_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiKeySecretVersion"),
        pydantic.Field(
            alias="apiKeySecretVersion",
            description="Required. The SecretManager secret version resource name storing API key. e.g. projects/{project}/secrets/{secret}/versions/{version}",
        ),
    ] = None
    """
    Required. The SecretManager secret version resource name storing API key. e.g. projects/{project}/secrets/{secret}/versions/{version}
    """

    api_key_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiKeyString"),
        pydantic.Field(
            alias="apiKeyString", description="The API key string. Either this or `api_key_secret_version` must be set."
        ),
    ] = None
    """
    The API key string. Either this or `api_key_secret_version` must be set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
