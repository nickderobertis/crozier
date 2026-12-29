

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .api_auth_api_key_config import ApiAuthApiKeyConfig


class ApiAuth(UniversalBaseModel):
    """
    The generic reusable api auth config.

    Deprecated. Please use AuthConfig (google/cloud/aiplatform/master/auth.proto)
    instead. This data type is not supported in Gemini API.
    """

    api_key_config: typing_extensions.Annotated[
        typing.Optional[ApiAuthApiKeyConfig],
        FieldMetadata(alias="apiKeyConfig"),
        pydantic.Field(alias="apiKeyConfig", description="The API secret."),
    ] = None
    """
    The API secret.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
