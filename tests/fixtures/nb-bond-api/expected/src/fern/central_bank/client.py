

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.address import Address
from ..types.allowlist_entry import AllowlistEntry
from ..types.big_int_string import BigIntString
from ..types.central_bank import CentralBank
from ..types.transaction_ref import TransactionRef
from .raw_client import AsyncRawCentralBankClient, RawCentralBankClient


OMIT = typing.cast(typing.Any, ...)


class CentralBankClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCentralBankClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCentralBankClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCentralBankClient
        """
        return self._raw_client

    def get_central_bank(self, *, request_options: typing.Optional[RequestOptions] = None) -> CentralBank:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CentralBank
            Central Bank summary

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.central_bank.get_central_bank()
        """
        _response = self._raw_client.get_central_bank(request_options=request_options)
        return _response.data

    def list_wnok_allowlist(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AllowlistEntry]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AllowlistEntry]
            Allowlist entries

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.central_bank.list_wnok_allowlist()
        """
        _response = self._raw_client.list_wnok_allowlist(request_options=request_options)
        return _response.data

    def add_to_wnok_allowlist(
        self, address: Address, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionRef
            Transaction reference for the on-chain add

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.central_bank.add_to_wnok_allowlist(
            address="0x1234567890abcdef1234567890abcdef12345678",
        )
        """
        _response = self._raw_client.add_to_wnok_allowlist(address, request_options=request_options)
        return _response.data

    def remove_from_wnok_allowlist(
        self, address: Address, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionRef
            Transaction reference for the on-chain remove

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.central_bank.remove_from_wnok_allowlist(
            address="0x1234567890abcdef1234567890abcdef12345678",
        )
        """
        _response = self._raw_client.remove_from_wnok_allowlist(address, request_options=request_options)
        return _response.data

    def mint_wnok(
        self, *, address: Address, amount: BigIntString, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address
            Target address (must be on the WNOK allowlist)

        amount : BigIntString
            Amount in 1-NOK units (uint256)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionRef
            Transaction reference for the mint

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.central_bank.mint_wnok(
            address="0x1234567890abcdef1234567890abcdef12345678",
            amount="1000000000000000000",
        )
        """
        _response = self._raw_client.mint_wnok(address=address, amount=amount, request_options=request_options)
        return _response.data

    def burn_wnok(
        self, *, address: Address, amount: BigIntString, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address
            Target address (must be on the WNOK allowlist)

        amount : BigIntString
            Amount in 1-NOK units (uint256)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionRef
            Transaction reference for the burn

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.central_bank.burn_wnok(
            address="0x1234567890abcdef1234567890abcdef12345678",
            amount="1000000000000000000",
        )
        """
        _response = self._raw_client.burn_wnok(address=address, amount=amount, request_options=request_options)
        return _response.data

    def transfer_wnok(
        self, *, to: Address, amount: BigIntString, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        to : Address

        amount : BigIntString

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionRef
            Transaction reference for the transfer

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.central_bank.transfer_wnok(
            to="0x1234567890abcdef1234567890abcdef12345678",
            amount="1000000000000000000",
        )
        """
        _response = self._raw_client.transfer_wnok(to=to, amount=amount, request_options=request_options)
        return _response.data


class AsyncCentralBankClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCentralBankClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCentralBankClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCentralBankClient
        """
        return self._raw_client

    async def get_central_bank(self, *, request_options: typing.Optional[RequestOptions] = None) -> CentralBank:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CentralBank
            Central Bank summary

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.central_bank.get_central_bank()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_central_bank(request_options=request_options)
        return _response.data

    async def list_wnok_allowlist(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AllowlistEntry]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AllowlistEntry]
            Allowlist entries

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.central_bank.list_wnok_allowlist()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_wnok_allowlist(request_options=request_options)
        return _response.data

    async def add_to_wnok_allowlist(
        self, address: Address, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionRef
            Transaction reference for the on-chain add

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.central_bank.add_to_wnok_allowlist(
                address="0x1234567890abcdef1234567890abcdef12345678",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_to_wnok_allowlist(address, request_options=request_options)
        return _response.data

    async def remove_from_wnok_allowlist(
        self, address: Address, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionRef
            Transaction reference for the on-chain remove

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.central_bank.remove_from_wnok_allowlist(
                address="0x1234567890abcdef1234567890abcdef12345678",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_from_wnok_allowlist(address, request_options=request_options)
        return _response.data

    async def mint_wnok(
        self, *, address: Address, amount: BigIntString, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address
            Target address (must be on the WNOK allowlist)

        amount : BigIntString
            Amount in 1-NOK units (uint256)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionRef
            Transaction reference for the mint

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.central_bank.mint_wnok(
                address="0x1234567890abcdef1234567890abcdef12345678",
                amount="1000000000000000000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.mint_wnok(address=address, amount=amount, request_options=request_options)
        return _response.data

    async def burn_wnok(
        self, *, address: Address, amount: BigIntString, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address
            Target address (must be on the WNOK allowlist)

        amount : BigIntString
            Amount in 1-NOK units (uint256)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionRef
            Transaction reference for the burn

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.central_bank.burn_wnok(
                address="0x1234567890abcdef1234567890abcdef12345678",
                amount="1000000000000000000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.burn_wnok(address=address, amount=amount, request_options=request_options)
        return _response.data

    async def transfer_wnok(
        self, *, to: Address, amount: BigIntString, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        to : Address

        amount : BigIntString

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TransactionRef
            Transaction reference for the transfer

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.central_bank.transfer_wnok(
                to="0x1234567890abcdef1234567890abcdef12345678",
                amount="1000000000000000000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.transfer_wnok(to=to, amount=amount, request_options=request_options)
        return _response.data
