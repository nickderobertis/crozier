

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.team import Team
from .raw_client import AsyncRawCoreTeamsClient, RawCoreTeamsClient


OMIT = typing.cast(typing.Any, ...)


class CoreTeamsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreTeamsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreTeamsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreTeamsClient
        """
        return self._raw_client

    def get_teams(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Team]:
        """
        Get teams

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_teams.get_teams()
        """
        _response = self._raw_client.get_teams(request_options=request_options)
        return _response.data

    def create_a_team(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Team:
        """
        Create a team with a given name

        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_teams.create_a_team(
            name="Management",
        )
        """
        _response = self._raw_client.create_a_team(name=name, description=description, request_options=request_options)
        return _response.data

    def get_a_team_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Team]:
        """
        Get a team by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_teams.get_a_team_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_team_by_id(id, request_options=request_options)
        return _response.data

    def update_a_team(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        avatar: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Team:
        """
        Update a team

        Parameters
        ----------
        id : str
            (Required)

        name : typing.Optional[str]

        description : typing.Optional[str]

        avatar : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_teams.update_a_team(
            id="id",
        )
        """
        _response = self._raw_client.update_a_team(
            id, name=name, description=description, avatar=avatar, request_options=request_options
        )
        return _response.data

    def delete_a_team(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Team:
        """
        Delete a team

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_teams.delete_a_team(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_team(id, request_options=request_options)
        return _response.data

    def assign_an_employee_to_a_team(
        self, id: str, employee_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Team:
        """
        Assign an employee to a team

        Parameters
        ----------
        id : str
            (Required)

        employee_id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_teams.assign_an_employee_to_a_team(
            id="id",
            employee_id="employee_id",
        )
        """
        _response = self._raw_client.assign_an_employee_to_a_team(id, employee_id, request_options=request_options)
        return _response.data

    def update_an_employee_in_a_team(
        self,
        id: str,
        employee_id: str,
        *,
        lead: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Team:
        """
        Update an employee in a team

        Parameters
        ----------
        id : str
            (Required)

        employee_id : str
            (Required)

        lead : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_teams.update_an_employee_in_a_team(
            id="id",
            employee_id="employee_id",
        )
        """
        _response = self._raw_client.update_an_employee_in_a_team(
            id, employee_id, lead=lead, request_options=request_options
        )
        return _response.data

    def unassign_employee_to_team(
        self, id: str, employee_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Team:
        """
        Unassign employee to team

        Parameters
        ----------
        id : str
            (Required)

        employee_id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_teams.unassign_employee_to_team(
            id="id",
            employee_id="employee_id",
        )
        """
        _response = self._raw_client.unassign_employee_to_team(id, employee_id, request_options=request_options)
        return _response.data


class AsyncCoreTeamsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreTeamsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreTeamsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreTeamsClient
        """
        return self._raw_client

    async def get_teams(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Team]:
        """
        Get teams

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_teams.get_teams()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_teams(request_options=request_options)
        return _response.data

    async def create_a_team(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Team:
        """
        Create a team with a given name

        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_teams.create_a_team(
                name="Management",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_team(
            name=name, description=description, request_options=request_options
        )
        return _response.data

    async def get_a_team_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Team]:
        """
        Get a team by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_teams.get_a_team_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_team_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_team(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        avatar: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Team:
        """
        Update a team

        Parameters
        ----------
        id : str
            (Required)

        name : typing.Optional[str]

        description : typing.Optional[str]

        avatar : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_teams.update_a_team(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_team(
            id, name=name, description=description, avatar=avatar, request_options=request_options
        )
        return _response.data

    async def delete_a_team(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Team:
        """
        Delete a team

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_teams.delete_a_team(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_team(id, request_options=request_options)
        return _response.data

    async def assign_an_employee_to_a_team(
        self, id: str, employee_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Team:
        """
        Assign an employee to a team

        Parameters
        ----------
        id : str
            (Required)

        employee_id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_teams.assign_an_employee_to_a_team(
                id="id",
                employee_id="employee_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.assign_an_employee_to_a_team(
            id, employee_id, request_options=request_options
        )
        return _response.data

    async def update_an_employee_in_a_team(
        self,
        id: str,
        employee_id: str,
        *,
        lead: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Team:
        """
        Update an employee in a team

        Parameters
        ----------
        id : str
            (Required)

        employee_id : str
            (Required)

        lead : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_teams.update_an_employee_in_a_team(
                id="id",
                employee_id="employee_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_an_employee_in_a_team(
            id, employee_id, lead=lead, request_options=request_options
        )
        return _response.data

    async def unassign_employee_to_team(
        self, id: str, employee_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Team:
        """
        Unassign employee to team

        Parameters
        ----------
        id : str
            (Required)

        employee_id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_teams.unassign_employee_to_team(
                id="id",
                employee_id="employee_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unassign_employee_to_team(id, employee_id, request_options=request_options)
        return _response.data
