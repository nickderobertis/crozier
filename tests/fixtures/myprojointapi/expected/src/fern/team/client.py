

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.team import Team
from ..types.team_member_role import TeamMemberRole
from ..types.team_member_with_role import TeamMemberWithRole
from .raw_client import AsyncRawTeamClient, RawTeamClient
from .types.b405c2c63fd485e0477aadfc337dd817request_members_item import (
    B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem,
)
from .types.zero_d2939606198f4ab1f0517db47ba0ece_response import ZeroD2939606198F4Ab1F0517Db47Ba0EceResponse


OMIT = typing.cast(typing.Any, ...)


class TeamClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTeamClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTeamClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTeamClient
        """
        return self._raw_client

    def c2f520f89b827afdddc5e823b16eadd6(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Team]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            List of teams

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.team.c2f520f89b827afdddc5e823b16eadd6()
        """
        _response = self._raw_client.c2f520f89b827afdddc5e823b16eadd6(request_options=request_options)
        return _response.data

    def b405c2c63fd485e0477aadfc337dd817(
        self,
        *,
        name: str,
        members: typing.Sequence[B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem],
        image: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Team:
        """
        Parameters
        ----------
        name : str

        members : typing.Sequence[B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem]
            Array of team members

        image : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            Team created successfully

        Examples
        --------
        from fern.team import B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.team.b405c2c63fd485e0477aadfc337dd817(
            name="Team Name",
            members=[B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem()],
        )
        """
        _response = self._raw_client.b405c2c63fd485e0477aadfc337dd817(
            name=name, members=members, image=image, description=description, request_options=request_options
        )
        return _response.data

    def _1b215744bb6307aa1fe20149bb6aa587(
        self,
        id: int,
        *,
        name: str,
        image: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Team:
        """
        Parameters
        ----------
        id : int
            ID of the team to be updated

        name : str

        image : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            Team updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.team._1b215744bb6307aa1fe20149bb6aa587(
            id=1,
            name="Team Name",
        )
        """
        _response = self._raw_client._1b215744bb6307aa1fe20149bb6aa587(
            id, name=name, image=image, description=description, request_options=request_options
        )
        return _response.data

    def ce4055612fec463d7ae6945769a905d8(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the team to be deleted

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
        client.team.ce4055612fec463d7ae6945769a905d8(
            id=1,
        )
        """
        _response = self._raw_client.ce4055612fec463d7ae6945769a905d8(id, request_options=request_options)
        return _response.data

    def _0d2939606198f4ab1f0517db47ba0ece(
        self,
        *,
        image: core.File,
        team_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ZeroD2939606198F4Ab1F0517Db47Ba0EceResponse:
        """
        Parameters
        ----------
        image : core.File
            See core.File for more documentation

        team_id : typing.Optional[int]
            ID of the team to update

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ZeroD2939606198F4Ab1F0517Db47Ba0EceResponse
            Image uploaded successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.team._0d2939606198f4ab1f0517db47ba0ece()
        """
        _response = self._raw_client._0d2939606198f4ab1f0517db47ba0ece(
            image=image, team_id=team_id, request_options=request_options
        )
        return _response.data

    def _472194956e0479b5e0da757485bd176d(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TeamMemberRole]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TeamMemberRole]
            List of team member roles

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.team._472194956e0479b5e0da757485bd176d()
        """
        _response = self._raw_client._472194956e0479b5e0da757485bd176d(request_options=request_options)
        return _response.data

    def _7031f4c25cc9d9acd444a2919078e661(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TeamMemberWithRole]:
        """
        Parameters
        ----------
        id : int
            ID of the team

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TeamMemberWithRole]
            List of team members

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.team._7031f4c25cc9d9acd444a2919078e661(
            id=1,
        )
        """
        _response = self._raw_client._7031f4c25cc9d9acd444a2919078e661(id, request_options=request_options)
        return _response.data

    def _94591cacd51afe98a4ae0040713abf4e(
        self,
        id: int,
        *,
        user_id: int,
        role_id: int,
        tag_name: typing.Optional[str] = OMIT,
        tag_color: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the team

        user_id : int

        role_id : int

        tag_name : typing.Optional[str]

        tag_color : typing.Optional[str]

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
        client.team._94591cacd51afe98a4ae0040713abf4e(
            id=1,
            user_id=1,
            role_id=2,
        )
        """
        _response = self._raw_client._94591cacd51afe98a4ae0040713abf4e(
            id,
            user_id=user_id,
            role_id=role_id,
            tag_name=tag_name,
            tag_color=tag_color,
            request_options=request_options,
        )
        return _response.data

    def _8050613e1f99fe71b54c7dfa823e147e(
        self,
        id: int,
        user_id: int,
        *,
        role_id: int,
        tag_name: typing.Optional[str] = OMIT,
        tag_color: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the team

        user_id : int
            ID of the user to be updated

        role_id : int

        tag_name : typing.Optional[str]

        tag_color : typing.Optional[str]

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
        client.team._8050613e1f99fe71b54c7dfa823e147e(
            id=1,
            user_id=1,
            role_id=2,
        )
        """
        _response = self._raw_client._8050613e1f99fe71b54c7dfa823e147e(
            id, user_id, role_id=role_id, tag_name=tag_name, tag_color=tag_color, request_options=request_options
        )
        return _response.data

    def _41d3fca33cf54bb55a94c3f4a5a392fe(
        self, id: int, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the team

        user_id : int
            ID of the user to be removed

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
        client.team._41d3fca33cf54bb55a94c3f4a5a392fe(
            id=1,
            user_id=1,
        )
        """
        _response = self._raw_client._41d3fca33cf54bb55a94c3f4a5a392fe(id, user_id, request_options=request_options)
        return _response.data


class AsyncTeamClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTeamClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTeamClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTeamClient
        """
        return self._raw_client

    async def c2f520f89b827afdddc5e823b16eadd6(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Team]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Team]
            List of teams

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.team.c2f520f89b827afdddc5e823b16eadd6()


        asyncio.run(main())
        """
        _response = await self._raw_client.c2f520f89b827afdddc5e823b16eadd6(request_options=request_options)
        return _response.data

    async def b405c2c63fd485e0477aadfc337dd817(
        self,
        *,
        name: str,
        members: typing.Sequence[B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem],
        image: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Team:
        """
        Parameters
        ----------
        name : str

        members : typing.Sequence[B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem]
            Array of team members

        image : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            Team created successfully

        Examples
        --------
        import asyncio

        from fern.team import B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.team.b405c2c63fd485e0477aadfc337dd817(
                name="Team Name",
                members=[B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.b405c2c63fd485e0477aadfc337dd817(
            name=name, members=members, image=image, description=description, request_options=request_options
        )
        return _response.data

    async def _1b215744bb6307aa1fe20149bb6aa587(
        self,
        id: int,
        *,
        name: str,
        image: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Team:
        """
        Parameters
        ----------
        id : int
            ID of the team to be updated

        name : str

        image : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Team
            Team updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.team._1b215744bb6307aa1fe20149bb6aa587(
                id=1,
                name="Team Name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._1b215744bb6307aa1fe20149bb6aa587(
            id, name=name, image=image, description=description, request_options=request_options
        )
        return _response.data

    async def ce4055612fec463d7ae6945769a905d8(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the team to be deleted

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
            await client.team.ce4055612fec463d7ae6945769a905d8(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ce4055612fec463d7ae6945769a905d8(id, request_options=request_options)
        return _response.data

    async def _0d2939606198f4ab1f0517db47ba0ece(
        self,
        *,
        image: core.File,
        team_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ZeroD2939606198F4Ab1F0517Db47Ba0EceResponse:
        """
        Parameters
        ----------
        image : core.File
            See core.File for more documentation

        team_id : typing.Optional[int]
            ID of the team to update

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ZeroD2939606198F4Ab1F0517Db47Ba0EceResponse
            Image uploaded successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.team._0d2939606198f4ab1f0517db47ba0ece()


        asyncio.run(main())
        """
        _response = await self._raw_client._0d2939606198f4ab1f0517db47ba0ece(
            image=image, team_id=team_id, request_options=request_options
        )
        return _response.data

    async def _472194956e0479b5e0da757485bd176d(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TeamMemberRole]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TeamMemberRole]
            List of team member roles

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.team._472194956e0479b5e0da757485bd176d()


        asyncio.run(main())
        """
        _response = await self._raw_client._472194956e0479b5e0da757485bd176d(request_options=request_options)
        return _response.data

    async def _7031f4c25cc9d9acd444a2919078e661(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TeamMemberWithRole]:
        """
        Parameters
        ----------
        id : int
            ID of the team

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TeamMemberWithRole]
            List of team members

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.team._7031f4c25cc9d9acd444a2919078e661(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._7031f4c25cc9d9acd444a2919078e661(id, request_options=request_options)
        return _response.data

    async def _94591cacd51afe98a4ae0040713abf4e(
        self,
        id: int,
        *,
        user_id: int,
        role_id: int,
        tag_name: typing.Optional[str] = OMIT,
        tag_color: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the team

        user_id : int

        role_id : int

        tag_name : typing.Optional[str]

        tag_color : typing.Optional[str]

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
            await client.team._94591cacd51afe98a4ae0040713abf4e(
                id=1,
                user_id=1,
                role_id=2,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._94591cacd51afe98a4ae0040713abf4e(
            id,
            user_id=user_id,
            role_id=role_id,
            tag_name=tag_name,
            tag_color=tag_color,
            request_options=request_options,
        )
        return _response.data

    async def _8050613e1f99fe71b54c7dfa823e147e(
        self,
        id: int,
        user_id: int,
        *,
        role_id: int,
        tag_name: typing.Optional[str] = OMIT,
        tag_color: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the team

        user_id : int
            ID of the user to be updated

        role_id : int

        tag_name : typing.Optional[str]

        tag_color : typing.Optional[str]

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
            await client.team._8050613e1f99fe71b54c7dfa823e147e(
                id=1,
                user_id=1,
                role_id=2,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._8050613e1f99fe71b54c7dfa823e147e(
            id, user_id, role_id=role_id, tag_name=tag_name, tag_color=tag_color, request_options=request_options
        )
        return _response.data

    async def _41d3fca33cf54bb55a94c3f4a5a392fe(
        self, id: int, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            ID of the team

        user_id : int
            ID of the user to be removed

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
            await client.team._41d3fca33cf54bb55a94c3f4a5a392fe(
                id=1,
                user_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._41d3fca33cf54bb55a94c3f4a5a392fe(
            id, user_id, request_options=request_options
        )
        return _response.data
