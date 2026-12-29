

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.change_history_change import ChangeHistoryChange
from .raw_client import AsyncRawChangeHistoryClient, RawChangeHistoryClient


class ChangeHistoryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawChangeHistoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawChangeHistoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawChangeHistoryClient
        """
        return self._raw_client

    def list_change_history(
        self,
        *,
        project_id: int,
        id: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        user: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        entity_type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        entity: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ChangeHistoryChange]:
        """
        Get a list of changes for a given project using optional filters.

        Parameters
        ----------
        project_id : int
            ID of the Project you want to list changes for.

        id : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            A specific Change ID to filter by. Can be specified multiple times to include multiple specific changes.

        start_time : typing.Optional[dt.datetime]
            Start of the time interval (inclusive) to list changes. The time is formatted in ISO 8601.

        end_time : typing.Optional[dt.datetime]
            End of the time interval (exclusive) to look for changes. The time is formatted in ISO 8601.

        user : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Email of the user who made the change. Can be specified multiple times to include changes from multiple users.

        entity_type : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The type of the entity (with optional subtype delimited by a : (colon) you want to list changes for) e.g. experiment or experiment:feature. Can be specified multiple times to include changes for multiple entity types.

        entity : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Colon (:) delimited string containing the entity_type and entity_id of the entity wanted. e.g. experiment:123. Can be specified multiple times to filter changes to a specific set of entities.

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ChangeHistoryChange]
            Returns changes.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.change_history.list_change_history(
            project_id=1,
        )
        """
        _response = self._raw_client.list_change_history(
            project_id=project_id,
            id=id,
            start_time=start_time,
            end_time=end_time,
            user=user,
            entity_type=entity_type,
            entity=entity,
            per_page=per_page,
            page=page,
            request_options=request_options,
        )
        return _response.data


class AsyncChangeHistoryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawChangeHistoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawChangeHistoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawChangeHistoryClient
        """
        return self._raw_client

    async def list_change_history(
        self,
        *,
        project_id: int,
        id: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        user: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        entity_type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        entity: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ChangeHistoryChange]:
        """
        Get a list of changes for a given project using optional filters.

        Parameters
        ----------
        project_id : int
            ID of the Project you want to list changes for.

        id : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            A specific Change ID to filter by. Can be specified multiple times to include multiple specific changes.

        start_time : typing.Optional[dt.datetime]
            Start of the time interval (inclusive) to list changes. The time is formatted in ISO 8601.

        end_time : typing.Optional[dt.datetime]
            End of the time interval (exclusive) to look for changes. The time is formatted in ISO 8601.

        user : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Email of the user who made the change. Can be specified multiple times to include changes from multiple users.

        entity_type : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The type of the entity (with optional subtype delimited by a : (colon) you want to list changes for) e.g. experiment or experiment:feature. Can be specified multiple times to include changes for multiple entity types.

        entity : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Colon (:) delimited string containing the entity_type and entity_id of the entity wanted. e.g. experiment:123. Can be specified multiple times to filter changes to a specific set of entities.

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ChangeHistoryChange]
            Returns changes.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.change_history.list_change_history(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_change_history(
            project_id=project_id,
            id=id,
            start_time=start_time,
            end_time=end_time,
            user=user,
            entity_type=entity_type,
            entity=entity,
            per_page=per_page,
            page=page,
            request_options=request_options,
        )
        return _response.data
