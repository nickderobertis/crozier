

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_key_response import ApiKeyResponse
from .raw_client import AsyncRawLoginClient, RawLoginClient


OMIT = typing.cast(typing.Any, ...)


class LoginClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLoginClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLoginClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLoginClient
        """
        return self._raw_client

    def post(
        self, *, password: str, user: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiKeyResponse:
        """
        For security reasons, most endpoints require an API key for authorization.

        **Such keys are reusable, and can not be deleted by the user (without resetting the device completely), so they should be treated as passwords!
        Currently the device only supports up to 10 API keys.
        If an 11th API key is requested, the first one is revoked and deleted!**

        To create an API key the proof of possession (PoP) is required, which can be found on the ELTAKO code of the device.
        For identification, a username must also be submitted, but currently the only valid user is `admin`.

        After a successful login, it returns the `apiKey` a Json web token [RFC7519](https://datatracker.ietf.org/doc/html/rfc7519) that MUST be added to the Authentication Header of each request to authenticate the requesting user (`Authorization` as the key and the `apiKey` as the value).

        Parameters
        ----------
        password : str
            Proof of possession (PoP)

        user : str
            Username (use `admin`)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.login.post(
            password="proof_of_possession",
            user="admin",
        )
        """
        _response = self._raw_client.post(password=password, user=user, request_options=request_options)
        return _response.data


class AsyncLoginClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLoginClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLoginClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLoginClient
        """
        return self._raw_client

    async def post(
        self, *, password: str, user: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiKeyResponse:
        """
        For security reasons, most endpoints require an API key for authorization.

        **Such keys are reusable, and can not be deleted by the user (without resetting the device completely), so they should be treated as passwords!
        Currently the device only supports up to 10 API keys.
        If an 11th API key is requested, the first one is revoked and deleted!**

        To create an API key the proof of possession (PoP) is required, which can be found on the ELTAKO code of the device.
        For identification, a username must also be submitted, but currently the only valid user is `admin`.

        After a successful login, it returns the `apiKey` a Json web token [RFC7519](https://datatracker.ietf.org/doc/html/rfc7519) that MUST be added to the Authentication Header of each request to authenticate the requesting user (`Authorization` as the key and the `apiKey` as the value).

        Parameters
        ----------
        password : str
            Proof of possession (PoP)

        user : str
            Username (use `admin`)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.login.post(
                password="proof_of_possession",
                user="admin",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post(password=password, user=user, request_options=request_options)
        return _response.data
