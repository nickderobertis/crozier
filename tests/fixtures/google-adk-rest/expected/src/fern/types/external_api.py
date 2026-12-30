

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .api_auth import ApiAuth
from .api_spec import ApiSpec
from .auth_config import AuthConfig
from .external_api_elastic_search_params import ExternalApiElasticSearchParams
from .external_api_simple_search_params import ExternalApiSimpleSearchParams


class ExternalApi(UniversalBaseModel):
    """
    Retrieve from data source powered by external API for grounding.

    The external API is not owned by Google, but need to follow the pre-defined
    API spec. This data type is not supported in Gemini API.
    """

    api_auth: typing_extensions.Annotated[
        typing.Optional[ApiAuth],
        FieldMetadata(alias="apiAuth"),
        pydantic.Field(
            alias="apiAuth",
            description="The authentication config to access the API. Deprecated. Please use auth_config instead.",
        ),
    ] = None
    """
    The authentication config to access the API. Deprecated. Please use auth_config instead.
    """

    api_spec: typing_extensions.Annotated[
        typing.Optional[ApiSpec],
        FieldMetadata(alias="apiSpec"),
        pydantic.Field(alias="apiSpec", description="The API spec that the external API implements."),
    ] = None
    """
    The API spec that the external API implements.
    """

    auth_config: typing_extensions.Annotated[
        typing.Optional[AuthConfig],
        FieldMetadata(alias="authConfig"),
        pydantic.Field(alias="authConfig", description="The authentication config to access the API."),
    ] = None
    """
    The authentication config to access the API.
    """

    elastic_search_params: typing_extensions.Annotated[
        typing.Optional[ExternalApiElasticSearchParams],
        FieldMetadata(alias="elasticSearchParams"),
        pydantic.Field(alias="elasticSearchParams", description="Parameters for the elastic search API."),
    ] = None
    """
    Parameters for the elastic search API.
    """

    endpoint: typing.Optional[str] = pydantic.Field(default=None)
    """
    The endpoint of the external API. The system will call the API at this endpoint to retrieve the data for grounding. Example: https://acme.com:443/search
    """

    simple_search_params: typing_extensions.Annotated[
        typing.Optional[ExternalApiSimpleSearchParams],
        FieldMetadata(alias="simpleSearchParams"),
        pydantic.Field(alias="simpleSearchParams", description="Parameters for the simple search API."),
    ] = None
    """
    Parameters for the simple search API.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
