

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.invite import Invite
from ..types.user_workspace_member import UserWorkspaceMember
from .raw_client import AsyncRawWorkspaceUsersClient, RawWorkspaceUsersClient
from .types.delete_open_workspaces_workspace_id_invites_invite_id_cancel_response import (
    DeleteOpenWorkspacesWorkspaceIdInvitesInviteIdCancelResponse,
)
from .types.delete_open_workspaces_workspace_id_users_user_id_remove_response import (
    DeleteOpenWorkspacesWorkspaceIdUsersUserIdRemoveResponse,
)
from .types.post_open_workspaces_workspace_id_invites_invite_id_resend_response import (
    PostOpenWorkspacesWorkspaceIdInvitesInviteIdResendResponse,
)
from .types.post_open_workspaces_workspace_id_users_add_request_role import (
    PostOpenWorkspacesWorkspaceIdUsersAddRequestRole,
)
from .types.put_open_workspaces_workspace_id_users_user_id_update_role_request_role import (
    PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole,
)


OMIT = typing.cast(typing.Any, ...)


class WorkspaceUsersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkspaceUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkspaceUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkspaceUsersClient
        """
        return self._raw_client

    def list_workspace_users(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UserWorkspaceMember]:
        """
        Requires `workspace-users-read`. Returns members with their role.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserWorkspaceMember]
            Successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_users.list_workspace_users(
            workspace_id="workspaceId",
        )
        """
        _response = self._raw_client.list_workspace_users(workspace_id, request_options=request_options)
        return _response.data

    def add_workspace_user(
        self,
        workspace_id: str,
        *,
        email: str,
        role: PostOpenWorkspacesWorkspaceIdUsersAddRequestRole,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Requires `workspace-users-write`. Add an existing user or send an invite if the email is unknown. Self-hosted Community instances are limited to 2 users total across the instance; adding or inviting more users requires a self-hosted Enterprise license.

        Parameters
        ----------
        workspace_id : str

        email : str

        role : PostOpenWorkspacesWorkspaceIdUsersAddRequestRole

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.workspace_users import (
            PostOpenWorkspacesWorkspaceIdUsersAddRequestRole,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_users.add_workspace_user(
            workspace_id="workspaceId",
            email="email",
            role=PostOpenWorkspacesWorkspaceIdUsersAddRequestRole.ADMIN,
        )
        """
        _response = self._raw_client.add_workspace_user(
            workspace_id, email=email, role=role, request_options=request_options
        )
        return _response.data

    def remove_workspace_user(
        self, workspace_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteOpenWorkspacesWorkspaceIdUsersUserIdRemoveResponse:
        """
        Requires `workspace-users-write`. Removes a specified user from the workspace.

        Parameters
        ----------
        workspace_id : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteOpenWorkspacesWorkspaceIdUsersUserIdRemoveResponse
            User removed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_users.remove_workspace_user(
            workspace_id="workspaceId",
            user_id="userId",
        )
        """
        _response = self._raw_client.remove_workspace_user(workspace_id, user_id, request_options=request_options)
        return _response.data

    def update_workspace_user_role(
        self,
        workspace_id: str,
        user_id: str,
        *,
        role: PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Requires `workspace-users-write`. Update a member's role.

        Parameters
        ----------
        workspace_id : str

        user_id : str

        role : PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole
            New role for the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.workspace_users import (
            PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_users.update_workspace_user_role(
            workspace_id="workspaceId",
            user_id="userId",
            role=PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole.ADMIN,
        )
        """
        _response = self._raw_client.update_workspace_user_role(
            workspace_id, user_id, role=role, request_options=request_options
        )
        return _response.data

    def leave_workspace(self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Allows the current user to leave the workspace. Requires `workspace-users-write`.

        Parameters
        ----------
        workspace_id : str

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
        client.workspace_users.leave_workspace(
            workspace_id="workspaceId",
        )
        """
        _response = self._raw_client.leave_workspace(workspace_id, request_options=request_options)
        return _response.data

    def list_workspace_invites(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Invite]:
        """
        Requires workspace admin access. Personal Access Tokens must include `workspaces-write` and belong to a workspace admin. Lists pending & accepted invites.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Invite]
            Successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_users.list_workspace_invites(
            workspace_id="workspaceId",
        )
        """
        _response = self._raw_client.list_workspace_invites(workspace_id, request_options=request_options)
        return _response.data

    def resend_workspace_invite(
        self, workspace_id: str, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostOpenWorkspacesWorkspaceIdInvitesInviteIdResendResponse:
        """
        Requires `workspace-users-write`. Resend the invitation email for a pending invite.

        Parameters
        ----------
        workspace_id : str

        invite_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostOpenWorkspacesWorkspaceIdInvitesInviteIdResendResponse
            Invite resent

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_users.resend_workspace_invite(
            workspace_id="workspaceId",
            invite_id="inviteId",
        )
        """
        _response = self._raw_client.resend_workspace_invite(workspace_id, invite_id, request_options=request_options)
        return _response.data

    def cancel_workspace_invite(
        self, workspace_id: str, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteOpenWorkspacesWorkspaceIdInvitesInviteIdCancelResponse:
        """
        Requires `workspace-users-write`. Delete a pending invite.

        Parameters
        ----------
        workspace_id : str

        invite_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteOpenWorkspacesWorkspaceIdInvitesInviteIdCancelResponse
            Invite canceled

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspace_users.cancel_workspace_invite(
            workspace_id="workspaceId",
            invite_id="inviteId",
        )
        """
        _response = self._raw_client.cancel_workspace_invite(workspace_id, invite_id, request_options=request_options)
        return _response.data


class AsyncWorkspaceUsersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkspaceUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkspaceUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkspaceUsersClient
        """
        return self._raw_client

    async def list_workspace_users(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UserWorkspaceMember]:
        """
        Requires `workspace-users-read`. Returns members with their role.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserWorkspaceMember]
            Successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_users.list_workspace_users(
                workspace_id="workspaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_workspace_users(workspace_id, request_options=request_options)
        return _response.data

    async def add_workspace_user(
        self,
        workspace_id: str,
        *,
        email: str,
        role: PostOpenWorkspacesWorkspaceIdUsersAddRequestRole,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Requires `workspace-users-write`. Add an existing user or send an invite if the email is unknown. Self-hosted Community instances are limited to 2 users total across the instance; adding or inviting more users requires a self-hosted Enterprise license.

        Parameters
        ----------
        workspace_id : str

        email : str

        role : PostOpenWorkspacesWorkspaceIdUsersAddRequestRole

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.workspace_users import (
            PostOpenWorkspacesWorkspaceIdUsersAddRequestRole,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_users.add_workspace_user(
                workspace_id="workspaceId",
                email="email",
                role=PostOpenWorkspacesWorkspaceIdUsersAddRequestRole.ADMIN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_workspace_user(
            workspace_id, email=email, role=role, request_options=request_options
        )
        return _response.data

    async def remove_workspace_user(
        self, workspace_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteOpenWorkspacesWorkspaceIdUsersUserIdRemoveResponse:
        """
        Requires `workspace-users-write`. Removes a specified user from the workspace.

        Parameters
        ----------
        workspace_id : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteOpenWorkspacesWorkspaceIdUsersUserIdRemoveResponse
            User removed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_users.remove_workspace_user(
                workspace_id="workspaceId",
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_workspace_user(workspace_id, user_id, request_options=request_options)
        return _response.data

    async def update_workspace_user_role(
        self,
        workspace_id: str,
        user_id: str,
        *,
        role: PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Requires `workspace-users-write`. Update a member's role.

        Parameters
        ----------
        workspace_id : str

        user_id : str

        role : PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole
            New role for the user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.workspace_users import (
            PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_users.update_workspace_user_role(
                workspace_id="workspaceId",
                user_id="userId",
                role=PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole.ADMIN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_workspace_user_role(
            workspace_id, user_id, role=role, request_options=request_options
        )
        return _response.data

    async def leave_workspace(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Allows the current user to leave the workspace. Requires `workspace-users-write`.

        Parameters
        ----------
        workspace_id : str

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
            await client.workspace_users.leave_workspace(
                workspace_id="workspaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.leave_workspace(workspace_id, request_options=request_options)
        return _response.data

    async def list_workspace_invites(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Invite]:
        """
        Requires workspace admin access. Personal Access Tokens must include `workspaces-write` and belong to a workspace admin. Lists pending & accepted invites.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Invite]
            Successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_users.list_workspace_invites(
                workspace_id="workspaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_workspace_invites(workspace_id, request_options=request_options)
        return _response.data

    async def resend_workspace_invite(
        self, workspace_id: str, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostOpenWorkspacesWorkspaceIdInvitesInviteIdResendResponse:
        """
        Requires `workspace-users-write`. Resend the invitation email for a pending invite.

        Parameters
        ----------
        workspace_id : str

        invite_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostOpenWorkspacesWorkspaceIdInvitesInviteIdResendResponse
            Invite resent

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_users.resend_workspace_invite(
                workspace_id="workspaceId",
                invite_id="inviteId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resend_workspace_invite(
            workspace_id, invite_id, request_options=request_options
        )
        return _response.data

    async def cancel_workspace_invite(
        self, workspace_id: str, invite_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteOpenWorkspacesWorkspaceIdInvitesInviteIdCancelResponse:
        """
        Requires `workspace-users-write`. Delete a pending invite.

        Parameters
        ----------
        workspace_id : str

        invite_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteOpenWorkspacesWorkspaceIdInvitesInviteIdCancelResponse
            Invite canceled

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspace_users.cancel_workspace_invite(
                workspace_id="workspaceId",
                invite_id="inviteId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_workspace_invite(
            workspace_id, invite_id, request_options=request_options
        )
        return _response.data
