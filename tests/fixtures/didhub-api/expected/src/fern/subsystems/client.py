

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.paginated_subsystem_response import PaginatedSubsystemResponse
from ..types.subsystem import Subsystem
from ..types.subsystem_member import SubsystemMember
from .raw_client import AsyncRawSubsystemsClient, RawSubsystemsClient


OMIT = typing.cast(typing.Any, ...)


class SubsystemsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSubsystemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSubsystemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSubsystemsClient
        """
        return self._raw_client

    def list_subsystems(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedSubsystemResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        search : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedSubsystemResponse
            Paginated subsystems

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subsystems.list_subsystems()
        """
        _response = self._raw_client.list_subsystems(
            page=page, per_page=per_page, search=search, request_options=request_options
        )
        return _response.data

    def create_subsystem(
        self,
        *,
        id: str,
        name: str,
        created_at: dt.datetime,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subsystem:
        """
        Parameters
        ----------
        id : str

        name : str

        created_at : dt.datetime

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subsystem
            Created subsystem

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subsystems.create_subsystem(
            id="id",
            name="name",
            created_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.create_subsystem(
            id=id, name=name, created_at=created_at, description=description, request_options=request_options
        )
        return _response.data

    def get_subsystem(self, subsystem_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Subsystem:
        """
        Parameters
        ----------
        subsystem_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subsystem
            Subsystem

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subsystems.get_subsystem(
            subsystem_id="subsystemId",
        )
        """
        _response = self._raw_client.get_subsystem(subsystem_id, request_options=request_options)
        return _response.data

    def delete_subsystem(self, subsystem_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        subsystem_id : str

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
        client.subsystems.delete_subsystem(
            subsystem_id="subsystemId",
        )
        """
        _response = self._raw_client.delete_subsystem(subsystem_id, request_options=request_options)
        return _response.data

    def update_subsystem(
        self,
        subsystem_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subsystem:
        """
        Parameters
        ----------
        subsystem_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subsystem
            Updated subsystem

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subsystems.update_subsystem(
            subsystem_id="subsystemId",
        )
        """
        _response = self._raw_client.update_subsystem(
            subsystem_id, name=name, description=description, request_options=request_options
        )
        return _response.data

    def list_subsystem_members(
        self, subsystem_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SubsystemMember]:
        """
        Parameters
        ----------
        subsystem_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SubsystemMember]
            List of subsystem members

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subsystems.list_subsystem_members(
            subsystem_id="subsystemId",
        )
        """
        _response = self._raw_client.list_subsystem_members(subsystem_id, request_options=request_options)
        return _response.data

    def add_subsystem_member(
        self, subsystem_id: str, *, alter_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Subsystem:
        """
        Parameters
        ----------
        subsystem_id : str

        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subsystem
            Updated subsystem

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subsystems.add_subsystem_member(
            subsystem_id="subsystemId",
            alter_id="alterId",
        )
        """
        _response = self._raw_client.add_subsystem_member(
            subsystem_id, alter_id=alter_id, request_options=request_options
        )
        return _response.data

    def remove_subsystem_member(
        self, subsystem_id: str, member_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        subsystem_id : str

        member_id : str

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
        client.subsystems.remove_subsystem_member(
            subsystem_id="subsystemId",
            member_id="memberId",
        )
        """
        _response = self._raw_client.remove_subsystem_member(subsystem_id, member_id, request_options=request_options)
        return _response.data

    def update_subsystem_member(
        self,
        subsystem_id: str,
        member_id: str,
        *,
        is_host: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsystemMember:
        """
        Parameters
        ----------
        subsystem_id : str

        member_id : str

        is_host : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsystemMember
            Updated member

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.subsystems.update_subsystem_member(
            subsystem_id="subsystemId",
            member_id="memberId",
        )
        """
        _response = self._raw_client.update_subsystem_member(
            subsystem_id, member_id, is_host=is_host, request_options=request_options
        )
        return _response.data


class AsyncSubsystemsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSubsystemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSubsystemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSubsystemsClient
        """
        return self._raw_client

    async def list_subsystems(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedSubsystemResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        search : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedSubsystemResponse
            Paginated subsystems

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subsystems.list_subsystems()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_subsystems(
            page=page, per_page=per_page, search=search, request_options=request_options
        )
        return _response.data

    async def create_subsystem(
        self,
        *,
        id: str,
        name: str,
        created_at: dt.datetime,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subsystem:
        """
        Parameters
        ----------
        id : str

        name : str

        created_at : dt.datetime

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subsystem
            Created subsystem

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subsystems.create_subsystem(
                id="id",
                name="name",
                created_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_subsystem(
            id=id, name=name, created_at=created_at, description=description, request_options=request_options
        )
        return _response.data

    async def get_subsystem(
        self, subsystem_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Subsystem:
        """
        Parameters
        ----------
        subsystem_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subsystem
            Subsystem

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subsystems.get_subsystem(
                subsystem_id="subsystemId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_subsystem(subsystem_id, request_options=request_options)
        return _response.data

    async def delete_subsystem(
        self, subsystem_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        subsystem_id : str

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
            await client.subsystems.delete_subsystem(
                subsystem_id="subsystemId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_subsystem(subsystem_id, request_options=request_options)
        return _response.data

    async def update_subsystem(
        self,
        subsystem_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Subsystem:
        """
        Parameters
        ----------
        subsystem_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subsystem
            Updated subsystem

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subsystems.update_subsystem(
                subsystem_id="subsystemId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_subsystem(
            subsystem_id, name=name, description=description, request_options=request_options
        )
        return _response.data

    async def list_subsystem_members(
        self, subsystem_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SubsystemMember]:
        """
        Parameters
        ----------
        subsystem_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SubsystemMember]
            List of subsystem members

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subsystems.list_subsystem_members(
                subsystem_id="subsystemId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_subsystem_members(subsystem_id, request_options=request_options)
        return _response.data

    async def add_subsystem_member(
        self, subsystem_id: str, *, alter_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Subsystem:
        """
        Parameters
        ----------
        subsystem_id : str

        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Subsystem
            Updated subsystem

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subsystems.add_subsystem_member(
                subsystem_id="subsystemId",
                alter_id="alterId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_subsystem_member(
            subsystem_id, alter_id=alter_id, request_options=request_options
        )
        return _response.data

    async def remove_subsystem_member(
        self, subsystem_id: str, member_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        subsystem_id : str

        member_id : str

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
            await client.subsystems.remove_subsystem_member(
                subsystem_id="subsystemId",
                member_id="memberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_subsystem_member(
            subsystem_id, member_id, request_options=request_options
        )
        return _response.data

    async def update_subsystem_member(
        self,
        subsystem_id: str,
        member_id: str,
        *,
        is_host: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubsystemMember:
        """
        Parameters
        ----------
        subsystem_id : str

        member_id : str

        is_host : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubsystemMember
            Updated member

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.subsystems.update_subsystem_member(
                subsystem_id="subsystemId",
                member_id="memberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_subsystem_member(
            subsystem_id, member_id, is_host=is_host, request_options=request_options
        )
        return _response.data
