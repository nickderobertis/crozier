

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.organization_invitation import OrganizationInvitation
from ..types.organization_invitations import OrganizationInvitations
from ..types.organization_invitations_bulk_create_and_send_request import (
    OrganizationInvitationsBulkCreateAndSendRequest,
)
from .raw_client import AsyncRawOrganizationInvitationsClient, RawOrganizationInvitationsClient
from .types.organization_invitations_list_request_status import OrganizationInvitationsListRequestStatus


OMIT = typing.cast(typing.Any, ...)


class OrganizationInvitationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOrganizationInvitationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOrganizationInvitationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOrganizationInvitationsClient
        """
        return self._raw_client

    def organization_invitations_list(
        self,
        organization_id: str,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        status: typing.Optional[OrganizationInvitationsListRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationInvitations:
        """
        This request returns the list of organization invitations.
        Results can be paginated using the optional `limit` and `offset` query parameters.
        You can filter them by providing the 'status' query parameter, that accepts multiple values.
        The organization invitations are ordered by descending creation date.
        Most recent invitations will be returned first.
        Any invitations created as a result of an Organization Domain are not included in the results.

        Parameters
        ----------
        organization_id : str
            The organization ID.

        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        status : typing.Optional[OrganizationInvitationsListRequestStatus]
            Filter organization invitations based on their status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationInvitations
            A list of organization invitations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_invitations.organization_invitations_list(
            organization_id="organization_id",
        )
        """
        _response = self._raw_client.organization_invitations_list(
            organization_id, limit=limit, offset=offset, status=status, request_options=request_options
        )
        return _response.data

    def organization_invitations_create_and_send(
        self,
        organization_id: str,
        *,
        email_address: str,
        inviter_user_id: str,
        role: str,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        redirect_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationInvitation:
        """
        Creates a new organization invitation and sends an email to the provided `email_address` with a link to accept the invitation and join the organization.
        You can specify the `role` for the invited organization member.

        New organization invitations get a "pending" status until they are revoked by an organization administrator or accepted by the invitee.

        The request body supports passing an optional `redirect_url` parameter.
        When the invited user clicks the link to accept the invitation, they will be redirected to the URL provided.
        Use this parameter to implement a custom invitation acceptance flow.

        You must specify the ID of the user that will send the invitation with the `inviter_user_id` parameter.
        That user must be a member with administrator privileges in the organization.
        Only "admin" members can create organization invitations.

        You can optionally provide public and private metadata for the organization invitation.
        The public metadata are visible by both the Frontend and the Backend whereas the private ones only by the Backend.
        When the organization invitation is accepted, the metadata will be transferred to the newly created organization membership.

        Parameters
        ----------
        organization_id : str
            The ID of the organization for which to send the invitation

        email_address : str
            The email address of the new member that is going to be invited to the organization

        inviter_user_id : str
            The ID of the user that invites the new member to the organization.
            Must be an administrator in the organization.

        role : str
            The role of the new member in the organization

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the organization invitation, read-only from the Frontend API and fully accessible (read/write) from the Backend API.

        private_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the organization invitation, fully accessible (read/write) from the Backend API but not visible from the Frontend API.

        redirect_url : typing.Optional[str]
            Optional URL that the invitee will be redirected to once they accept the invitation by clicking the join link in the invitation email.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationInvitation
            An organization invitation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_invitations.organization_invitations_create_and_send(
            organization_id="organization_id",
            email_address="email_address",
            inviter_user_id="inviter_user_id",
            role="role",
        )
        """
        _response = self._raw_client.organization_invitations_create_and_send(
            organization_id,
            email_address=email_address,
            inviter_user_id=inviter_user_id,
            role=role,
            public_metadata=public_metadata,
            private_metadata=private_metadata,
            redirect_url=redirect_url,
            request_options=request_options,
        )
        return _response.data

    def organization_invitations_bulk_create_and_send(
        self,
        organization_id: str,
        *,
        request: OrganizationInvitationsBulkCreateAndSendRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationInvitations:
        """
        Creates new organization invitations in bulk and sends out emails to the provided email addresses with a link to accept the invitation and join the organization.
        You can specify a different `role` for each invited organization member.
        New organization invitations get a "pending" status until they are revoked by an organization administrator or accepted by the invitee.
        The request body supports passing an optional `redirect_url` parameter for each invitation.
        When the invited user clicks the link to accept the invitation, they will be redirected to the provided URL.
        Use this parameter to implement a custom invitation acceptance flow.
        You must specify the ID of the user that will send the invitation with the `inviter_user_id` parameter. Each invitation
        can have a different inviter user.
        Inviter users must be members with administrator privileges in the organization.
        Only "admin" members can create organization invitations.
        You can optionally provide public and private metadata for each organization invitation. The public metadata are visible
        by both the Frontend and the Backend, whereas the private metadata are only visible by the Backend.
        When the organization invitation is accepted, the metadata will be transferred to the newly created organization membership.

        Parameters
        ----------
        organization_id : str
            The organization ID.

        request : OrganizationInvitationsBulkCreateAndSendRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationInvitations
            A list of organization invitations

        Examples
        --------
        from fern import FernApi, OrganizationInvitationsBulkCreateAndSendRequestItem

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_invitations.organization_invitations_bulk_create_and_send(
            organization_id="organization_id",
            request=[
                OrganizationInvitationsBulkCreateAndSendRequestItem(
                    email_address="email_address",
                    inviter_user_id="inviter_user_id",
                    role="role",
                )
            ],
        )
        """
        _response = self._raw_client.organization_invitations_bulk_create_and_send(
            organization_id, request=request, request_options=request_options
        )
        return _response.data

    def organization_invitations_list_pending(
        self,
        organization_id: str,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationInvitations:
        """
        This request returns the list of organization invitations with "pending" status.
        These are the organization invitations that can still be used to join the organization, but have not been accepted by the invited user yet.
        Results can be paginated using the optional `limit` and `offset` query parameters.
        The organization invitations are ordered by descending creation date.
        Most recent invitations will be returned first.
        Any invitations created as a result of an Organization Domain are not included in the results.

        Parameters
        ----------
        organization_id : str
            The organization ID.

        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationInvitations
            A list of organization invitations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_invitations.organization_invitations_list_pending(
            organization_id="organization_id",
        )
        """
        _response = self._raw_client.organization_invitations_list_pending(
            organization_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def organization_invitations_get_by_id(
        self, organization_id: str, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationInvitation:
        """
        Use this request to get an existing organization invitation by ID.

        Parameters
        ----------
        organization_id : str
            The organization ID.

        invitation_id : str
            The organization invitation ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationInvitation
            An organization invitation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_invitations.organization_invitations_get_by_id(
            organization_id="organization_id",
            invitation_id="invitation_id",
        )
        """
        _response = self._raw_client.organization_invitations_get_by_id(
            organization_id, invitation_id, request_options=request_options
        )
        return _response.data

    def organization_invitations_revoke_invitation(
        self,
        organization_id: str,
        invitation_id: str,
        *,
        requesting_user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationInvitation:
        """
        Use this request to revoke a previously issued organization invitation.
        Revoking an organization invitation makes it invalid; the invited user will no longer be able to join the organization with the revoked invitation.
        Only organization invitations with "pending" status can be revoked.
        The request needs the `requesting_user_id` parameter to specify the user which revokes the invitation.
        Only users with "admin" role can revoke invitations.

        Parameters
        ----------
        organization_id : str
            The organization ID.

        invitation_id : str
            The organization invitation ID.

        requesting_user_id : str
            The ID of the user that revokes the invitation.
            Must be an administrator in the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationInvitation
            An organization invitation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_invitations.organization_invitations_revoke_invitation(
            organization_id="organization_id",
            invitation_id="invitation_id",
            requesting_user_id="requesting_user_id",
        )
        """
        _response = self._raw_client.organization_invitations_revoke_invitation(
            organization_id, invitation_id, requesting_user_id=requesting_user_id, request_options=request_options
        )
        return _response.data


class AsyncOrganizationInvitationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOrganizationInvitationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOrganizationInvitationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOrganizationInvitationsClient
        """
        return self._raw_client

    async def organization_invitations_list(
        self,
        organization_id: str,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        status: typing.Optional[OrganizationInvitationsListRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationInvitations:
        """
        This request returns the list of organization invitations.
        Results can be paginated using the optional `limit` and `offset` query parameters.
        You can filter them by providing the 'status' query parameter, that accepts multiple values.
        The organization invitations are ordered by descending creation date.
        Most recent invitations will be returned first.
        Any invitations created as a result of an Organization Domain are not included in the results.

        Parameters
        ----------
        organization_id : str
            The organization ID.

        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        status : typing.Optional[OrganizationInvitationsListRequestStatus]
            Filter organization invitations based on their status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationInvitations
            A list of organization invitations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_invitations.organization_invitations_list(
                organization_id="organization_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organization_invitations_list(
            organization_id, limit=limit, offset=offset, status=status, request_options=request_options
        )
        return _response.data

    async def organization_invitations_create_and_send(
        self,
        organization_id: str,
        *,
        email_address: str,
        inviter_user_id: str,
        role: str,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        redirect_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationInvitation:
        """
        Creates a new organization invitation and sends an email to the provided `email_address` with a link to accept the invitation and join the organization.
        You can specify the `role` for the invited organization member.

        New organization invitations get a "pending" status until they are revoked by an organization administrator or accepted by the invitee.

        The request body supports passing an optional `redirect_url` parameter.
        When the invited user clicks the link to accept the invitation, they will be redirected to the URL provided.
        Use this parameter to implement a custom invitation acceptance flow.

        You must specify the ID of the user that will send the invitation with the `inviter_user_id` parameter.
        That user must be a member with administrator privileges in the organization.
        Only "admin" members can create organization invitations.

        You can optionally provide public and private metadata for the organization invitation.
        The public metadata are visible by both the Frontend and the Backend whereas the private ones only by the Backend.
        When the organization invitation is accepted, the metadata will be transferred to the newly created organization membership.

        Parameters
        ----------
        organization_id : str
            The ID of the organization for which to send the invitation

        email_address : str
            The email address of the new member that is going to be invited to the organization

        inviter_user_id : str
            The ID of the user that invites the new member to the organization.
            Must be an administrator in the organization.

        role : str
            The role of the new member in the organization

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the organization invitation, read-only from the Frontend API and fully accessible (read/write) from the Backend API.

        private_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the organization invitation, fully accessible (read/write) from the Backend API but not visible from the Frontend API.

        redirect_url : typing.Optional[str]
            Optional URL that the invitee will be redirected to once they accept the invitation by clicking the join link in the invitation email.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationInvitation
            An organization invitation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_invitations.organization_invitations_create_and_send(
                organization_id="organization_id",
                email_address="email_address",
                inviter_user_id="inviter_user_id",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organization_invitations_create_and_send(
            organization_id,
            email_address=email_address,
            inviter_user_id=inviter_user_id,
            role=role,
            public_metadata=public_metadata,
            private_metadata=private_metadata,
            redirect_url=redirect_url,
            request_options=request_options,
        )
        return _response.data

    async def organization_invitations_bulk_create_and_send(
        self,
        organization_id: str,
        *,
        request: OrganizationInvitationsBulkCreateAndSendRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationInvitations:
        """
        Creates new organization invitations in bulk and sends out emails to the provided email addresses with a link to accept the invitation and join the organization.
        You can specify a different `role` for each invited organization member.
        New organization invitations get a "pending" status until they are revoked by an organization administrator or accepted by the invitee.
        The request body supports passing an optional `redirect_url` parameter for each invitation.
        When the invited user clicks the link to accept the invitation, they will be redirected to the provided URL.
        Use this parameter to implement a custom invitation acceptance flow.
        You must specify the ID of the user that will send the invitation with the `inviter_user_id` parameter. Each invitation
        can have a different inviter user.
        Inviter users must be members with administrator privileges in the organization.
        Only "admin" members can create organization invitations.
        You can optionally provide public and private metadata for each organization invitation. The public metadata are visible
        by both the Frontend and the Backend, whereas the private metadata are only visible by the Backend.
        When the organization invitation is accepted, the metadata will be transferred to the newly created organization membership.

        Parameters
        ----------
        organization_id : str
            The organization ID.

        request : OrganizationInvitationsBulkCreateAndSendRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationInvitations
            A list of organization invitations

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            OrganizationInvitationsBulkCreateAndSendRequestItem,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_invitations.organization_invitations_bulk_create_and_send(
                organization_id="organization_id",
                request=[
                    OrganizationInvitationsBulkCreateAndSendRequestItem(
                        email_address="email_address",
                        inviter_user_id="inviter_user_id",
                        role="role",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organization_invitations_bulk_create_and_send(
            organization_id, request=request, request_options=request_options
        )
        return _response.data

    async def organization_invitations_list_pending(
        self,
        organization_id: str,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationInvitations:
        """
        This request returns the list of organization invitations with "pending" status.
        These are the organization invitations that can still be used to join the organization, but have not been accepted by the invited user yet.
        Results can be paginated using the optional `limit` and `offset` query parameters.
        The organization invitations are ordered by descending creation date.
        Most recent invitations will be returned first.
        Any invitations created as a result of an Organization Domain are not included in the results.

        Parameters
        ----------
        organization_id : str
            The organization ID.

        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationInvitations
            A list of organization invitations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_invitations.organization_invitations_list_pending(
                organization_id="organization_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organization_invitations_list_pending(
            organization_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def organization_invitations_get_by_id(
        self, organization_id: str, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationInvitation:
        """
        Use this request to get an existing organization invitation by ID.

        Parameters
        ----------
        organization_id : str
            The organization ID.

        invitation_id : str
            The organization invitation ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationInvitation
            An organization invitation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_invitations.organization_invitations_get_by_id(
                organization_id="organization_id",
                invitation_id="invitation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organization_invitations_get_by_id(
            organization_id, invitation_id, request_options=request_options
        )
        return _response.data

    async def organization_invitations_revoke_invitation(
        self,
        organization_id: str,
        invitation_id: str,
        *,
        requesting_user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationInvitation:
        """
        Use this request to revoke a previously issued organization invitation.
        Revoking an organization invitation makes it invalid; the invited user will no longer be able to join the organization with the revoked invitation.
        Only organization invitations with "pending" status can be revoked.
        The request needs the `requesting_user_id` parameter to specify the user which revokes the invitation.
        Only users with "admin" role can revoke invitations.

        Parameters
        ----------
        organization_id : str
            The organization ID.

        invitation_id : str
            The organization invitation ID.

        requesting_user_id : str
            The ID of the user that revokes the invitation.
            Must be an administrator in the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationInvitation
            An organization invitation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_invitations.organization_invitations_revoke_invitation(
                organization_id="organization_id",
                invitation_id="invitation_id",
                requesting_user_id="requesting_user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organization_invitations_revoke_invitation(
            organization_id, invitation_id, requesting_user_id=requesting_user_id, request_options=request_options
        )
        return _response.data
