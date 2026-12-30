

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.release_queue_detail import ReleaseQueueDetail
from .raw_client import AsyncRawQueuesClient, RawQueuesClient
from .types.get_queues_queueid_projects_response_item import GetQueuesQueueidProjectsResponseItem
from .types.get_queues_queueid_stats_response_item import GetQueuesQueueidStatsResponseItem
from .types.get_queues_request_show import GetQueuesRequestShow


class QueuesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawQueuesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawQueuesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawQueuesClient
        """
        return self._raw_client

    def get_queues(
        self,
        *,
        roundid: typing.Optional[str] = None,
        field: typing.Optional[str] = None,
        show: typing.Optional[GetQueuesRequestShow] = None,
        name: typing.Optional[str] = None,
        group: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ReleaseQueueDetail]:
        """
        Gets the release queues for a round (or all rounds)

        Parameters
        ----------
        roundid : typing.Optional[str]
            Round ID for queues (all rounds if not provided)

        field : typing.Optional[str]
            Queue field to return, if not set all fields are returned. <br><br> To request multiple fields, append with [] and pass one per desired field (e.g. field[]=projectid&field[]=author).

        show : typing.Optional[GetQueuesRequestShow]
            Which queues to show. <dl> <dt>all</dt> <dd>all queues</dd> <dt>enabled</dt> <dd>queues that are enabled</dd> <dt>populated</dt> <dd>queues that are enabled and have projects to release</dd> </dl>

        name : typing.Optional[str]
            Release queue name substring to match. If not set, all queues are returned. <br><br> To request multiple possible queue names (results ORed together), append with [] and pass one per desired name (e.g. name[]=Klingon&name[]=Shakespeare).

        group : typing.Optional[str]
            Release queue group name substring to match. If not set all groups are returned (as well as all matching queues in those groups). <br><br> To match multiple possible group names (results ORed together), append with [] and pass one per desired name (e.g. group[]=PM&group[]=Math).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReleaseQueueDetail]
            Requested release queue list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.queues.get_queues()
        """
        _response = self._raw_client.get_queues(
            roundid=roundid, field=field, show=show, name=name, group=group, request_options=request_options
        )
        return _response.data

    def get_queues_queueid_stats(
        self, queueid: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetQueuesQueueidStatsResponseItem]:
        """
        Get release queue stats

        Parameters
        ----------
        queueid : int
            Queue ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetQueuesQueueidStatsResponseItem]
            Release queue stats

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.queues.get_queues_queueid_stats(
            queueid=1,
        )
        """
        _response = self._raw_client.get_queues_queueid_stats(queueid, request_options=request_options)
        return _response.data

    def get_queues_queueid_projects(
        self,
        queueid: int,
        *,
        unheld_only: typing.Optional[bool] = None,
        field: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GetQueuesQueueidProjectsResponseItem]:
        """
        Get projects in release queue

        Parameters
        ----------
        queueid : int
            Queue ID

        unheld_only : typing.Optional[bool]

        field : typing.Optional[str]
            Project field to return, if not set all fields are returned. <br><br> To request multiple fields, append with [] and pass one per desired field (e.g. field[]=title&field[]=author).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetQueuesQueueidProjectsResponseItem]
            Release queue projects

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.queues.get_queues_queueid_projects(
            queueid=1,
        )
        """
        _response = self._raw_client.get_queues_queueid_projects(
            queueid, unheld_only=unheld_only, field=field, request_options=request_options
        )
        return _response.data

    def get_queues_queueid(
        self, queueid: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReleaseQueueDetail:
        """
        Get release queue information

        Parameters
        ----------
        queueid : int
            Queue ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseQueueDetail
            Release queue information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.queues.get_queues_queueid(
            queueid=1,
        )
        """
        _response = self._raw_client.get_queues_queueid(queueid, request_options=request_options)
        return _response.data


class AsyncQueuesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawQueuesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawQueuesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawQueuesClient
        """
        return self._raw_client

    async def get_queues(
        self,
        *,
        roundid: typing.Optional[str] = None,
        field: typing.Optional[str] = None,
        show: typing.Optional[GetQueuesRequestShow] = None,
        name: typing.Optional[str] = None,
        group: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ReleaseQueueDetail]:
        """
        Gets the release queues for a round (or all rounds)

        Parameters
        ----------
        roundid : typing.Optional[str]
            Round ID for queues (all rounds if not provided)

        field : typing.Optional[str]
            Queue field to return, if not set all fields are returned. <br><br> To request multiple fields, append with [] and pass one per desired field (e.g. field[]=projectid&field[]=author).

        show : typing.Optional[GetQueuesRequestShow]
            Which queues to show. <dl> <dt>all</dt> <dd>all queues</dd> <dt>enabled</dt> <dd>queues that are enabled</dd> <dt>populated</dt> <dd>queues that are enabled and have projects to release</dd> </dl>

        name : typing.Optional[str]
            Release queue name substring to match. If not set, all queues are returned. <br><br> To request multiple possible queue names (results ORed together), append with [] and pass one per desired name (e.g. name[]=Klingon&name[]=Shakespeare).

        group : typing.Optional[str]
            Release queue group name substring to match. If not set all groups are returned (as well as all matching queues in those groups). <br><br> To match multiple possible group names (results ORed together), append with [] and pass one per desired name (e.g. group[]=PM&group[]=Math).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ReleaseQueueDetail]
            Requested release queue list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.queues.get_queues()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_queues(
            roundid=roundid, field=field, show=show, name=name, group=group, request_options=request_options
        )
        return _response.data

    async def get_queues_queueid_stats(
        self, queueid: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetQueuesQueueidStatsResponseItem]:
        """
        Get release queue stats

        Parameters
        ----------
        queueid : int
            Queue ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetQueuesQueueidStatsResponseItem]
            Release queue stats

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.queues.get_queues_queueid_stats(
                queueid=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_queues_queueid_stats(queueid, request_options=request_options)
        return _response.data

    async def get_queues_queueid_projects(
        self,
        queueid: int,
        *,
        unheld_only: typing.Optional[bool] = None,
        field: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GetQueuesQueueidProjectsResponseItem]:
        """
        Get projects in release queue

        Parameters
        ----------
        queueid : int
            Queue ID

        unheld_only : typing.Optional[bool]

        field : typing.Optional[str]
            Project field to return, if not set all fields are returned. <br><br> To request multiple fields, append with [] and pass one per desired field (e.g. field[]=title&field[]=author).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetQueuesQueueidProjectsResponseItem]
            Release queue projects

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.queues.get_queues_queueid_projects(
                queueid=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_queues_queueid_projects(
            queueid, unheld_only=unheld_only, field=field, request_options=request_options
        )
        return _response.data

    async def get_queues_queueid(
        self, queueid: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReleaseQueueDetail:
        """
        Get release queue information

        Parameters
        ----------
        queueid : int
            Queue ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseQueueDetail
            Release queue information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.queues.get_queues_queueid(
                queueid=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_queues_queueid(queueid, request_options=request_options)
        return _response.data
