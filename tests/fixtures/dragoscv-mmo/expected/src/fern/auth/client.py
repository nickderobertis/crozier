

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAuthClient, RawAuthClient


class AuthClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthClient
        """
        return self._raw_client

    def callback(
        self,
        *,
        state: str,
        token: typing.Optional[str] = None,
        device_id: typing.Optional[str] = None,
        user_name: typing.Optional[str] = None,
        user_email: typing.Optional[str] = None,
        user_image: typing.Optional[str] = None,
        web_app_url: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Stores the device token and user identity, then renders an HTML page. Responses are HTML, not JSON.

        Parameters
        ----------
        state : str

        token : typing.Optional[str]

        device_id : typing.Optional[str]

        user_name : typing.Optional[str]

        user_email : typing.Optional[str]

        user_image : typing.Optional[str]

        web_app_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Connected page

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.auth.callback(
            state="state",
        )
        """
        _response = self._raw_client.callback(
            state=state,
            token=token,
            device_id=device_id,
            user_name=user_name,
            user_email=user_email,
            user_image=user_image,
            web_app_url=web_app_url,
            request_options=request_options,
        )
        return _response.data


class AsyncAuthClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthClient
        """
        return self._raw_client

    async def callback(
        self,
        *,
        state: str,
        token: typing.Optional[str] = None,
        device_id: typing.Optional[str] = None,
        user_name: typing.Optional[str] = None,
        user_email: typing.Optional[str] = None,
        user_image: typing.Optional[str] = None,
        web_app_url: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Stores the device token and user identity, then renders an HTML page. Responses are HTML, not JSON.

        Parameters
        ----------
        state : str

        token : typing.Optional[str]

        device_id : typing.Optional[str]

        user_name : typing.Optional[str]

        user_email : typing.Optional[str]

        user_image : typing.Optional[str]

        web_app_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Connected page

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.auth.callback(
                state="state",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.callback(
            state=state,
            token=token,
            device_id=device_id,
            user_name=user_name,
            user_email=user_email,
            user_image=user_image,
            web_app_url=web_app_url,
            request_options=request_options,
        )
        return _response.data
