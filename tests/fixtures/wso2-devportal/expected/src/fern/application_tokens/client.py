

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.application_token import ApplicationToken
from ..types.application_token_generate_request_additional_properties import (
    ApplicationTokenGenerateRequestAdditionalProperties,
)
from ..types.application_token_generate_request_grant_type import ApplicationTokenGenerateRequestGrantType
from .raw_client import AsyncRawApplicationTokensClient, RawApplicationTokensClient


OMIT = typing.cast(typing.Any, ...)


class ApplicationTokensClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApplicationTokensClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApplicationTokensClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApplicationTokensClient
        """
        return self._raw_client

    def generate_application_token(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        consumer_secret: typing.Optional[str] = OMIT,
        validity_period: typing.Optional[int] = OMIT,
        scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        revoke_token: typing.Optional[str] = OMIT,
        grant_type: typing.Optional[ApplicationTokenGenerateRequestGrantType] = OMIT,
        additional_properties: typing.Optional[ApplicationTokenGenerateRequestAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationToken:
        """
        Generate an access token for application by client_credentials grant type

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

        consumer_secret : typing.Optional[str]
            Consumer secret of the application

        validity_period : typing.Optional[int]
            Token validity period

        scopes : typing.Optional[typing.Sequence[str]]
            Allowed scopes (space seperated) for the access token

        revoke_token : typing.Optional[str]
            Token to be revoked, if any

        grant_type : typing.Optional[ApplicationTokenGenerateRequestGrantType]

        additional_properties : typing.Optional[ApplicationTokenGenerateRequestAdditionalProperties]
            Additional parameters if Authorization server needs any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationToken
            OK.
            Token is generated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_tokens.generate_application_token(
            application_id="applicationId",
            key_mapping_id="keyMappingId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.generate_application_token(
            application_id,
            key_mapping_id,
            organization_id=organization_id,
            if_match=if_match,
            consumer_secret=consumer_secret,
            validity_period=validity_period,
            scopes=scopes,
            revoke_token=revoke_token,
            grant_type=grant_type,
            additional_properties=additional_properties,
            request_options=request_options,
        )
        return _response.data


class AsyncApplicationTokensClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApplicationTokensClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApplicationTokensClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApplicationTokensClient
        """
        return self._raw_client

    async def generate_application_token(
        self,
        application_id: str,
        key_mapping_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        consumer_secret: typing.Optional[str] = OMIT,
        validity_period: typing.Optional[int] = OMIT,
        scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        revoke_token: typing.Optional[str] = OMIT,
        grant_type: typing.Optional[ApplicationTokenGenerateRequestGrantType] = OMIT,
        additional_properties: typing.Optional[ApplicationTokenGenerateRequestAdditionalProperties] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationToken:
        """
        Generate an access token for application by client_credentials grant type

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

        consumer_secret : typing.Optional[str]
            Consumer secret of the application

        validity_period : typing.Optional[int]
            Token validity period

        scopes : typing.Optional[typing.Sequence[str]]
            Allowed scopes (space seperated) for the access token

        revoke_token : typing.Optional[str]
            Token to be revoked, if any

        grant_type : typing.Optional[ApplicationTokenGenerateRequestGrantType]

        additional_properties : typing.Optional[ApplicationTokenGenerateRequestAdditionalProperties]
            Additional parameters if Authorization server needs any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationToken
            OK.
            Token is generated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_tokens.generate_application_token(
                application_id="applicationId",
                key_mapping_id="keyMappingId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_application_token(
            application_id,
            key_mapping_id,
            organization_id=organization_id,
            if_match=if_match,
            consumer_secret=consumer_secret,
            validity_period=validity_period,
            scopes=scopes,
            revoke_token=revoke_token,
            grant_type=grant_type,
            additional_properties=additional_properties,
            request_options=request_options,
        )
        return _response.data
