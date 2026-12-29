

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bulk_id_response_dto import BulkIdResponseDto
from ..types.memory_data_dto import MemoryDataDto
from ..types.memory_response_dto import MemoryResponseDto
from ..types.memory_search_order import MemorySearchOrder
from ..types.memory_statistics_response_dto import MemoryStatisticsResponseDto
from ..types.memory_type import MemoryType
from .raw_client import AsyncRawMemoriesClient, RawMemoriesClient


OMIT = typing.cast(typing.Any, ...)


class MemoriesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMemoriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMemoriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMemoriesClient
        """
        return self._raw_client

    def search_memories(
        self,
        *,
        for_: typing.Optional[dt.date] = None,
        id: typing.Optional[str] = None,
        is_saved: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        is_upcoming: typing.Optional[bool] = None,
        order: typing.Optional[MemorySearchOrder] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        type: typing.Optional[MemoryType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[MemoryResponseDto]:
        """
        Retrieve a list of memories. Memories are sorted descending by creation date by default, although they can also be sorted in ascending order, or randomly.

        Parameters
        ----------
        for_ : typing.Optional[dt.date]
            Filter by date

        id : typing.Optional[str]
            Memory ID

        is_saved : typing.Optional[bool]
            Filter by saved status

        is_trashed : typing.Optional[bool]
            Include trashed memories

        is_upcoming : typing.Optional[bool]
            Filter by memories that have not been shown yet

        order : typing.Optional[MemorySearchOrder]

        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Number of memories to return

        type : typing.Optional[MemoryType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MemoryResponseDto]


        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.memories.search_memories(
            for_=datetime.date.fromisoformat(
                "2024-01-01",
            ),
        )
        """
        _response = self._raw_client.search_memories(
            for_=for_,
            id=id,
            is_saved=is_saved,
            is_trashed=is_trashed,
            is_upcoming=is_upcoming,
            order=order,
            page=page,
            size=size,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def create_memory(
        self,
        *,
        data: MemoryDataDto,
        memory_at: dt.datetime,
        type: MemoryType,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        hide_at: typing.Optional[dt.datetime] = OMIT,
        is_saved: typing.Optional[bool] = OMIT,
        seen_at: typing.Optional[dt.datetime] = OMIT,
        show_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemoryResponseDto:
        """
        Create a new memory by providing a name, description, and a list of asset IDs to include in the memory.

        Parameters
        ----------
        data : MemoryDataDto

        memory_at : dt.datetime
            Memory date

        type : MemoryType

        asset_ids : typing.Optional[typing.Sequence[str]]
            Asset IDs to associate with memory

        hide_at : typing.Optional[dt.datetime]
            Date when memory should be hidden

        is_saved : typing.Optional[bool]
            Is memory saved

        seen_at : typing.Optional[dt.datetime]
            Date when memory was seen

        show_at : typing.Optional[dt.datetime]
            Date when memory should be shown

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryResponseDto


        Examples
        --------
        import datetime

        from fern import FernApi, MemoryDataDto, MemoryType

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.memories.create_memory(
            data=MemoryDataDto(
                year=1,
            ),
            memory_at=datetime.datetime.fromisoformat(
                "2024-01-01 00:00:00+00:00",
            ),
            type=MemoryType.ON_THIS_DAY,
        )
        """
        _response = self._raw_client.create_memory(
            data=data,
            memory_at=memory_at,
            type=type,
            asset_ids=asset_ids,
            hide_at=hide_at,
            is_saved=is_saved,
            seen_at=seen_at,
            show_at=show_at,
            request_options=request_options,
        )
        return _response.data

    def statistics(
        self,
        *,
        for_: typing.Optional[dt.date] = None,
        id: typing.Optional[str] = None,
        is_saved: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        is_upcoming: typing.Optional[bool] = None,
        order: typing.Optional[MemorySearchOrder] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        type: typing.Optional[MemoryType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemoryStatisticsResponseDto:
        """
        Retrieve statistics about memories, such as total count and other relevant metrics.

        Parameters
        ----------
        for_ : typing.Optional[dt.date]
            Filter by date

        id : typing.Optional[str]
            Memory ID

        is_saved : typing.Optional[bool]
            Filter by saved status

        is_trashed : typing.Optional[bool]
            Include trashed memories

        is_upcoming : typing.Optional[bool]
            Filter by memories that have not been shown yet

        order : typing.Optional[MemorySearchOrder]

        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Number of memories to return

        type : typing.Optional[MemoryType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryStatisticsResponseDto


        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.memories.statistics(
            for_=datetime.date.fromisoformat(
                "2024-01-01",
            ),
        )
        """
        _response = self._raw_client.statistics(
            for_=for_,
            id=id,
            is_saved=is_saved,
            is_trashed=is_trashed,
            is_upcoming=is_upcoming,
            order=order,
            page=page,
            size=size,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def get_memory(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> MemoryResponseDto:
        """
        Retrieve a specific memory by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.memories.get_memory(
            id="id",
        )
        """
        _response = self._raw_client.get_memory(id, request_options=request_options)
        return _response.data

    def update_memory(
        self,
        id: str,
        *,
        is_saved: typing.Optional[bool] = OMIT,
        memory_at: typing.Optional[dt.datetime] = OMIT,
        seen_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemoryResponseDto:
        """
        Update an existing memory by its ID.

        Parameters
        ----------
        id : str

        is_saved : typing.Optional[bool]
            Is memory saved

        memory_at : typing.Optional[dt.datetime]
            Memory date

        seen_at : typing.Optional[dt.datetime]
            Date when memory was seen

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.memories.update_memory(
            id="id",
        )
        """
        _response = self._raw_client.update_memory(
            id, is_saved=is_saved, memory_at=memory_at, seen_at=seen_at, request_options=request_options
        )
        return _response.data

    def delete_memory(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific memory by its ID.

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
        client.memories.delete_memory(
            id="id",
        )
        """
        _response = self._raw_client.delete_memory(id, request_options=request_options)
        return _response.data

    def add_memory_assets(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Add a list of asset IDs to a specific memory.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.memories.add_memory_assets(
            id="id",
            ids=["ids"],
        )
        """
        _response = self._raw_client.add_memory_assets(id, ids=ids, request_options=request_options)
        return _response.data

    def remove_memory_assets(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Remove a list of asset IDs from a specific memory.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.memories.remove_memory_assets(
            id="id",
            ids=["ids"],
        )
        """
        _response = self._raw_client.remove_memory_assets(id, ids=ids, request_options=request_options)
        return _response.data


class AsyncMemoriesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMemoriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMemoriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMemoriesClient
        """
        return self._raw_client

    async def search_memories(
        self,
        *,
        for_: typing.Optional[dt.date] = None,
        id: typing.Optional[str] = None,
        is_saved: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        is_upcoming: typing.Optional[bool] = None,
        order: typing.Optional[MemorySearchOrder] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        type: typing.Optional[MemoryType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[MemoryResponseDto]:
        """
        Retrieve a list of memories. Memories are sorted descending by creation date by default, although they can also be sorted in ascending order, or randomly.

        Parameters
        ----------
        for_ : typing.Optional[dt.date]
            Filter by date

        id : typing.Optional[str]
            Memory ID

        is_saved : typing.Optional[bool]
            Filter by saved status

        is_trashed : typing.Optional[bool]
            Include trashed memories

        is_upcoming : typing.Optional[bool]
            Filter by memories that have not been shown yet

        order : typing.Optional[MemorySearchOrder]

        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Number of memories to return

        type : typing.Optional[MemoryType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MemoryResponseDto]


        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memories.search_memories(
                for_=datetime.date.fromisoformat(
                    "2024-01-01",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_memories(
            for_=for_,
            id=id,
            is_saved=is_saved,
            is_trashed=is_trashed,
            is_upcoming=is_upcoming,
            order=order,
            page=page,
            size=size,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def create_memory(
        self,
        *,
        data: MemoryDataDto,
        memory_at: dt.datetime,
        type: MemoryType,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        hide_at: typing.Optional[dt.datetime] = OMIT,
        is_saved: typing.Optional[bool] = OMIT,
        seen_at: typing.Optional[dt.datetime] = OMIT,
        show_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemoryResponseDto:
        """
        Create a new memory by providing a name, description, and a list of asset IDs to include in the memory.

        Parameters
        ----------
        data : MemoryDataDto

        memory_at : dt.datetime
            Memory date

        type : MemoryType

        asset_ids : typing.Optional[typing.Sequence[str]]
            Asset IDs to associate with memory

        hide_at : typing.Optional[dt.datetime]
            Date when memory should be hidden

        is_saved : typing.Optional[bool]
            Is memory saved

        seen_at : typing.Optional[dt.datetime]
            Date when memory was seen

        show_at : typing.Optional[dt.datetime]
            Date when memory should be shown

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryResponseDto


        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, MemoryDataDto, MemoryType

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memories.create_memory(
                data=MemoryDataDto(
                    year=1,
                ),
                memory_at=datetime.datetime.fromisoformat(
                    "2024-01-01 00:00:00+00:00",
                ),
                type=MemoryType.ON_THIS_DAY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_memory(
            data=data,
            memory_at=memory_at,
            type=type,
            asset_ids=asset_ids,
            hide_at=hide_at,
            is_saved=is_saved,
            seen_at=seen_at,
            show_at=show_at,
            request_options=request_options,
        )
        return _response.data

    async def statistics(
        self,
        *,
        for_: typing.Optional[dt.date] = None,
        id: typing.Optional[str] = None,
        is_saved: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        is_upcoming: typing.Optional[bool] = None,
        order: typing.Optional[MemorySearchOrder] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        type: typing.Optional[MemoryType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemoryStatisticsResponseDto:
        """
        Retrieve statistics about memories, such as total count and other relevant metrics.

        Parameters
        ----------
        for_ : typing.Optional[dt.date]
            Filter by date

        id : typing.Optional[str]
            Memory ID

        is_saved : typing.Optional[bool]
            Filter by saved status

        is_trashed : typing.Optional[bool]
            Include trashed memories

        is_upcoming : typing.Optional[bool]
            Filter by memories that have not been shown yet

        order : typing.Optional[MemorySearchOrder]

        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Number of memories to return

        type : typing.Optional[MemoryType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryStatisticsResponseDto


        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memories.statistics(
                for_=datetime.date.fromisoformat(
                    "2024-01-01",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.statistics(
            for_=for_,
            id=id,
            is_saved=is_saved,
            is_trashed=is_trashed,
            is_upcoming=is_upcoming,
            order=order,
            page=page,
            size=size,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def get_memory(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MemoryResponseDto:
        """
        Retrieve a specific memory by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memories.get_memory(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_memory(id, request_options=request_options)
        return _response.data

    async def update_memory(
        self,
        id: str,
        *,
        is_saved: typing.Optional[bool] = OMIT,
        memory_at: typing.Optional[dt.datetime] = OMIT,
        seen_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MemoryResponseDto:
        """
        Update an existing memory by its ID.

        Parameters
        ----------
        id : str

        is_saved : typing.Optional[bool]
            Is memory saved

        memory_at : typing.Optional[dt.datetime]
            Memory date

        seen_at : typing.Optional[dt.datetime]
            Date when memory was seen

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MemoryResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memories.update_memory(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_memory(
            id, is_saved=is_saved, memory_at=memory_at, seen_at=seen_at, request_options=request_options
        )
        return _response.data

    async def delete_memory(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific memory by its ID.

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
            await client.memories.delete_memory(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_memory(id, request_options=request_options)
        return _response.data

    async def add_memory_assets(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Add a list of asset IDs to a specific memory.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memories.add_memory_assets(
                id="id",
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_memory_assets(id, ids=ids, request_options=request_options)
        return _response.data

    async def remove_memory_assets(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Remove a list of asset IDs from a specific memory.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.memories.remove_memory_assets(
                id="id",
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_memory_assets(id, ids=ids, request_options=request_options)
        return _response.data
