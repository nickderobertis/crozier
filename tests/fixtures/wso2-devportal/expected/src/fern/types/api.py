

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .advertise_info import AdvertiseInfo
from .api_additional_properties_item import ApiAdditionalPropertiesItem
from .api_business_information import ApiBusinessInformation
from .api_endpoint_ur_ls_item import ApiEndpointUrLsItem
from .api_key_managers import ApiKeyManagers
from .api_monetization_info import ApiMonetizationInfo
from .api_operations import ApiOperations
from .api_tiers_item import ApiTiersItem
from .scope_info import ScopeInfo


class Api(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    UUID of the api
    """

    name: str = pydantic.Field()
    """
    Name of the API
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A brief description about the API
    """

    context: str = pydantic.Field()
    """
    A string that represents thecontext of the user's request
    """

    version: str = pydantic.Field()
    """
    The version of the API
    """

    provider: str = pydantic.Field()
    """
    If the provider value is not given user invoking the api will be used as the provider.
    """

    api_definition: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiDefinition"),
        pydantic.Field(
            alias="apiDefinition",
            description="Swagger definition of the API which contains details about URI templates and scopes",
        ),
    ] = None
    """
    Swagger definition of the API which contains details about URI templates and scopes
    """

    wsdl_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="wsdlUri"),
        pydantic.Field(alias="wsdlUri", description="WSDL URL if the API is based on a WSDL endpoint"),
    ] = None
    """
    WSDL URL if the API is based on a WSDL endpoint
    """

    life_cycle_status: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="lifeCycleStatus"),
        pydantic.Field(
            alias="lifeCycleStatus", description="This describes in which status of the lifecycle the API is."
        ),
    ]
    """
    This describes in which status of the lifecycle the API is.
    """

    is_default_version: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isDefaultVersion"), pydantic.Field(alias="isDefaultVersion")
    ] = None
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    This describes the transport type of the API
    """

    transport: typing.Optional[typing.List[str]] = None
    operations: typing.Optional[typing.List[ApiOperations]] = None
    authorization_header: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="authorizationHeader"),
        pydantic.Field(
            alias="authorizationHeader",
            description="Name of the Authorization header used for invoking the API. If it is not set, Authorization header name specified\nin tenant or system level will be used.",
        ),
    ] = None
    """
    Name of the Authorization header used for invoking the API. If it is not set, Authorization header name specified
    in tenant or system level will be used.
    """

    security_scheme: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="securityScheme"),
        pydantic.Field(
            alias="securityScheme",
            description="Types of API security, the current API secured with. It can be either OAuth2 or mutual SSL or both. If\nit is not set OAuth2 will be set as the security for the current API.",
        ),
    ] = None
    """
    Types of API security, the current API secured with. It can be either OAuth2 or mutual SSL or both. If
    it is not set OAuth2 will be set as the security for the current API.
    """

    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Search keywords related to the API
    """

    tiers: typing.Optional[typing.List[ApiTiersItem]] = pydantic.Field(default=None)
    """
    The subscription tiers selected for the particular API
    """

    has_thumbnail: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hasThumbnail"), pydantic.Field(alias="hasThumbnail")
    ] = None
    additional_properties: typing_extensions.Annotated[
        typing.Optional[typing.List[ApiAdditionalPropertiesItem]],
        FieldMetadata(alias="additionalProperties"),
        pydantic.Field(alias="additionalProperties", description="Custom(user defined) properties of API"),
    ] = None
    """
    Custom(user defined) properties of API
    """

    monetization: typing.Optional[ApiMonetizationInfo] = None
    endpoint_ur_ls: typing_extensions.Annotated[
        typing.Optional[typing.List[ApiEndpointUrLsItem]],
        FieldMetadata(alias="endpointURLs"),
        pydantic.Field(alias="endpointURLs"),
    ] = None
    business_information: typing_extensions.Annotated[
        typing.Optional[ApiBusinessInformation],
        FieldMetadata(alias="businessInformation"),
        pydantic.Field(alias="businessInformation"),
    ] = None
    environment_list: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="environmentList"),
        pydantic.Field(
            alias="environmentList",
            description="The environment list configured with non empty endpoint URLs for the particular API.",
        ),
    ] = None
    """
    The environment list configured with non empty endpoint URLs for the particular API.
    """

    scopes: typing.Optional[typing.List[ScopeInfo]] = None
    avg_rating: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="avgRating"),
        pydantic.Field(alias="avgRating", description="The average rating of the API"),
    ] = None
    """
    The average rating of the API
    """

    advertise_info: typing_extensions.Annotated[
        typing.Optional[AdvertiseInfo], FieldMetadata(alias="advertiseInfo"), pydantic.Field(alias="advertiseInfo")
    ] = None
    is_subscription_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSubscriptionAvailable"),
        pydantic.Field(alias="isSubscriptionAvailable"),
    ] = None
    categories: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    API categories
    """

    key_managers: typing_extensions.Annotated[
        typing.Optional[ApiKeyManagers],
        FieldMetadata(alias="keyManagers"),
        pydantic.Field(alias="keyManagers", description="API Key Managers"),
    ] = None
    """
    API Key Managers
    """

    created_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdTime"), pydantic.Field(alias="createdTime")
    ] = None
    last_updated_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastUpdatedTime"), pydantic.Field(alias="lastUpdatedTime")
    ] = None
    gateway_vendor: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gatewayVendor"), pydantic.Field(alias="gatewayVendor")
    ] = None
    async_transport_protocols: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="asyncTransportProtocols"),
        pydantic.Field(alias="asyncTransportProtocols", description="Supported transports for the aync API."),
    ] = None
    """
    Supported transports for the aync API.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
