

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.organization_membership import OrganizationMembership
from ..types.organization_memberships import OrganizationMemberships
from .raw_client import AsyncRawOrganizationMembershipsClient, RawOrganizationMembershipsClient


OMIT = typing.cast(typing.Any, ...)


class OrganizationMembershipsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOrganizationMembershipsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOrganizationMembershipsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOrganizationMembershipsClient
        """
        return self._raw_client

    def organization_memberships_get_all_members(
        self,
        organization_id: str,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationMemberships:
        """
        Retrieves all user memberships for the given organization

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

        order_by : typing.Optional[str]
            Sorts organizations memberships by phone_number, email_address, created_at, first_name, last_name or username.
            By prepending one of those values with + or -,
            we can choose to sort in ascending (ASC) or descending (DESC) order."

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationMemberships
            A list of organization memberships

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_memberships.organization_memberships_get_all_members(
            organization_id="organization_id",
        )
        """
        _response = self._raw_client.organization_memberships_get_all_members(
            organization_id, limit=limit, offset=offset, order_by=order_by, request_options=request_options
        )
        return _response.data

    def organization_memberships_add_user_to_organization(
        self, organization_id: str, *, user_id: str, role: str, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationMembership:
        """
        Adds a user as a member to the given organization.
        Only users in the same instance as the organization can be added as members.

        Parameters
        ----------
        organization_id : str
            The ID of the organization where the new membership will be created

        user_id : str
            The ID of the user that will be added as a member in the organization.
            The user needs to exist in the same instance as the organization and must not be a member of the given organization already.

        role : str
            The role that the new member will have in the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationMembership
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_memberships.organization_memberships_add_user_to_organization(
            organization_id="organization_id",
            user_id="user_id",
            role="role",
        )
        """
        _response = self._raw_client.organization_memberships_add_user_to_organization(
            organization_id, user_id=user_id, role=role, request_options=request_options
        )
        return _response.data

    def organization_memberships_remove_user_from_organization(
        self, organization_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationMembership:
        """
        Removes the given membership from the organization

        Parameters
        ----------
        organization_id : str
            The ID of the organization the membership belongs to

        user_id : str
            The ID of the user that this membership belongs to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationMembership
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_memberships.organization_memberships_remove_user_from_organization(
            organization_id="organization_id",
            user_id="user_id",
        )
        """
        _response = self._raw_client.organization_memberships_remove_user_from_organization(
            organization_id, user_id, request_options=request_options
        )
        return _response.data

    def organization_memberships_update_membership_properties(
        self, organization_id: str, user_id: str, *, role: str, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationMembership:
        """
        Updates the properties of an existing organization membership

        Parameters
        ----------
        organization_id : str
            The ID of the organization the membership belongs to

        user_id : str
            The ID of the user that this membership belongs to

        role : str
            The new role of the given membership.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationMembership
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_memberships.organization_memberships_update_membership_properties(
            organization_id="organization_id",
            user_id="user_id",
            role="role",
        )
        """
        _response = self._raw_client.organization_memberships_update_membership_properties(
            organization_id, user_id, role=role, request_options=request_options
        )
        return _response.data

    def organization_memberships_update_membership_metadata(
        self,
        organization_id: str,
        user_id: str,
        *,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationMembership:
        """
        Update an organization membership's metadata attributes by merging existing values with the provided parameters.
        Metadata values will be updated via a deep merge. Deep means that any nested JSON objects will be merged as well.
        You can remove metadata keys at any level by setting their value to `null`.

        Parameters
        ----------
        organization_id : str
            The ID of the organization the membership belongs to

        user_id : str
            The ID of the user that this membership belongs to

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the organization membership, that is visible to both your frontend and backend.
            The new object will be merged with the existing value.

        private_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the organization membership that is only visible to your backend.
            The new object will be merged with the existing value.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationMembership
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_memberships.organization_memberships_update_membership_metadata(
            organization_id="organization_id",
            user_id="user_id",
        )
        """
        _response = self._raw_client.organization_memberships_update_membership_metadata(
            organization_id,
            user_id,
            public_metadata=public_metadata,
            private_metadata=private_metadata,
            request_options=request_options,
        )
        return _response.data


class AsyncOrganizationMembershipsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOrganizationMembershipsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOrganizationMembershipsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOrganizationMembershipsClient
        """
        return self._raw_client

    async def organization_memberships_get_all_members(
        self,
        organization_id: str,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationMemberships:
        """
        Retrieves all user memberships for the given organization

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

        order_by : typing.Optional[str]
            Sorts organizations memberships by phone_number, email_address, created_at, first_name, last_name or username.
            By prepending one of those values with + or -,
            we can choose to sort in ascending (ASC) or descending (DESC) order."

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationMemberships
            A list of organization memberships

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_memberships.organization_memberships_get_all_members(
                organization_id="organization_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organization_memberships_get_all_members(
            organization_id, limit=limit, offset=offset, order_by=order_by, request_options=request_options
        )
        return _response.data

    async def organization_memberships_add_user_to_organization(
        self, organization_id: str, *, user_id: str, role: str, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationMembership:
        """
        Adds a user as a member to the given organization.
        Only users in the same instance as the organization can be added as members.

        Parameters
        ----------
        organization_id : str
            The ID of the organization where the new membership will be created

        user_id : str
            The ID of the user that will be added as a member in the organization.
            The user needs to exist in the same instance as the organization and must not be a member of the given organization already.

        role : str
            The role that the new member will have in the organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationMembership
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_memberships.organization_memberships_add_user_to_organization(
                organization_id="organization_id",
                user_id="user_id",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organization_memberships_add_user_to_organization(
            organization_id, user_id=user_id, role=role, request_options=request_options
        )
        return _response.data

    async def organization_memberships_remove_user_from_organization(
        self, organization_id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationMembership:
        """
        Removes the given membership from the organization

        Parameters
        ----------
        organization_id : str
            The ID of the organization the membership belongs to

        user_id : str
            The ID of the user that this membership belongs to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationMembership
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_memberships.organization_memberships_remove_user_from_organization(
                organization_id="organization_id",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organization_memberships_remove_user_from_organization(
            organization_id, user_id, request_options=request_options
        )
        return _response.data

    async def organization_memberships_update_membership_properties(
        self, organization_id: str, user_id: str, *, role: str, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationMembership:
        """
        Updates the properties of an existing organization membership

        Parameters
        ----------
        organization_id : str
            The ID of the organization the membership belongs to

        user_id : str
            The ID of the user that this membership belongs to

        role : str
            The new role of the given membership.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationMembership
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_memberships.organization_memberships_update_membership_properties(
                organization_id="organization_id",
                user_id="user_id",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organization_memberships_update_membership_properties(
            organization_id, user_id, role=role, request_options=request_options
        )
        return _response.data

    async def organization_memberships_update_membership_metadata(
        self,
        organization_id: str,
        user_id: str,
        *,
        public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        private_metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrganizationMembership:
        """
        Update an organization membership's metadata attributes by merging existing values with the provided parameters.
        Metadata values will be updated via a deep merge. Deep means that any nested JSON objects will be merged as well.
        You can remove metadata keys at any level by setting their value to `null`.

        Parameters
        ----------
        organization_id : str
            The ID of the organization the membership belongs to

        user_id : str
            The ID of the user that this membership belongs to

        public_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the organization membership, that is visible to both your frontend and backend.
            The new object will be merged with the existing value.

        private_metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata saved on the organization membership that is only visible to your backend.
            The new object will be merged with the existing value.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationMembership
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_memberships.organization_memberships_update_membership_metadata(
                organization_id="organization_id",
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organization_memberships_update_membership_metadata(
            organization_id,
            user_id,
            public_metadata=public_metadata,
            private_metadata=private_metadata,
            request_options=request_options,
        )
        return _response.data
