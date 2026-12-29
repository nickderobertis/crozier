

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bulk_id_response_dto import BulkIdResponseDto
from ..types.duplicate_resolve_group_dto import DuplicateResolveGroupDto
from ..types.duplicate_response_dto import DuplicateResponseDto
from .raw_client import AsyncRawDuplicatesClient, RawDuplicatesClient


OMIT = typing.cast(typing.Any, ...)


class DuplicatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDuplicatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDuplicatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDuplicatesClient
        """
        return self._raw_client

    def get_asset_duplicates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DuplicateResponseDto]:
        """
        Retrieve a list of duplicate assets available to the authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DuplicateResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.duplicates.get_asset_duplicates()
        """
        _response = self._raw_client.get_asset_duplicates(request_options=request_options)
        return _response.data

    def delete_duplicates(
        self, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete multiple duplicate assets specified by their IDs.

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
        client.duplicates.delete_duplicates(
            ids=["ids"],
        )
        """
        _response = self._raw_client.delete_duplicates(ids=ids, request_options=request_options)
        return _response.data

    def resolve_duplicates(
        self,
        *,
        groups: typing.Sequence[DuplicateResolveGroupDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[BulkIdResponseDto]:
        """
        Resolve duplicate groups by synchronizing metadata across assets and deleting/trashing duplicates.

        Parameters
        ----------
        groups : typing.Sequence[DuplicateResolveGroupDto]
            List of duplicate groups to resolve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        from fern import DuplicateResolveGroupDto, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.duplicates.resolve_duplicates(
            groups=[
                DuplicateResolveGroupDto(
                    duplicate_id="duplicateId",
                    keep_asset_ids=["keepAssetIds"],
                    trash_asset_ids=["trashAssetIds"],
                )
            ],
        )
        """
        _response = self._raw_client.resolve_duplicates(groups=groups, request_options=request_options)
        return _response.data

    def delete_duplicate(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Dismiss a duplicate group by its ID, unlinking all assets in the group without deleting them.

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
        client.duplicates.delete_duplicate(
            id="id",
        )
        """
        _response = self._raw_client.delete_duplicate(id, request_options=request_options)
        return _response.data


class AsyncDuplicatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDuplicatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDuplicatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDuplicatesClient
        """
        return self._raw_client

    async def get_asset_duplicates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DuplicateResponseDto]:
        """
        Retrieve a list of duplicate assets available to the authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DuplicateResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.duplicates.get_asset_duplicates()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_duplicates(request_options=request_options)
        return _response.data

    async def delete_duplicates(
        self, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete multiple duplicate assets specified by their IDs.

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
            await client.duplicates.delete_duplicates(
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_duplicates(ids=ids, request_options=request_options)
        return _response.data

    async def resolve_duplicates(
        self,
        *,
        groups: typing.Sequence[DuplicateResolveGroupDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[BulkIdResponseDto]:
        """
        Resolve duplicate groups by synchronizing metadata across assets and deleting/trashing duplicates.

        Parameters
        ----------
        groups : typing.Sequence[DuplicateResolveGroupDto]
            List of duplicate groups to resolve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DuplicateResolveGroupDto

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.duplicates.resolve_duplicates(
                groups=[
                    DuplicateResolveGroupDto(
                        duplicate_id="duplicateId",
                        keep_asset_ids=["keepAssetIds"],
                        trash_asset_ids=["trashAssetIds"],
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resolve_duplicates(groups=groups, request_options=request_options)
        return _response.data

    async def delete_duplicate(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Dismiss a duplicate group by its ID, unlinking all assets in the group without deleting them.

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
            await client.duplicates.delete_duplicate(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_duplicate(id, request_options=request_options)
        return _response.data
