

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.invite import Invite
from ..types.invite_delete_response import InviteDeleteResponse
from ..types.invite_list_response import InviteListResponse
from .raw_client import AsyncRawInvitesClient, RawInvitesClient
from .types.invite_request_projects_item import InviteRequestProjectsItem
from .types.invite_request_role import InviteRequestRole


OMIT = typing.cast(typing.Any, ...)


class InvitesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInvitesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInvitesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInvitesClient
        """
        return self._raw_client

    def list_invites(
        self,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InviteListResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteListResponse
            Invites listed successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.invites.list_invites()
        """
        _response = self._raw_client.list_invites(limit=limit, after=after, request_options=request_options)
        return _response.data

    def invite_user(
        self,
        *,
        email: str,
        role: InviteRequestRole,
        projects: typing.Optional[typing.Sequence[InviteRequestProjectsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Invite:
        """
        Parameters
        ----------
        email : str
            Send an email to this address

        role : InviteRequestRole
            `owner` or `reader`

        projects : typing.Optional[typing.Sequence[InviteRequestProjectsItem]]
            An array of projects to which membership is granted at the same time the org invite is accepted. If omitted, the user will be invited to the default project for compatibility with legacy behavior.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Invite
            User invited successfully.

        Examples
        --------
        from fern.invites import InviteRequestRole

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.invites.invite_user(
            email="email",
            role=InviteRequestRole.READER,
        )
        """
        _response = self._raw_client.invite_user(
            email=email, role=role, projects=projects, request_options=request_options
        )
        return _response.data

    def retrieve_invite(self, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Invite:
        """
        Parameters
        ----------
        invite_id : str
            The ID of the invite to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Invite
            Invite retrieved successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.invites.retrieve_invite(
            invite_id="invite_id",
        )
        """
        _response = self._raw_client.retrieve_invite(invite_id, request_options=request_options)
        return _response.data

    def delete_invite(
        self, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InviteDeleteResponse:
        """
        Parameters
        ----------
        invite_id : str
            The ID of the invite to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteDeleteResponse
            Invite deleted successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.invites.delete_invite(
            invite_id="invite_id",
        )
        """
        _response = self._raw_client.delete_invite(invite_id, request_options=request_options)
        return _response.data


class AsyncInvitesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInvitesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInvitesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInvitesClient
        """
        return self._raw_client

    async def list_invites(
        self,
        *,
        limit: typing.Optional[int] = None,
        after: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InviteListResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteListResponse
            Invites listed successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.invites.list_invites()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_invites(limit=limit, after=after, request_options=request_options)
        return _response.data

    async def invite_user(
        self,
        *,
        email: str,
        role: InviteRequestRole,
        projects: typing.Optional[typing.Sequence[InviteRequestProjectsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Invite:
        """
        Parameters
        ----------
        email : str
            Send an email to this address

        role : InviteRequestRole
            `owner` or `reader`

        projects : typing.Optional[typing.Sequence[InviteRequestProjectsItem]]
            An array of projects to which membership is granted at the same time the org invite is accepted. If omitted, the user will be invited to the default project for compatibility with legacy behavior.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Invite
            User invited successfully.

        Examples
        --------
        import asyncio

        from fern.invites import InviteRequestRole

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.invites.invite_user(
                email="email",
                role=InviteRequestRole.READER,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.invite_user(
            email=email, role=role, projects=projects, request_options=request_options
        )
        return _response.data

    async def retrieve_invite(
        self, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Invite:
        """
        Parameters
        ----------
        invite_id : str
            The ID of the invite to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Invite
            Invite retrieved successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.invites.retrieve_invite(
                invite_id="invite_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_invite(invite_id, request_options=request_options)
        return _response.data

    async def delete_invite(
        self, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InviteDeleteResponse:
        """
        Parameters
        ----------
        invite_id : str
            The ID of the invite to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteDeleteResponse
            Invite deleted successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.invites.delete_invite(
                invite_id="invite_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_invite(invite_id, request_options=request_options)
        return _response.data
