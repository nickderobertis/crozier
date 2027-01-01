

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_key import ApiKey
from .raw_client import AsyncRawApiKeysClient, RawApiKeysClient
from .types.api_key_generate_request_additional_properties import ApiKeyGenerateRequestAdditionalProperties
from .types.post_applications_application_id_api_keys_key_type_generate_request_key_type import (
    PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType,
)
from .types.post_applications_application_id_api_keys_key_type_revoke_request_key_type import (
    PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType,
)


OMIT = typing.cast(typing.Any, ...)


class ApiKeysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApiKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApiKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApiKeysClient
        """
        return self._raw_client

    def generate_api_key(
        self,
        application_id: str,
        key_type: PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        validity_period: typing.Optional[int] = OMIT,
        additional_properties: typing.Optional[ApiKeyGenerateRequestAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKey:
        """
        Generate a self contained API Key for the application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_type : PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType
            **Application Key Type** standing for the type of the keys (i.e. Production or Sandbox).

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        validity_period : typing.Optional[int]
            Token validity period

        additional_properties : typing.Optional[ApiKeyGenerateRequestAdditionalProperties]
            Additional parameters if Authorization server needs any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKey
            OK.
            apikey generated.

        Examples
        --------
        from fern.api_keys import (
            PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.api_keys.generate_api_key(
            application_id="applicationId",
            key_type=PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType.PRODUCTION,
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.generate_api_key(
            application_id,
            key_type,
            organization_id=organization_id,
            if_match=if_match,
            validity_period=validity_period,
            additional_properties=additional_properties,
            request_options=request_options,
        )
        return _response.data

    def revoke_api_key(
        self,
        application_id: str,
        key_type: PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        apikey: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Revoke a self contained API Key for the application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_type : PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType
            **Application Key Type** standing for the type of the keys (i.e. Production or Sandbox).

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        apikey : typing.Optional[str]
            API Key to revoke

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.api_keys import (
            PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.api_keys.revoke_api_key(
            application_id="applicationId",
            key_type=PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType.PRODUCTION,
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.revoke_api_key(
            application_id,
            key_type,
            organization_id=organization_id,
            if_match=if_match,
            apikey=apikey,
            request_options=request_options,
        )
        return _response.data


class AsyncApiKeysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApiKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApiKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApiKeysClient
        """
        return self._raw_client

    async def generate_api_key(
        self,
        application_id: str,
        key_type: PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        validity_period: typing.Optional[int] = OMIT,
        additional_properties: typing.Optional[ApiKeyGenerateRequestAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKey:
        """
        Generate a self contained API Key for the application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_type : PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType
            **Application Key Type** standing for the type of the keys (i.e. Production or Sandbox).

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        validity_period : typing.Optional[int]
            Token validity period

        additional_properties : typing.Optional[ApiKeyGenerateRequestAdditionalProperties]
            Additional parameters if Authorization server needs any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKey
            OK.
            apikey generated.

        Examples
        --------
        import asyncio

        from fern.api_keys import (
            PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_keys.generate_api_key(
                application_id="applicationId",
                key_type=PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType.PRODUCTION,
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_api_key(
            application_id,
            key_type,
            organization_id=organization_id,
            if_match=if_match,
            validity_period=validity_period,
            additional_properties=additional_properties,
            request_options=request_options,
        )
        return _response.data

    async def revoke_api_key(
        self,
        application_id: str,
        key_type: PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        apikey: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Revoke a self contained API Key for the application

        Parameters
        ----------
        application_id : str
            Application Identifier consisting of the UUID of the Application.

        key_type : PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType
            **Application Key Type** standing for the type of the keys (i.e. Production or Sandbox).

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        apikey : typing.Optional[str]
            API Key to revoke

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.api_keys import (
            PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_keys.revoke_api_key(
                application_id="applicationId",
                key_type=PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType.PRODUCTION,
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_api_key(
            application_id,
            key_type,
            organization_id=organization_id,
            if_match=if_match,
            apikey=apikey,
            request_options=request_options,
        )
        return _response.data
