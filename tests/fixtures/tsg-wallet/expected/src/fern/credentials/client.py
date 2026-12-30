

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.credentials_dto import CredentialsDto
from .raw_client import AsyncRawCredentialsClient, RawCredentialsClient
from .types.credentials_controller_get_credential_response import CredentialsControllerGetCredentialResponse


class CredentialsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCredentialsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCredentialsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCredentialsClient
        """
        return self._raw_client

    def credentials_controller_get_credentials(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CredentialsDto]:
        """
        List all credentials in this dataspace.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CredentialsDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.credentials.credentials_controller_get_credentials()
        """
        _response = self._raw_client.credentials_controller_get_credentials(request_options=request_options)
        return _response.data

    def credentials_controller_get_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialsControllerGetCredentialResponse:
        """
        Retrieve a specific Verifiable Credential issued by this wallet

        Parameters
        ----------
        credential_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialsControllerGetCredentialResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.credentials.credentials_controller_get_credential(
            credential_id="credentialId",
        )
        """
        _response = self._raw_client.credentials_controller_get_credential(
            credential_id, request_options=request_options
        )
        return _response.data


class AsyncCredentialsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCredentialsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCredentialsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCredentialsClient
        """
        return self._raw_client

    async def credentials_controller_get_credentials(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CredentialsDto]:
        """
        List all credentials in this dataspace.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CredentialsDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.credentials.credentials_controller_get_credentials()


        asyncio.run(main())
        """
        _response = await self._raw_client.credentials_controller_get_credentials(request_options=request_options)
        return _response.data

    async def credentials_controller_get_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialsControllerGetCredentialResponse:
        """
        Retrieve a specific Verifiable Credential issued by this wallet

        Parameters
        ----------
        credential_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialsControllerGetCredentialResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.credentials.credentials_controller_get_credential(
                credential_id="credentialId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.credentials_controller_get_credential(
            credential_id, request_options=request_options
        )
        return _response.data
