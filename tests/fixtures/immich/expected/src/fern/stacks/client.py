

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.stack_response_dto import StackResponseDto
from .raw_client import AsyncRawStacksClient, RawStacksClient


OMIT = typing.cast(typing.Any, ...)


class StacksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStacksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStacksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStacksClient
        """
        return self._raw_client

    def search_stacks(
        self, *, primary_asset_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[StackResponseDto]:
        """
        Retrieve a list of stacks.

        Parameters
        ----------
        primary_asset_id : typing.Optional[str]
            Filter by primary asset ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[StackResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.stacks.search_stacks()
        """
        _response = self._raw_client.search_stacks(primary_asset_id=primary_asset_id, request_options=request_options)
        return _response.data

    def create_stack(
        self, *, asset_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> StackResponseDto:
        """
        Create a new stack by providing a name and a list of asset IDs to include in the stack. If any of the provided asset IDs are primary assets of an existing stack, the existing stack will be merged into the newly created stack.

        Parameters
        ----------
        asset_ids : typing.Sequence[str]
            Asset IDs (first becomes primary, min 2)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.stacks.create_stack(
            asset_ids=["assetIds"],
        )
        """
        _response = self._raw_client.create_stack(asset_ids=asset_ids, request_options=request_options)
        return _response.data

    def delete_stacks(
        self, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete multiple stacks by providing a list of stack IDs.

        Parameters
        ----------
        ids : typing.Sequence[str]
            IDs to process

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
        client.stacks.delete_stacks(
            ids=["ids"],
        )
        """
        _response = self._raw_client.delete_stacks(ids=ids, request_options=request_options)
        return _response.data

    def get_stack(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StackResponseDto:
        """
        Retrieve a specific stack by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.stacks.get_stack(
            id="id",
        )
        """
        _response = self._raw_client.get_stack(id, request_options=request_options)
        return _response.data

    def update_stack(
        self,
        id: str,
        *,
        primary_asset_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StackResponseDto:
        """
        Update an existing stack by its ID.

        Parameters
        ----------
        id : str

        primary_asset_id : typing.Optional[str]
            Primary asset ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.stacks.update_stack(
            id="id",
        )
        """
        _response = self._raw_client.update_stack(
            id, primary_asset_id=primary_asset_id, request_options=request_options
        )
        return _response.data

    def delete_stack(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific stack by its ID.

        Parameters
        ----------
        id : str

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
        client.stacks.delete_stack(
            id="id",
        )
        """
        _response = self._raw_client.delete_stack(id, request_options=request_options)
        return _response.data

    def remove_asset_from_stack(
        self, id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove a specific asset from a stack by providing the stack ID and asset ID.

        Parameters
        ----------
        id : str

        asset_id : str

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
        client.stacks.remove_asset_from_stack(
            id="id",
            asset_id="assetId",
        )
        """
        _response = self._raw_client.remove_asset_from_stack(id, asset_id, request_options=request_options)
        return _response.data


class AsyncStacksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStacksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStacksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStacksClient
        """
        return self._raw_client

    async def search_stacks(
        self, *, primary_asset_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[StackResponseDto]:
        """
        Retrieve a list of stacks.

        Parameters
        ----------
        primary_asset_id : typing.Optional[str]
            Filter by primary asset ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[StackResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stacks.search_stacks()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_stacks(
            primary_asset_id=primary_asset_id, request_options=request_options
        )
        return _response.data

    async def create_stack(
        self, *, asset_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> StackResponseDto:
        """
        Create a new stack by providing a name and a list of asset IDs to include in the stack. If any of the provided asset IDs are primary assets of an existing stack, the existing stack will be merged into the newly created stack.

        Parameters
        ----------
        asset_ids : typing.Sequence[str]
            Asset IDs (first becomes primary, min 2)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stacks.create_stack(
                asset_ids=["assetIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_stack(asset_ids=asset_ids, request_options=request_options)
        return _response.data

    async def delete_stacks(
        self, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete multiple stacks by providing a list of stack IDs.

        Parameters
        ----------
        ids : typing.Sequence[str]
            IDs to process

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
            await client.stacks.delete_stacks(
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_stacks(ids=ids, request_options=request_options)
        return _response.data

    async def get_stack(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> StackResponseDto:
        """
        Retrieve a specific stack by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stacks.get_stack(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stack(id, request_options=request_options)
        return _response.data

    async def update_stack(
        self,
        id: str,
        *,
        primary_asset_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StackResponseDto:
        """
        Update an existing stack by its ID.

        Parameters
        ----------
        id : str

        primary_asset_id : typing.Optional[str]
            Primary asset ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StackResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stacks.update_stack(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_stack(
            id, primary_asset_id=primary_asset_id, request_options=request_options
        )
        return _response.data

    async def delete_stack(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific stack by its ID.

        Parameters
        ----------
        id : str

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
            await client.stacks.delete_stack(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_stack(id, request_options=request_options)
        return _response.data

    async def remove_asset_from_stack(
        self, id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove a specific asset from a stack by providing the stack ID and asset ID.

        Parameters
        ----------
        id : str

        asset_id : str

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
            await client.stacks.remove_asset_from_stack(
                id="id",
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_asset_from_stack(id, asset_id, request_options=request_options)
        return _response.data
