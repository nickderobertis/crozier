

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.sign_up import SignUp
from .raw_client import AsyncRawSignUpsClient, RawSignUpsClient


OMIT = typing.cast(typing.Any, ...)


class SignUpsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSignUpsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSignUpsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSignUpsClient
        """
        return self._raw_client

    def signups_update_sign_up_by_id(
        self,
        id: str,
        *,
        custom_action: typing.Optional[bool] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignUp:
        """
        Update the sign-up with the given ID

        Parameters
        ----------
        id : str
            The ID of the sign-up to update

        custom_action : typing.Optional[bool]
            Specifies whether a custom action has run for this sign-up attempt.
            This is important when your instance has been configured to require a custom action to run before converting a sign-up into a user.
            After executing any external business logic you deem necessary, you can mark the sign-up as ready-to-convert by setting `custom_action` to `true`.

        external_id : typing.Optional[str]
            The ID of the guest attempting to sign up as used in your external systems or your previous authentication solution.
            This will be copied to the resulting user when the sign-up is completed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignUp
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sign_ups.signups_update_sign_up_by_id(
            id="id",
        )
        """
        _response = self._raw_client.signups_update_sign_up_by_id(
            id, custom_action=custom_action, external_id=external_id, request_options=request_options
        )
        return _response.data


class AsyncSignUpsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSignUpsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSignUpsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSignUpsClient
        """
        return self._raw_client

    async def signups_update_sign_up_by_id(
        self,
        id: str,
        *,
        custom_action: typing.Optional[bool] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SignUp:
        """
        Update the sign-up with the given ID

        Parameters
        ----------
        id : str
            The ID of the sign-up to update

        custom_action : typing.Optional[bool]
            Specifies whether a custom action has run for this sign-up attempt.
            This is important when your instance has been configured to require a custom action to run before converting a sign-up into a user.
            After executing any external business logic you deem necessary, you can mark the sign-up as ready-to-convert by setting `custom_action` to `true`.

        external_id : typing.Optional[str]
            The ID of the guest attempting to sign up as used in your external systems or your previous authentication solution.
            This will be copied to the resulting user when the sign-up is completed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignUp
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sign_ups.signups_update_sign_up_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.signups_update_sign_up_by_id(
            id, custom_action=custom_action, external_id=external_id, request_options=request_options
        )
        return _response.data
