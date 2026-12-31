

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.project import Project
from .raw_client import AsyncRawProjectClient, RawProjectClient
from .types.undefined_c4b8b854d53ceedc3b30b49c71response import UndefinedC4B8B854D53Ceedc3B30B49C71Response


OMIT = typing.cast(typing.Any, ...)


class ProjectClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProjectClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProjectClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProjectClient
        """
        return self._raw_client

    def _9ed3326e827466a6beb4d85db76fec4b(
        self, *, team_id: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Project]:
        """
        Parameters
        ----------
        team_id : typing.Optional[int]
            ID of the team to filter projects

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Project]
            List of projects

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project._9ed3326e827466a6beb4d85db76fec4b()
        """
        _response = self._raw_client._9ed3326e827466a6beb4d85db76fec4b(team_id=team_id, request_options=request_options)
        return _response.data

    def c4abba06e7034a0ac1f2101734895d87(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        team_id: typing.Optional[int] = OMIT,
        start_date: typing.Optional[dt.date] = OMIT,
        end_date: typing.Optional[dt.date] = OMIT,
        days: typing.Optional[int] = OMIT,
        workday_start: typing.Optional[str] = OMIT,
        workday_end: typing.Optional[str] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        include_weekends: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        team_id : typing.Optional[int]

        start_date : typing.Optional[dt.date]

        end_date : typing.Optional[dt.date]

        days : typing.Optional[int]

        workday_start : typing.Optional[str]

        workday_end : typing.Optional[str]

        timezone : typing.Optional[str]

        include_weekends : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Project created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project.c4abba06e7034a0ac1f2101734895d87()
        """
        _response = self._raw_client.c4abba06e7034a0ac1f2101734895d87(
            id=id,
            name=name,
            description=description,
            team_id=team_id,
            start_date=start_date,
            end_date=end_date,
            days=days,
            workday_start=workday_start,
            workday_end=workday_end,
            timezone=timezone,
            include_weekends=include_weekends,
            request_options=request_options,
        )
        return _response.data

    def _36d24568662184414e1510a0eba27677(
        self,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        team_id: typing.Optional[int] = OMIT,
        start_date: typing.Optional[dt.date] = OMIT,
        end_date: typing.Optional[dt.date] = OMIT,
        days: typing.Optional[int] = OMIT,
        workday_start: typing.Optional[str] = OMIT,
        workday_end: typing.Optional[str] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        include_weekends: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Parameters
        ----------
        id_ : int
            ID of the project to be updated

        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        team_id : typing.Optional[int]

        start_date : typing.Optional[dt.date]

        end_date : typing.Optional[dt.date]

        days : typing.Optional[int]

        workday_start : typing.Optional[str]

        workday_end : typing.Optional[str]

        timezone : typing.Optional[str]

        include_weekends : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Project updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project._36d24568662184414e1510a0eba27677(
            id_=1,
        )
        """
        _response = self._raw_client._36d24568662184414e1510a0eba27677(
            id_,
            id=id,
            name=name,
            description=description,
            team_id=team_id,
            start_date=start_date,
            end_date=end_date,
            days=days,
            workday_start=workday_start,
            workday_end=workday_end,
            timezone=timezone,
            include_weekends=include_weekends,
            request_options=request_options,
        )
        return _response.data

    def cb432da8a298d9daa890cc54432c333b(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the project to be deleted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project.cb432da8a298d9daa890cc54432c333b(
            id=1,
        )
        """
        _response = self._raw_client.cb432da8a298d9daa890cc54432c333b(id, request_options=request_options)
        return _response.data

    def _975419c4b8b854d53ceedc3b30b49c71(
        self,
        project_id: int,
        *,
        team_member_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UndefinedC4B8B854D53Ceedc3B30B49C71Response:
        """
        Parameters
        ----------
        project_id : int
            ID of the project

        team_member_id : typing.Optional[int]
            ID of the team member to add

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UndefinedC4B8B854D53Ceedc3B30B49C71Response
            Team member added successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project._975419c4b8b854d53ceedc3b30b49c71(
            project_id=1,
        )
        """
        _response = self._raw_client._975419c4b8b854d53ceedc3b30b49c71(
            project_id, team_member_id=team_member_id, request_options=request_options
        )
        return _response.data

    def b9b8b340420bc995a08423ee5e5aecf0(
        self, project_id: int, team_member_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        project_id : int
            ID of the project

        team_member_id : int
            ID of the team member

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.project.b9b8b340420bc995a08423ee5e5aecf0(
            project_id=1,
            team_member_id=1,
        )
        """
        _response = self._raw_client.b9b8b340420bc995a08423ee5e5aecf0(
            project_id, team_member_id, request_options=request_options
        )
        return _response.data


class AsyncProjectClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProjectClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProjectClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProjectClient
        """
        return self._raw_client

    async def _9ed3326e827466a6beb4d85db76fec4b(
        self, *, team_id: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Project]:
        """
        Parameters
        ----------
        team_id : typing.Optional[int]
            ID of the team to filter projects

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Project]
            List of projects

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project._9ed3326e827466a6beb4d85db76fec4b()


        asyncio.run(main())
        """
        _response = await self._raw_client._9ed3326e827466a6beb4d85db76fec4b(
            team_id=team_id, request_options=request_options
        )
        return _response.data

    async def c4abba06e7034a0ac1f2101734895d87(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        team_id: typing.Optional[int] = OMIT,
        start_date: typing.Optional[dt.date] = OMIT,
        end_date: typing.Optional[dt.date] = OMIT,
        days: typing.Optional[int] = OMIT,
        workday_start: typing.Optional[str] = OMIT,
        workday_end: typing.Optional[str] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        include_weekends: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        team_id : typing.Optional[int]

        start_date : typing.Optional[dt.date]

        end_date : typing.Optional[dt.date]

        days : typing.Optional[int]

        workday_start : typing.Optional[str]

        workday_end : typing.Optional[str]

        timezone : typing.Optional[str]

        include_weekends : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Project created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project.c4abba06e7034a0ac1f2101734895d87()


        asyncio.run(main())
        """
        _response = await self._raw_client.c4abba06e7034a0ac1f2101734895d87(
            id=id,
            name=name,
            description=description,
            team_id=team_id,
            start_date=start_date,
            end_date=end_date,
            days=days,
            workday_start=workday_start,
            workday_end=workday_end,
            timezone=timezone,
            include_weekends=include_weekends,
            request_options=request_options,
        )
        return _response.data

    async def _36d24568662184414e1510a0eba27677(
        self,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        team_id: typing.Optional[int] = OMIT,
        start_date: typing.Optional[dt.date] = OMIT,
        end_date: typing.Optional[dt.date] = OMIT,
        days: typing.Optional[int] = OMIT,
        workday_start: typing.Optional[str] = OMIT,
        workday_end: typing.Optional[str] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        include_weekends: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Parameters
        ----------
        id_ : int
            ID of the project to be updated

        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        team_id : typing.Optional[int]

        start_date : typing.Optional[dt.date]

        end_date : typing.Optional[dt.date]

        days : typing.Optional[int]

        workday_start : typing.Optional[str]

        workday_end : typing.Optional[str]

        timezone : typing.Optional[str]

        include_weekends : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            Project updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project._36d24568662184414e1510a0eba27677(
                id_=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._36d24568662184414e1510a0eba27677(
            id_,
            id=id,
            name=name,
            description=description,
            team_id=team_id,
            start_date=start_date,
            end_date=end_date,
            days=days,
            workday_start=workday_start,
            workday_end=workday_end,
            timezone=timezone,
            include_weekends=include_weekends,
            request_options=request_options,
        )
        return _response.data

    async def cb432da8a298d9daa890cc54432c333b(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the project to be deleted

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project.cb432da8a298d9daa890cc54432c333b(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cb432da8a298d9daa890cc54432c333b(id, request_options=request_options)
        return _response.data

    async def _975419c4b8b854d53ceedc3b30b49c71(
        self,
        project_id: int,
        *,
        team_member_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UndefinedC4B8B854D53Ceedc3B30B49C71Response:
        """
        Parameters
        ----------
        project_id : int
            ID of the project

        team_member_id : typing.Optional[int]
            ID of the team member to add

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UndefinedC4B8B854D53Ceedc3B30B49C71Response
            Team member added successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project._975419c4b8b854d53ceedc3b30b49c71(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._975419c4b8b854d53ceedc3b30b49c71(
            project_id, team_member_id=team_member_id, request_options=request_options
        )
        return _response.data

    async def b9b8b340420bc995a08423ee5e5aecf0(
        self, project_id: int, team_member_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        project_id : int
            ID of the project

        team_member_id : int
            ID of the team member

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.project.b9b8b340420bc995a08423ee5e5aecf0(
                project_id=1,
                team_member_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.b9b8b340420bc995a08423ee5e5aecf0(
            project_id, team_member_id, request_options=request_options
        )
        return _response.data
