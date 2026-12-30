

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.collaborator import Collaborator
from ..types.success import Success
from .raw_client import AsyncRawCollaborationClient, RawCollaborationClient
from .types.delete_api_notes_id_collaborators_request_user_id import DeleteApiNotesIdCollaboratorsRequestUserId


OMIT = typing.cast(typing.Any, ...)


class CollaborationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCollaborationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCollaborationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCollaborationClient
        """
        return self._raw_client

    def list_collaborators(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Collaborator]:
        """
        Returns all collaborators for a note. Requires access (owner or collaborator).

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Collaborator]
            Collaborator list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.collaboration.list_collaborators(
            id="id",
        )
        """
        _response = self._raw_client.list_collaborators(id, request_options=request_options)
        return _response.data

    def add_a_collaborator(
        self, id: str, *, user_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Collaborator]:
        """
        Owner-only. Adds a user as collaborator on the note.

        Parameters
        ----------
        id : str

        user_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Collaborator]
            Collaborator added, returns updated list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.collaboration.add_a_collaborator(
            id="id",
            user_id=1,
        )
        """
        _response = self._raw_client.add_a_collaborator(id, user_id=user_id, request_options=request_options)
        return _response.data

    def remove_a_collaborator(
        self,
        id: str,
        *,
        user_id: DeleteApiNotesIdCollaboratorsRequestUserId,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Success:
        """
        Owner can remove anyone. Collaborator can only remove self (leave). Use `userId=self` to leave.

        Parameters
        ----------
        id : str

        user_id : DeleteApiNotesIdCollaboratorsRequestUserId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Collaborator removed

        Examples
        --------
        from fern.collaboration import DeleteApiNotesIdCollaboratorsRequestUserIdOne

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.collaboration.remove_a_collaborator(
            id="id",
            user_id=DeleteApiNotesIdCollaboratorsRequestUserIdOne.SELF,
        )
        """
        _response = self._raw_client.remove_a_collaborator(id, user_id=user_id, request_options=request_options)
        return _response.data


class AsyncCollaborationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCollaborationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCollaborationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCollaborationClient
        """
        return self._raw_client

    async def list_collaborators(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Collaborator]:
        """
        Returns all collaborators for a note. Requires access (owner or collaborator).

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Collaborator]
            Collaborator list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.collaboration.list_collaborators(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_collaborators(id, request_options=request_options)
        return _response.data

    async def add_a_collaborator(
        self, id: str, *, user_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Collaborator]:
        """
        Owner-only. Adds a user as collaborator on the note.

        Parameters
        ----------
        id : str

        user_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Collaborator]
            Collaborator added, returns updated list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.collaboration.add_a_collaborator(
                id="id",
                user_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_a_collaborator(id, user_id=user_id, request_options=request_options)
        return _response.data

    async def remove_a_collaborator(
        self,
        id: str,
        *,
        user_id: DeleteApiNotesIdCollaboratorsRequestUserId,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Success:
        """
        Owner can remove anyone. Collaborator can only remove self (leave). Use `userId=self` to leave.

        Parameters
        ----------
        id : str

        user_id : DeleteApiNotesIdCollaboratorsRequestUserId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Collaborator removed

        Examples
        --------
        import asyncio

        from fern.collaboration import DeleteApiNotesIdCollaboratorsRequestUserIdOne

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.collaboration.remove_a_collaborator(
                id="id",
                user_id=DeleteApiNotesIdCollaboratorsRequestUserIdOne.SELF,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_a_collaborator(id, user_id=user_id, request_options=request_options)
        return _response.data
