

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asset_type_response import AssetTypeResponse
from ..types.estimated_network_fee_response import EstimatedNetworkFeeResponse
from ..types.validate_address_response import ValidateAddressResponse
from .raw_client import AsyncRawBlockchainsAssetsClient, RawBlockchainsAssetsClient


class BlockchainsAssetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBlockchainsAssetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBlockchainsAssetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBlockchainsAssetsClient
        """
        return self._raw_client

    def list_all_asset_types_supported_by_fireblocks(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetTypeResponse]:
        """
        Returns all asset types supported by Fireblocks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetTypeResponse]
            A Transaction object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.blockchains_assets.list_all_asset_types_supported_by_fireblocks()
        """
        _response = self._raw_client.list_all_asset_types_supported_by_fireblocks(request_options=request_options)
        return _response.data

    def estimate_the_required_fee_for_an_asset(
        self, *, asset_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> EstimatedNetworkFeeResponse:
        """
        Gets the estimated required fee for an asset. For UTXO based assets, the response will contain the suggested fee per byte, for ETH/ETC based assets, the suggested gas price, and for XRP/XLM, the transaction fee.

        Parameters
        ----------
        asset_id : str
            The asset for which to estimate the fee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EstimatedNetworkFeeResponse
            Estimated fees response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.blockchains_assets.estimate_the_required_fee_for_an_asset(
            asset_id="assetId",
        )
        """
        _response = self._raw_client.estimate_the_required_fee_for_an_asset(
            asset_id=asset_id, request_options=request_options
        )
        return _response.data

    def validate_destination_address(
        self, asset_id: str, address: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ValidateAddressResponse:
        """
        Checks if an address is valid (for XRP, DOT, XLM, and EOS).

        Parameters
        ----------
        asset_id : str
            The asset of the address

        address : str
            The address to validate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidateAddressResponse
            An Transaction object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.blockchains_assets.validate_destination_address(
            asset_id="assetId",
            address="address",
        )
        """
        _response = self._raw_client.validate_destination_address(asset_id, address, request_options=request_options)
        return _response.data


class AsyncBlockchainsAssetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBlockchainsAssetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBlockchainsAssetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBlockchainsAssetsClient
        """
        return self._raw_client

    async def list_all_asset_types_supported_by_fireblocks(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetTypeResponse]:
        """
        Returns all asset types supported by Fireblocks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetTypeResponse]
            A Transaction object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blockchains_assets.list_all_asset_types_supported_by_fireblocks()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_asset_types_supported_by_fireblocks(request_options=request_options)
        return _response.data

    async def estimate_the_required_fee_for_an_asset(
        self, *, asset_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> EstimatedNetworkFeeResponse:
        """
        Gets the estimated required fee for an asset. For UTXO based assets, the response will contain the suggested fee per byte, for ETH/ETC based assets, the suggested gas price, and for XRP/XLM, the transaction fee.

        Parameters
        ----------
        asset_id : str
            The asset for which to estimate the fee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EstimatedNetworkFeeResponse
            Estimated fees response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blockchains_assets.estimate_the_required_fee_for_an_asset(
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.estimate_the_required_fee_for_an_asset(
            asset_id=asset_id, request_options=request_options
        )
        return _response.data

    async def validate_destination_address(
        self, asset_id: str, address: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ValidateAddressResponse:
        """
        Checks if an address is valid (for XRP, DOT, XLM, and EOS).

        Parameters
        ----------
        asset_id : str
            The asset of the address

        address : str
            The address to validate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidateAddressResponse
            An Transaction object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.blockchains_assets.validate_destination_address(
                asset_id="assetId",
                address="address",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_destination_address(
            asset_id, address, request_options=request_options
        )
        return _response.data
