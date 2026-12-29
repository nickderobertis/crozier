

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.invitation import Invitation
from ..types.invitations_list_all_non_revoked_response import InvitationsListAllNonRevokedResponse
from ..types.invitations_revoke_invitation_response import InvitationsRevokeInvitationResponse
from .raw_client import AsyncRawInvitationsClient, RawInvitationsClient
from .types.invitations_list_all_non_revoked_request_status import InvitationsListAllNonRevokedRequestStatus


OMIT = typing.cast(typing.Any, ...)


class InvitationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInvitationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInvitationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInvitationsClient
        """
        return self._raw_client

    def listallnonrevoked(
        self,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        status: typing.Optional[InvitationsListAllNonRevokedRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InvitationsListAllNonRevokedResponse:
        """
        Returns all non-revoked invitations for your application, sorted by creation date

        Parameters
        ----------
        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        status : typing.Optional[InvitationsListAllNonRevokedRequestStatus]
            Filter invitations based on their status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InvitationsListAllNonRevokedResponse
            List of invitations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.invitations.listallnonrevoked()
        """
        _response = self._raw_client.listallnonrevoked(
            limit=limit, offset=offset, status=status, request_options=request_options
        )
        return _response.data

    def createnewinvitation(
        self,
        *,
        email_address: str,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        redirect_url: typing.Optional[str] = OMIT,
        notify: typing.Optional[bool] = OMIT,
        ignore_existing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Invitation:
        """
        Creates a new invitation for the given email address and sends the invitation email.
        Keep in mind that you cannot create an invitation if there is already one for the given email address.
        Also, trying to create an invitation for an email address that already exists in your application will result to an error.

        Parameters
        ----------
        email_address : str
            The email address the invitation will be sent to

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata that will be attached to the newly created invitation.
            The value of this property should be a well-formed JSON object.
            Once the user accepts the invitation and signs up, these metadata will end up in the user's public metadata.

        redirect_url : typing.Optional[str]
            Optional URL which specifies where to redirect the user once they click the invitation link.
            This is only required if you have implemented a [custom flow](https://clerk.com/docs/authentication/invitations#custom-flow) and you're not using Clerk Hosted Pages or Clerk Components.

        notify : typing.Optional[bool]
            Optional flag which denotes whether an email invitation should be sent to the given email address.
            Defaults to true.

        ignore_existing : typing.Optional[bool]
            Whether an invitation should be created if there is already an existing invitation for this email address, or it's claimed by another user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Invitation
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.invitations.createnewinvitation(
            email_address="email_address",
        )
        """
        _response = self._raw_client.createnewinvitation(
            email_address=email_address,
            public_metadata=public_metadata,
            redirect_url=redirect_url,
            notify=notify,
            ignore_existing=ignore_existing,
            request_options=request_options,
        )
        return _response.data

    def revokeinvitation(
        self, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InvitationsRevokeInvitationResponse:
        """
        Revokes the given invitation.
        Revoking an invitation will prevent the user from using the invitation link that was sent to them.
        However, it doesn't prevent the user from signing up if they follow the sign up flow.
        Only active (i.e. non-revoked) invitations can be revoked.

        Parameters
        ----------
        invitation_id : str
            The ID of the invitation to be revoked

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InvitationsRevokeInvitationResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.invitations.revokeinvitation(
            invitation_id="invitation_id",
        )
        """
        _response = self._raw_client.revokeinvitation(invitation_id, request_options=request_options)
        return _response.data


class AsyncInvitationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInvitationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInvitationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInvitationsClient
        """
        return self._raw_client

    async def listallnonrevoked(
        self,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        status: typing.Optional[InvitationsListAllNonRevokedRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> InvitationsListAllNonRevokedResponse:
        """
        Returns all non-revoked invitations for your application, sorted by creation date

        Parameters
        ----------
        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        status : typing.Optional[InvitationsListAllNonRevokedRequestStatus]
            Filter invitations based on their status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InvitationsListAllNonRevokedResponse
            List of invitations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.invitations.listallnonrevoked()


        asyncio.run(main())
        """
        _response = await self._raw_client.listallnonrevoked(
            limit=limit, offset=offset, status=status, request_options=request_options
        )
        return _response.data

    async def createnewinvitation(
        self,
        *,
        email_address: str,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        redirect_url: typing.Optional[str] = OMIT,
        notify: typing.Optional[bool] = OMIT,
        ignore_existing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Invitation:
        """
        Creates a new invitation for the given email address and sends the invitation email.
        Keep in mind that you cannot create an invitation if there is already one for the given email address.
        Also, trying to create an invitation for an email address that already exists in your application will result to an error.

        Parameters
        ----------
        email_address : str
            The email address the invitation will be sent to

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata that will be attached to the newly created invitation.
            The value of this property should be a well-formed JSON object.
            Once the user accepts the invitation and signs up, these metadata will end up in the user's public metadata.

        redirect_url : typing.Optional[str]
            Optional URL which specifies where to redirect the user once they click the invitation link.
            This is only required if you have implemented a [custom flow](https://clerk.com/docs/authentication/invitations#custom-flow) and you're not using Clerk Hosted Pages or Clerk Components.

        notify : typing.Optional[bool]
            Optional flag which denotes whether an email invitation should be sent to the given email address.
            Defaults to true.

        ignore_existing : typing.Optional[bool]
            Whether an invitation should be created if there is already an existing invitation for this email address, or it's claimed by another user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Invitation
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.invitations.createnewinvitation(
                email_address="email_address",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createnewinvitation(
            email_address=email_address,
            public_metadata=public_metadata,
            redirect_url=redirect_url,
            notify=notify,
            ignore_existing=ignore_existing,
            request_options=request_options,
        )
        return _response.data

    async def revokeinvitation(
        self, invitation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InvitationsRevokeInvitationResponse:
        """
        Revokes the given invitation.
        Revoking an invitation will prevent the user from using the invitation link that was sent to them.
        However, it doesn't prevent the user from signing up if they follow the sign up flow.
        Only active (i.e. non-revoked) invitations can be revoked.

        Parameters
        ----------
        invitation_id : str
            The ID of the invitation to be revoked

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InvitationsRevokeInvitationResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.invitations.revokeinvitation(
                invitation_id="invitation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revokeinvitation(invitation_id, request_options=request_options)
        return _response.data
