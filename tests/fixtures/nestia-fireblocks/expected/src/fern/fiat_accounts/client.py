

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.fiat_account import FiatAccount
from .raw_client import AsyncRawFiatAccountsClient, RawFiatAccountsClient


OMIT = typing.cast(typing.Any, ...)


class FiatAccountsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFiatAccountsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFiatAccountsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFiatAccountsClient
        """
        return self._raw_client

    def list_fiat_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FiatAccount]:
        """
        Returns all fiat accounts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FiatAccount]
            A fiat account object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.fiat_accounts.list_fiat_accounts()
        """
        _response = self._raw_client.list_fiat_accounts(request_options=request_options)
        return _response.data

    def find_a_specific_fiat_account(
        self, account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FiatAccount:
        """
        Returns a fiat account by ID.

        Parameters
        ----------
        account_id : str
            The ID of the fiat account to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FiatAccount
            A fiat account object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.fiat_accounts.find_a_specific_fiat_account(
            account_id="accountId",
        )
        """
        _response = self._raw_client.find_a_specific_fiat_account(account_id, request_options=request_options)
        return _response.data

    def redeem_funds_to_dda(
        self,
        account_id: str,
        *,
        amount: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Redeems funds to the linked DDA.

        Parameters
        ----------
        account_id : str
            The ID of the fiat account to use

        amount : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.fiat_accounts.redeem_funds_to_dda(
            account_id="accountId",
        )
        """
        _response = self._raw_client.redeem_funds_to_dda(account_id, amount=amount, request_options=request_options)
        return _response.data

    def deposit_funds_from_dda(
        self,
        account_id: str,
        *,
        amount: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deposits funds from the linked DDA.

        Parameters
        ----------
        account_id : str
            The ID of the fiat account to use

        amount : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.fiat_accounts.deposit_funds_from_dda(
            account_id="accountId",
        )
        """
        _response = self._raw_client.deposit_funds_from_dda(account_id, amount=amount, request_options=request_options)
        return _response.data


class AsyncFiatAccountsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFiatAccountsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFiatAccountsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFiatAccountsClient
        """
        return self._raw_client

    async def list_fiat_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FiatAccount]:
        """
        Returns all fiat accounts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FiatAccount]
            A fiat account object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.fiat_accounts.list_fiat_accounts()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_fiat_accounts(request_options=request_options)
        return _response.data

    async def find_a_specific_fiat_account(
        self, account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FiatAccount:
        """
        Returns a fiat account by ID.

        Parameters
        ----------
        account_id : str
            The ID of the fiat account to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FiatAccount
            A fiat account object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.fiat_accounts.find_a_specific_fiat_account(
                account_id="accountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_a_specific_fiat_account(account_id, request_options=request_options)
        return _response.data

    async def redeem_funds_to_dda(
        self,
        account_id: str,
        *,
        amount: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Redeems funds to the linked DDA.

        Parameters
        ----------
        account_id : str
            The ID of the fiat account to use

        amount : typing.Optional[float]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.fiat_accounts.redeem_funds_to_dda(
                account_id="accountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.redeem_funds_to_dda(
            account_id, amount=amount, request_options=request_options
        )
        return _response.data

    async def deposit_funds_from_dda(
        self,
        account_id: str,
        *,
        amount: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deposits funds from the linked DDA.

        Parameters
        ----------
        account_id : str
            The ID of the fiat account to use

        amount : typing.Optional[float]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.fiat_accounts.deposit_funds_from_dda(
                account_id="accountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deposit_funds_from_dda(
            account_id, amount=amount, request_options=request_options
        )
        return _response.data
