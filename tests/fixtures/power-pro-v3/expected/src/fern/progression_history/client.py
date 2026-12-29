

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.paginated_progression_history import PaginatedProgressionHistory
from .raw_client import AsyncRawProgressionHistoryClient, RawProgressionHistoryClient


class ProgressionHistoryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProgressionHistoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProgressionHistoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProgressionHistoryClient
        """
        return self._raw_client

    def list_progression_history(
        self,
        user_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        lift_id: typing.Optional[str] = None,
        progression_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedProgressionHistory:
        """
        List progression history entries for a user (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        lift_id : typing.Optional[str]
            Filter by lift ID

        progression_id : typing.Optional[str]
            Filter by progression ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedProgressionHistory
            Paginated progression history

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.progression_history.list_progression_history(
            user_id="userId",
        )
        """
        _response = self._raw_client.list_progression_history(
            user_id,
            page=page,
            page_size=page_size,
            lift_id=lift_id,
            progression_id=progression_id,
            request_options=request_options,
        )
        return _response.data


class AsyncProgressionHistoryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProgressionHistoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProgressionHistoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProgressionHistoryClient
        """
        return self._raw_client

    async def list_progression_history(
        self,
        user_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        lift_id: typing.Optional[str] = None,
        progression_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedProgressionHistory:
        """
        List progression history entries for a user (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        lift_id : typing.Optional[str]
            Filter by lift ID

        progression_id : typing.Optional[str]
            Filter by progression ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedProgressionHistory
            Paginated progression history

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.progression_history.list_progression_history(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_progression_history(
            user_id,
            page=page,
            page_size=page_size,
            lift_id=lift_id,
            progression_id=progression_id,
            request_options=request_options,
        )
        return _response.data
