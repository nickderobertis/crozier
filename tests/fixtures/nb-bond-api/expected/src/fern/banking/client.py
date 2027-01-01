

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.address import Address
from ..types.bank_info import BankInfo
from ..types.big_int_string import BigIntString
from ..types.tbd_token import TbdToken
from ..types.transaction_ref import TransactionRef
from .raw_client import AsyncRawBankingClient, RawBankingClient


OMIT = typing.cast(typing.Any, ...)


class BankingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBankingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBankingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBankingClient
        """
        return self._raw_client

    def list_banks(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[BankInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BankInfo]
            Banks (configured + created)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.banking.list_banks()
        """
        _response = self._raw_client.list_banks(request_options=request_options)
        return _response.data

    def create_bank(
        self,
        *,
        name: str,
        private_key: typing.Optional[str] = OMIT,
        enable_wnok_settlement: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BankInfo:
        """
        Parameters
        ----------
        name : str
            Human-readable bank label. Also derives the GlobalRegistry key ("TBD <name>") and the token symbol.

        private_key : typing.Optional[str]
            Optional import of an existing 32-byte hex key. Generated if omitted.

        enable_wnok_settlement : typing.Optional[bool]
            Add the bank address to the WNOK allowlist so it can hold the WNOK reserve and settle cross-bank. Default true.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BankInfo
            Newly created bank

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.banking.create_bank(
            name="name",
        )
        """
        _response = self._raw_client.create_bank(
            name=name,
            private_key=private_key,
            enable_wnok_settlement=enable_wnok_settlement,
            request_options=request_options,
        )
        return _response.data

    def list_tbd(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[TbdToken]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TbdToken]
            TBD tokens

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.banking.list_tbd()
        """
        _response = self._raw_client.list_tbd(request_options=request_options)
        return _response.data

    def get_tbd(self, address: Address, *, request_options: typing.Optional[RequestOptions] = None) -> TbdToken:
        """
        Parameters
        ----------
        address : Address

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbdToken
            TBD token

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.banking.get_tbd(
            address="0x1234567890abcdef1234567890abcdef12345678",
        )
        """
        _response = self._raw_client.get_tbd(address, request_options=request_options)
        return _response.data

    def add_to_tbd_allowlist(
        self, address: Address, holder: Address, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address

        holder : Address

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
        client.banking.add_to_tbd_allowlist(
            address="0x1234567890abcdef1234567890abcdef12345678",
            holder="0x1234567890abcdef1234567890abcdef12345678",
        )
        """
        _response = self._raw_client.add_to_tbd_allowlist(address, holder, request_options=request_options)
        return _response.data

    def remove_from_tbd_allowlist(
        self, address: Address, holder: Address, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address

        holder : Address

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
        client.banking.remove_from_tbd_allowlist(
            address="0x1234567890abcdef1234567890abcdef12345678",
            holder="0x1234567890abcdef1234567890abcdef12345678",
        )
        """
        _response = self._raw_client.remove_from_tbd_allowlist(address, holder, request_options=request_options)
        return _response.data

    def mint_tbd(
        self,
        address_: Address,
        *,
        address: Address,
        amount: BigIntString,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address_ : Address

        address : Address
            Target address (must be on the TBD allowlist)

        amount : BigIntString
            Amount in whole TBD units (decimals = 0)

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
        client.banking.mint_tbd(
            address_="0x1234567890abcdef1234567890abcdef12345678",
            address="0x1234567890abcdef1234567890abcdef12345678",
            amount="1000000000000000000",
        )
        """
        _response = self._raw_client.mint_tbd(address_, address=address, amount=amount, request_options=request_options)
        return _response.data

    def burn_tbd(
        self,
        address_: Address,
        *,
        address: Address,
        amount: BigIntString,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address_ : Address

        address : Address
            Target address (must be on the TBD allowlist)

        amount : BigIntString
            Amount in whole TBD units (decimals = 0)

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
        client.banking.burn_tbd(
            address_="0x1234567890abcdef1234567890abcdef12345678",
            address="0x1234567890abcdef1234567890abcdef12345678",
            amount="1000000000000000000",
        )
        """
        _response = self._raw_client.burn_tbd(address_, address=address, amount=amount, request_options=request_options)
        return _response.data

    def transfer_tbd(
        self,
        address: Address,
        *,
        to: Address,
        amount: BigIntString,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address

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
        client.banking.transfer_tbd(
            address="0x1234567890abcdef1234567890abcdef12345678",
            to="0x1234567890abcdef1234567890abcdef12345678",
            amount="1000000000000000000",
        )
        """
        _response = self._raw_client.transfer_tbd(address, to=to, amount=amount, request_options=request_options)
        return _response.data


class AsyncBankingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBankingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBankingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBankingClient
        """
        return self._raw_client

    async def list_banks(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[BankInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BankInfo]
            Banks (configured + created)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.banking.list_banks()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_banks(request_options=request_options)
        return _response.data

    async def create_bank(
        self,
        *,
        name: str,
        private_key: typing.Optional[str] = OMIT,
        enable_wnok_settlement: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BankInfo:
        """
        Parameters
        ----------
        name : str
            Human-readable bank label. Also derives the GlobalRegistry key ("TBD <name>") and the token symbol.

        private_key : typing.Optional[str]
            Optional import of an existing 32-byte hex key. Generated if omitted.

        enable_wnok_settlement : typing.Optional[bool]
            Add the bank address to the WNOK allowlist so it can hold the WNOK reserve and settle cross-bank. Default true.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BankInfo
            Newly created bank

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.banking.create_bank(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_bank(
            name=name,
            private_key=private_key,
            enable_wnok_settlement=enable_wnok_settlement,
            request_options=request_options,
        )
        return _response.data

    async def list_tbd(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[TbdToken]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TbdToken]
            TBD tokens

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.banking.list_tbd()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tbd(request_options=request_options)
        return _response.data

    async def get_tbd(self, address: Address, *, request_options: typing.Optional[RequestOptions] = None) -> TbdToken:
        """
        Parameters
        ----------
        address : Address

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TbdToken
            TBD token

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.banking.get_tbd(
                address="0x1234567890abcdef1234567890abcdef12345678",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tbd(address, request_options=request_options)
        return _response.data

    async def add_to_tbd_allowlist(
        self, address: Address, holder: Address, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address

        holder : Address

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
            await client.banking.add_to_tbd_allowlist(
                address="0x1234567890abcdef1234567890abcdef12345678",
                holder="0x1234567890abcdef1234567890abcdef12345678",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_to_tbd_allowlist(address, holder, request_options=request_options)
        return _response.data

    async def remove_from_tbd_allowlist(
        self, address: Address, holder: Address, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address

        holder : Address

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
            await client.banking.remove_from_tbd_allowlist(
                address="0x1234567890abcdef1234567890abcdef12345678",
                holder="0x1234567890abcdef1234567890abcdef12345678",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_from_tbd_allowlist(address, holder, request_options=request_options)
        return _response.data

    async def mint_tbd(
        self,
        address_: Address,
        *,
        address: Address,
        amount: BigIntString,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address_ : Address

        address : Address
            Target address (must be on the TBD allowlist)

        amount : BigIntString
            Amount in whole TBD units (decimals = 0)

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
            await client.banking.mint_tbd(
                address_="0x1234567890abcdef1234567890abcdef12345678",
                address="0x1234567890abcdef1234567890abcdef12345678",
                amount="1000000000000000000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.mint_tbd(
            address_, address=address, amount=amount, request_options=request_options
        )
        return _response.data

    async def burn_tbd(
        self,
        address_: Address,
        *,
        address: Address,
        amount: BigIntString,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address_ : Address

        address : Address
            Target address (must be on the TBD allowlist)

        amount : BigIntString
            Amount in whole TBD units (decimals = 0)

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
            await client.banking.burn_tbd(
                address_="0x1234567890abcdef1234567890abcdef12345678",
                address="0x1234567890abcdef1234567890abcdef12345678",
                amount="1000000000000000000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.burn_tbd(
            address_, address=address, amount=amount, request_options=request_options
        )
        return _response.data

    async def transfer_tbd(
        self,
        address: Address,
        *,
        to: Address,
        amount: BigIntString,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TransactionRef:
        """
        Parameters
        ----------
        address : Address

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
            await client.banking.transfer_tbd(
                address="0x1234567890abcdef1234567890abcdef12345678",
                to="0x1234567890abcdef1234567890abcdef12345678",
                amount="1000000000000000000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.transfer_tbd(address, to=to, amount=amount, request_options=request_options)
        return _response.data
