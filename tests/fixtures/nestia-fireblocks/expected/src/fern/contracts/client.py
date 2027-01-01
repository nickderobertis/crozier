

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.external_wallet_asset import ExternalWalletAsset
from ..types.unmanaged_wallet import UnmanagedWallet
from .raw_client import AsyncRawContractsClient, RawContractsClient


OMIT = typing.cast(typing.Any, ...)


class ContractsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawContractsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawContractsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawContractsClient
        """
        return self._raw_client

    def list_contracts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UnmanagedWallet]:
        """
        Gets a list of contracts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UnmanagedWallet]
            A list of contracts

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.contracts.list_contracts()
        """
        _response = self._raw_client.list_contracts(request_options=request_options)
        return _response.data

    def create_a_contract(
        self, *, name: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> UnmanagedWallet:
        """
        Creates a new contract.

        Parameters
        ----------
        name : typing.Optional[str]
            the contract's display name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnmanagedWallet
            A Wallet object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.contracts.create_a_contract()
        """
        _response = self._raw_client.create_a_contract(name=name, request_options=request_options)
        return _response.data

    def find_a_specific_contract(
        self, contract_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UnmanagedWallet:
        """
        Returns a contract by ID.

        Parameters
        ----------
        contract_id : str
            The ID of the contract to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnmanagedWallet
            A Wallet object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.contracts.find_a_specific_contract(
            contract_id="contractId",
        )
        """
        _response = self._raw_client.find_a_specific_contract(contract_id, request_options=request_options)
        return _response.data

    def delete_a_contract(self, contract_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a contract by ID.

        Parameters
        ----------
        contract_id : str
            The ID of the contract to delete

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
        client.contracts.delete_a_contract(
            contract_id="contractId",
        )
        """
        _response = self._raw_client.delete_a_contract(contract_id, request_options=request_options)
        return _response.data

    def find_a_contract_asset(
        self, contract_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExternalWalletAsset:
        """
        Returns a contract asset by ID.

        Parameters
        ----------
        contract_id : str
            The ID of the contract

        asset_id : str
            The ID of the asset to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExternalWalletAsset
            A Wallet Asset object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.contracts.find_a_contract_asset(
            contract_id="contractId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.find_a_contract_asset(contract_id, asset_id, request_options=request_options)
        return _response.data

    def add_an_asset_to_a_contract(
        self,
        contract_id: str,
        asset_id: str,
        *,
        address: str,
        tag: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExternalWalletAsset:
        """
        Adds an asset to an existing contract.

        Parameters
        ----------
        contract_id : str
            The ID of the contract

        asset_id : str
            The ID of the asset to add

        address : str
            The contract's address (or xpub) of the wallet

        tag : typing.Optional[str]
            The destination tag, for XRP wallets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExternalWalletAsset
            A Wallet Asset object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.contracts.add_an_asset_to_a_contract(
            contract_id="contractId",
            asset_id="assetId",
            address="address",
        )
        """
        _response = self._raw_client.add_an_asset_to_a_contract(
            contract_id, asset_id, address=address, tag=tag, request_options=request_options
        )
        return _response.data

    def delete_a_contract_asset(
        self, contract_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a contract asset by ID.

        Parameters
        ----------
        contract_id : str
            The ID of the contract

        asset_id : str
            The ID of the asset to delete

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
        client.contracts.delete_a_contract_asset(
            contract_id="contractId",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.delete_a_contract_asset(contract_id, asset_id, request_options=request_options)
        return _response.data


class AsyncContractsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawContractsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawContractsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawContractsClient
        """
        return self._raw_client

    async def list_contracts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UnmanagedWallet]:
        """
        Gets a list of contracts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UnmanagedWallet]
            A list of contracts

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.contracts.list_contracts()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_contracts(request_options=request_options)
        return _response.data

    async def create_a_contract(
        self, *, name: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> UnmanagedWallet:
        """
        Creates a new contract.

        Parameters
        ----------
        name : typing.Optional[str]
            the contract's display name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnmanagedWallet
            A Wallet object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.contracts.create_a_contract()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_contract(name=name, request_options=request_options)
        return _response.data

    async def find_a_specific_contract(
        self, contract_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UnmanagedWallet:
        """
        Returns a contract by ID.

        Parameters
        ----------
        contract_id : str
            The ID of the contract to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnmanagedWallet
            A Wallet object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.contracts.find_a_specific_contract(
                contract_id="contractId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_a_specific_contract(contract_id, request_options=request_options)
        return _response.data

    async def delete_a_contract(
        self, contract_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a contract by ID.

        Parameters
        ----------
        contract_id : str
            The ID of the contract to delete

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
            await client.contracts.delete_a_contract(
                contract_id="contractId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_contract(contract_id, request_options=request_options)
        return _response.data

    async def find_a_contract_asset(
        self, contract_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExternalWalletAsset:
        """
        Returns a contract asset by ID.

        Parameters
        ----------
        contract_id : str
            The ID of the contract

        asset_id : str
            The ID of the asset to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExternalWalletAsset
            A Wallet Asset object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.contracts.find_a_contract_asset(
                contract_id="contractId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_a_contract_asset(contract_id, asset_id, request_options=request_options)
        return _response.data

    async def add_an_asset_to_a_contract(
        self,
        contract_id: str,
        asset_id: str,
        *,
        address: str,
        tag: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExternalWalletAsset:
        """
        Adds an asset to an existing contract.

        Parameters
        ----------
        contract_id : str
            The ID of the contract

        asset_id : str
            The ID of the asset to add

        address : str
            The contract's address (or xpub) of the wallet

        tag : typing.Optional[str]
            The destination tag, for XRP wallets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExternalWalletAsset
            A Wallet Asset object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.contracts.add_an_asset_to_a_contract(
                contract_id="contractId",
                asset_id="assetId",
                address="address",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_an_asset_to_a_contract(
            contract_id, asset_id, address=address, tag=tag, request_options=request_options
        )
        return _response.data

    async def delete_a_contract_asset(
        self, contract_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a contract asset by ID.

        Parameters
        ----------
        contract_id : str
            The ID of the contract

        asset_id : str
            The ID of the asset to delete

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
            await client.contracts.delete_a_contract_asset(
                contract_id="contractId",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_contract_asset(
            contract_id, asset_id, request_options=request_options
        )
        return _response.data
