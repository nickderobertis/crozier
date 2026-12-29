

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawTeamsClient, RawTeamsClient
from .types.team_status import TeamStatus


OMIT = typing.cast(typing.Any, ...)


class TeamsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTeamsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTeamsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTeamsClient
        """
        return self._raw_client

    def get_all_teams(
        self,
        *,
        search: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        department: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        search : typing.Optional[str]

        status : typing.Optional[str]

        department : typing.Optional[int]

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
        client.teams.get_all_teams()
        """
        _response = self._raw_client.get_all_teams(
            search=search, status=status, department=department, request_options=request_options
        )
        return _response.data

    def create_update_team(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        department: typing.Optional[int] = OMIT,
        status: typing.Optional[TeamStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        department : typing.Optional[int]

        status : typing.Optional[TeamStatus]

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
        client.teams.create_update_team()
        """
        _response = self._raw_client.create_update_team(
            id=id,
            name=name,
            description=description,
            department=department,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def get_team_details(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
        client.teams.get_team_details(
            id=1,
        )
        """
        _response = self._raw_client.get_team_details(id, request_options=request_options)
        return _response.data

    def delete_team(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
        client.teams.delete_team(
            id=1,
        )
        """
        _response = self._raw_client.delete_team(id, request_options=request_options)
        return _response.data

    def get_team_members(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
        client.teams.get_team_members(
            id=1,
        )
        """
        _response = self._raw_client.get_team_members(id, request_options=request_options)
        return _response.data

    def bulk_add_team_members(
        self,
        id: int,
        *,
        employee_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        employee_ids : typing.Optional[typing.Sequence[int]]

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
        client.teams.bulk_add_team_members(
            id=1,
        )
        """
        _response = self._raw_client.bulk_add_team_members(
            id, employee_ids=employee_ids, request_options=request_options
        )
        return _response.data

    def get_all_team_members(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.teams.get_all_team_members()
        """
        _response = self._raw_client.get_all_team_members(request_options=request_options)
        return _response.data

    def add_team_member(
        self,
        *,
        team: typing.Optional[int] = OMIT,
        employee: typing.Optional[int] = OMIT,
        role: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team : typing.Optional[int]

        employee : typing.Optional[int]

        role : typing.Optional[str]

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
        client.teams.add_team_member()
        """
        _response = self._raw_client.add_team_member(
            team=team, employee=employee, role=role, request_options=request_options
        )
        return _response.data

    def remove_team_member(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
        client.teams.remove_team_member(
            id=1,
        )
        """
        _response = self._raw_client.remove_team_member(id, request_options=request_options)
        return _response.data

    def get_employees_for_team_assignment(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.teams.get_employees_for_team_assignment()
        """
        _response = self._raw_client.get_employees_for_team_assignment(request_options=request_options)
        return _response.data

    def get_departments(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.teams.get_departments()
        """
        _response = self._raw_client.get_departments(request_options=request_options)
        return _response.data

    def get_team_statistics(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.teams.get_team_statistics()
        """
        _response = self._raw_client.get_team_statistics(request_options=request_options)
        return _response.data

    def get_my_teams(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Get teams where current user is a member

        Parameters
        ----------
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
        client.teams.get_my_teams()
        """
        _response = self._raw_client.get_my_teams(request_options=request_options)
        return _response.data

    def get_my_team_details(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
        client.teams.get_my_team_details(
            id=1,
        )
        """
        _response = self._raw_client.get_my_team_details(id, request_options=request_options)
        return _response.data

    def get_my_team_members(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
        client.teams.get_my_team_members(
            id=1,
        )
        """
        _response = self._raw_client.get_my_team_members(id, request_options=request_options)
        return _response.data

    def get_my_team_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.teams.get_my_team_stats()
        """
        _response = self._raw_client.get_my_team_stats(request_options=request_options)
        return _response.data

    def get_teammates_upcoming_leaves(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.teams.get_teammates_upcoming_leaves()
        """
        _response = self._raw_client.get_teammates_upcoming_leaves(request_options=request_options)
        return _response.data

    def get_teammates_today_attendance(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.teams.get_teammates_today_attendance()
        """
        _response = self._raw_client.get_teammates_today_attendance(request_options=request_options)
        return _response.data


class AsyncTeamsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTeamsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTeamsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTeamsClient
        """
        return self._raw_client

    async def get_all_teams(
        self,
        *,
        search: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        department: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        search : typing.Optional[str]

        status : typing.Optional[str]

        department : typing.Optional[int]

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
            await client.teams.get_all_teams()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_teams(
            search=search, status=status, department=department, request_options=request_options
        )
        return _response.data

    async def create_update_team(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        department: typing.Optional[int] = OMIT,
        status: typing.Optional[TeamStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        department : typing.Optional[int]

        status : typing.Optional[TeamStatus]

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
            await client.teams.create_update_team()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_update_team(
            id=id,
            name=name,
            description=description,
            department=department,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def get_team_details(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            await client.teams.get_team_details(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_team_details(id, request_options=request_options)
        return _response.data

    async def delete_team(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            await client.teams.delete_team(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_team(id, request_options=request_options)
        return _response.data

    async def get_team_members(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            await client.teams.get_team_members(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_team_members(id, request_options=request_options)
        return _response.data

    async def bulk_add_team_members(
        self,
        id: int,
        *,
        employee_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        employee_ids : typing.Optional[typing.Sequence[int]]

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
            await client.teams.bulk_add_team_members(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_add_team_members(
            id, employee_ids=employee_ids, request_options=request_options
        )
        return _response.data

    async def get_all_team_members(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.teams.get_all_team_members()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_team_members(request_options=request_options)
        return _response.data

    async def add_team_member(
        self,
        *,
        team: typing.Optional[int] = OMIT,
        employee: typing.Optional[int] = OMIT,
        role: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team : typing.Optional[int]

        employee : typing.Optional[int]

        role : typing.Optional[str]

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
            await client.teams.add_team_member()


        asyncio.run(main())
        """
        _response = await self._raw_client.add_team_member(
            team=team, employee=employee, role=role, request_options=request_options
        )
        return _response.data

    async def remove_team_member(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            await client.teams.remove_team_member(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_team_member(id, request_options=request_options)
        return _response.data

    async def get_employees_for_team_assignment(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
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
            await client.teams.get_employees_for_team_assignment()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employees_for_team_assignment(request_options=request_options)
        return _response.data

    async def get_departments(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.teams.get_departments()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_departments(request_options=request_options)
        return _response.data

    async def get_team_statistics(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.teams.get_team_statistics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_team_statistics(request_options=request_options)
        return _response.data

    async def get_my_teams(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Get teams where current user is a member

        Parameters
        ----------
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
            await client.teams.get_my_teams()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_teams(request_options=request_options)
        return _response.data

    async def get_my_team_details(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            await client.teams.get_my_team_details(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_team_details(id, request_options=request_options)
        return _response.data

    async def get_my_team_members(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            await client.teams.get_my_team_members(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_team_members(id, request_options=request_options)
        return _response.data

    async def get_my_team_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.teams.get_my_team_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_team_stats(request_options=request_options)
        return _response.data

    async def get_teammates_upcoming_leaves(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.teams.get_teammates_upcoming_leaves()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_teammates_upcoming_leaves(request_options=request_options)
        return _response.data

    async def get_teammates_today_attendance(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.teams.get_teammates_today_attendance()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_teammates_today_attendance(request_options=request_options)
        return _response.data
