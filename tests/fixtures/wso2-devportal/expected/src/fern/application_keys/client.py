

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.application_key import ApplicationKey
from ..types.application_key_additional_properties import ApplicationKeyAdditionalProperties
from ..types.application_key_key_type import ApplicationKeyKeyType
from ..types.application_key_list import ApplicationKeyList
from ..types.application_key_mode import ApplicationKeyMode
from ..types.application_key_re_generate_response import ApplicationKeyReGenerateResponse
from ..types.application_token import ApplicationToken
from .raw_client import AsyncRawApplicationKeysClient, RawApplicationKeysClient
from .types.application_key_generate_request_additional_properties import (
    ApplicationKeyGenerateRequestAdditionalProperties,
)
from .types.application_key_generate_request_key_type import ApplicationKeyGenerateRequestKeyType
from .types.application_key_mapping_request_key_type import ApplicationKeyMappingRequestKeyType


OMIT = typing.cast(typing.Any, ...)


class ApplicationKeysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApplicationKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApplicationKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApplicationKeysClient
        """
        return self._raw_client

    def generate_application_keys(
        self,
        application_id: str,
        *,
        organization_id: str,
        key_type: ApplicationKeyGenerateRequestKeyType,
        grant_types_to_be_supported: typing.Sequence[str],
        wso2tenant: typing.Optional[str] = None,
        key_manager: typing.Optional[str] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        validity_time: typing.Optional[str] = OMIT,
        additional_properties: typing.Optional[ApplicationKeyGenerateRequestAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationKey:
        """
        Generate keys (Consumer key/secret) for application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        key_type : ApplicationKeyGenerateRequestKeyType

        grant_types_to_be_supported : typing.Sequence[str]
            Grant types that should be supported by the application

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        key_manager : typing.Optional[str]
            key Manager to Generate Keys

        callback_url : typing.Optional[str]
            Callback URL

        scopes : typing.Optional[typing.Sequence[str]]
            Allowed scopes for the access token

        validity_time : typing.Optional[str]

        additional_properties : typing.Optional[ApplicationKeyGenerateRequestAdditionalProperties]
            Additional properties needed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationKey
            OK.
            Keys are generated.

        Examples
        --------
        from fern.application_keys import ApplicationKeyGenerateRequestKeyType

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_keys.generate_application_keys(
            application_id="applicationId",
            organization_id="organizationId",
            key_type=ApplicationKeyGenerateRequestKeyType.PRODUCTION,
            grant_types_to_be_supported=["password", "client_credentials"],
        )
        """
        _response = self._raw_client.generate_application_keys(
            application_id,
            organization_id=organization_id,
            key_type=key_type,
            grant_types_to_be_supported=grant_types_to_be_supported,
            wso2tenant=wso2tenant,
            key_manager=key_manager,
            callback_url=callback_url,
            scopes=scopes,
            validity_time=validity_time,
            additional_properties=additional_properties,
            request_options=request_options,
        )
        return _response.data

    def map_application_keys(
        self,
        application_id: str,
        *,
        organization_id: str,
        consumer_key: str,
        key_type: ApplicationKeyMappingRequestKeyType,
        wso2tenant: typing.Optional[str] = None,
        consumer_secret: typing.Optional[str] = OMIT,
        key_manager: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationKey:
        """
        Map keys (Consumer key/secret) to an application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        consumer_key : str
            Consumer key of the application

        key_type : ApplicationKeyMappingRequestKeyType

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        consumer_secret : typing.Optional[str]
            Consumer secret of the application

        key_manager : typing.Optional[str]
            Key Manager Name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationKey
            OK.
            Keys are mapped.

        Examples
        --------
        from fern.application_keys import ApplicationKeyMappingRequestKeyType

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_keys.map_application_keys(
            application_id="applicationId",
            organization_id="organizationId",
            consumer_key="oYhwZu4P2ThDmiDprBk6c0YfjR8a",
            key_type=ApplicationKeyMappingRequestKeyType.PRODUCTION,
        )
        """
        _response = self._raw_client.map_application_keys(
            application_id,
            organization_id=organization_id,
            consumer_key=consumer_key,
            key_type=key_type,
            wso2tenant=wso2tenant,
            consumer_secret=consumer_secret,
            key_manager=key_manager,
            request_options=request_options,
        )
        return _response.data

    def retrieve_all_application_keys(
        self,
        application_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationKeyList:
        """
        Retrieve keys (Consumer key/secret) of application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationKeyList
            OK.
            Keys are returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_keys.retrieve_all_application_keys(
            application_id="applicationId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.retrieve_all_application_keys(
            application_id, organization_id=organization_id, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data

    def get_key_details_of_a_given_type(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        group_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationKey:
        """
        This operation can be used to retrieve key details of an individual application specifying the key type in the URI.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        group_id : typing.Optional[str]
            Application Group Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationKey
            OK.
            Keys of given type are returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_keys.get_key_details_of_a_given_type(
            application_id="applicationId",
            key_mapping_id="keyMappingId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_key_details_of_a_given_type(
            application_id,
            key_mapping_id,
            organization_id=organization_id,
            group_id=group_id,
            request_options=request_options,
        )
        return _response.data

    def update_grant_types_and_callback_url_of_an_application(
        self,
        application_id: str,
        key_mapping_id_: str,
        *,
        organization_id: str,
        key_mapping_id: typing.Optional[str] = OMIT,
        key_manager: typing.Optional[str] = OMIT,
        consumer_key: typing.Optional[str] = OMIT,
        consumer_secret: typing.Optional[str] = OMIT,
        supported_grant_types: typing.Optional[typing.Sequence[str]] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        key_state: typing.Optional[str] = OMIT,
        key_type: typing.Optional[ApplicationKeyKeyType] = OMIT,
        mode: typing.Optional[ApplicationKeyMode] = OMIT,
        group_id: typing.Optional[str] = OMIT,
        token: typing.Optional[ApplicationToken] = OMIT,
        additional_properties: typing.Optional[ApplicationKeyAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationKey:
        """
        This operation can be used to update grant types and callback url of an application. (Consumer Key and Consumer Secret are ignored) Upon succesfull you will retrieve the updated key details as the response.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id_ : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        key_mapping_id : typing.Optional[str]
            Key Manager Mapping UUID

        key_manager : typing.Optional[str]
            Key Manager Name

        consumer_key : typing.Optional[str]
            Consumer key of the application

        consumer_secret : typing.Optional[str]
            Consumer secret of the application

        supported_grant_types : typing.Optional[typing.Sequence[str]]
            The grant types that are supported by the application

        callback_url : typing.Optional[str]
            Callback URL

        key_state : typing.Optional[str]
            Describes the state of the key generation.

        key_type : typing.Optional[ApplicationKeyKeyType]
            Describes to which endpoint the key belongs

        mode : typing.Optional[ApplicationKeyMode]
            Describe the which mode Application Mapped.

        group_id : typing.Optional[str]
            Application group id (if any).

        token : typing.Optional[ApplicationToken]

        additional_properties : typing.Optional[ApplicationKeyAdditionalProperties]
            additionalProperties (if any).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationKey
            Ok.
            Grant types or/and callback url is/are updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_keys.update_grant_types_and_callback_url_of_an_application(
            application_id="applicationId",
            key_mapping_id_="keyMappingId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.update_grant_types_and_callback_url_of_an_application(
            application_id,
            key_mapping_id_,
            organization_id=organization_id,
            key_mapping_id=key_mapping_id,
            key_manager=key_manager,
            consumer_key=consumer_key,
            consumer_secret=consumer_secret,
            supported_grant_types=supported_grant_types,
            callback_url=callback_url,
            key_state=key_state,
            key_type=key_type,
            mode=mode,
            group_id=group_id,
            token=token,
            additional_properties=additional_properties,
            request_options=request_options,
        )
        return _response.data

    def re_generate_consumer_secret(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationKeyReGenerateResponse:
        """
        This operation can be used to re generate consumer secret for an application for the give key type

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationKeyReGenerateResponse
            OK.
            Keys are re generated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_keys.re_generate_consumer_secret(
            application_id="applicationId",
            key_mapping_id="keyMappingId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.re_generate_consumer_secret(
            application_id, key_mapping_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def clean_up_application_keys(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Clean up keys after failed key generation of an application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_keys.clean_up_application_keys(
            application_id="applicationId",
            key_mapping_id="keyMappingId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.clean_up_application_keys(
            application_id,
            key_mapping_id,
            organization_id=organization_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data


class AsyncApplicationKeysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApplicationKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApplicationKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApplicationKeysClient
        """
        return self._raw_client

    async def generate_application_keys(
        self,
        application_id: str,
        *,
        organization_id: str,
        key_type: ApplicationKeyGenerateRequestKeyType,
        grant_types_to_be_supported: typing.Sequence[str],
        wso2tenant: typing.Optional[str] = None,
        key_manager: typing.Optional[str] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        validity_time: typing.Optional[str] = OMIT,
        additional_properties: typing.Optional[ApplicationKeyGenerateRequestAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationKey:
        """
        Generate keys (Consumer key/secret) for application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        key_type : ApplicationKeyGenerateRequestKeyType

        grant_types_to_be_supported : typing.Sequence[str]
            Grant types that should be supported by the application

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        key_manager : typing.Optional[str]
            key Manager to Generate Keys

        callback_url : typing.Optional[str]
            Callback URL

        scopes : typing.Optional[typing.Sequence[str]]
            Allowed scopes for the access token

        validity_time : typing.Optional[str]

        additional_properties : typing.Optional[ApplicationKeyGenerateRequestAdditionalProperties]
            Additional properties needed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationKey
            OK.
            Keys are generated.

        Examples
        --------
        import asyncio

        from fern.application_keys import ApplicationKeyGenerateRequestKeyType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_keys.generate_application_keys(
                application_id="applicationId",
                organization_id="organizationId",
                key_type=ApplicationKeyGenerateRequestKeyType.PRODUCTION,
                grant_types_to_be_supported=["password", "client_credentials"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_application_keys(
            application_id,
            organization_id=organization_id,
            key_type=key_type,
            grant_types_to_be_supported=grant_types_to_be_supported,
            wso2tenant=wso2tenant,
            key_manager=key_manager,
            callback_url=callback_url,
            scopes=scopes,
            validity_time=validity_time,
            additional_properties=additional_properties,
            request_options=request_options,
        )
        return _response.data

    async def map_application_keys(
        self,
        application_id: str,
        *,
        organization_id: str,
        consumer_key: str,
        key_type: ApplicationKeyMappingRequestKeyType,
        wso2tenant: typing.Optional[str] = None,
        consumer_secret: typing.Optional[str] = OMIT,
        key_manager: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationKey:
        """
        Map keys (Consumer key/secret) to an application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        consumer_key : str
            Consumer key of the application

        key_type : ApplicationKeyMappingRequestKeyType

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        consumer_secret : typing.Optional[str]
            Consumer secret of the application

        key_manager : typing.Optional[str]
            Key Manager Name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationKey
            OK.
            Keys are mapped.

        Examples
        --------
        import asyncio

        from fern.application_keys import ApplicationKeyMappingRequestKeyType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_keys.map_application_keys(
                application_id="applicationId",
                organization_id="organizationId",
                consumer_key="oYhwZu4P2ThDmiDprBk6c0YfjR8a",
                key_type=ApplicationKeyMappingRequestKeyType.PRODUCTION,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.map_application_keys(
            application_id,
            organization_id=organization_id,
            consumer_key=consumer_key,
            key_type=key_type,
            wso2tenant=wso2tenant,
            consumer_secret=consumer_secret,
            key_manager=key_manager,
            request_options=request_options,
        )
        return _response.data

    async def retrieve_all_application_keys(
        self,
        application_id: str,
        *,
        organization_id: str,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationKeyList:
        """
        Retrieve keys (Consumer key/secret) of application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationKeyList
            OK.
            Keys are returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_keys.retrieve_all_application_keys(
                application_id="applicationId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_all_application_keys(
            application_id, organization_id=organization_id, wso2tenant=wso2tenant, request_options=request_options
        )
        return _response.data

    async def get_key_details_of_a_given_type(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        group_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationKey:
        """
        This operation can be used to retrieve key details of an individual application specifying the key type in the URI.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        group_id : typing.Optional[str]
            Application Group Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationKey
            OK.
            Keys of given type are returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_keys.get_key_details_of_a_given_type(
                application_id="applicationId",
                key_mapping_id="keyMappingId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_key_details_of_a_given_type(
            application_id,
            key_mapping_id,
            organization_id=organization_id,
            group_id=group_id,
            request_options=request_options,
        )
        return _response.data

    async def update_grant_types_and_callback_url_of_an_application(
        self,
        application_id: str,
        key_mapping_id_: str,
        *,
        organization_id: str,
        key_mapping_id: typing.Optional[str] = OMIT,
        key_manager: typing.Optional[str] = OMIT,
        consumer_key: typing.Optional[str] = OMIT,
        consumer_secret: typing.Optional[str] = OMIT,
        supported_grant_types: typing.Optional[typing.Sequence[str]] = OMIT,
        callback_url: typing.Optional[str] = OMIT,
        key_state: typing.Optional[str] = OMIT,
        key_type: typing.Optional[ApplicationKeyKeyType] = OMIT,
        mode: typing.Optional[ApplicationKeyMode] = OMIT,
        group_id: typing.Optional[str] = OMIT,
        token: typing.Optional[ApplicationToken] = OMIT,
        additional_properties: typing.Optional[ApplicationKeyAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationKey:
        """
        This operation can be used to update grant types and callback url of an application. (Consumer Key and Consumer Secret are ignored) Upon succesfull you will retrieve the updated key details as the response.

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id_ : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        key_mapping_id : typing.Optional[str]
            Key Manager Mapping UUID

        key_manager : typing.Optional[str]
            Key Manager Name

        consumer_key : typing.Optional[str]
            Consumer key of the application

        consumer_secret : typing.Optional[str]
            Consumer secret of the application

        supported_grant_types : typing.Optional[typing.Sequence[str]]
            The grant types that are supported by the application

        callback_url : typing.Optional[str]
            Callback URL

        key_state : typing.Optional[str]
            Describes the state of the key generation.

        key_type : typing.Optional[ApplicationKeyKeyType]
            Describes to which endpoint the key belongs

        mode : typing.Optional[ApplicationKeyMode]
            Describe the which mode Application Mapped.

        group_id : typing.Optional[str]
            Application group id (if any).

        token : typing.Optional[ApplicationToken]

        additional_properties : typing.Optional[ApplicationKeyAdditionalProperties]
            additionalProperties (if any).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationKey
            Ok.
            Grant types or/and callback url is/are updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_keys.update_grant_types_and_callback_url_of_an_application(
                application_id="applicationId",
                key_mapping_id_="keyMappingId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_grant_types_and_callback_url_of_an_application(
            application_id,
            key_mapping_id_,
            organization_id=organization_id,
            key_mapping_id=key_mapping_id,
            key_manager=key_manager,
            consumer_key=consumer_key,
            consumer_secret=consumer_secret,
            supported_grant_types=supported_grant_types,
            callback_url=callback_url,
            key_state=key_state,
            key_type=key_type,
            mode=mode,
            group_id=group_id,
            token=token,
            additional_properties=additional_properties,
            request_options=request_options,
        )
        return _response.data

    async def re_generate_consumer_secret(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationKeyReGenerateResponse:
        """
        This operation can be used to re generate consumer secret for an application for the give key type

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationKeyReGenerateResponse
            OK.
            Keys are re generated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_keys.re_generate_consumer_secret(
                application_id="applicationId",
                key_mapping_id="keyMappingId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.re_generate_consumer_secret(
            application_id, key_mapping_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def clean_up_application_keys(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Clean up keys after failed key generation of an application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_mapping_id : str
            OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_keys.clean_up_application_keys(
                application_id="applicationId",
                key_mapping_id="keyMappingId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clean_up_application_keys(
            application_id,
            key_mapping_id,
            organization_id=organization_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data
