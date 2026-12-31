

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawOrganizationsClient, RawOrganizationsClient
from .types.add_organization_member_response import AddOrganizationMemberResponse
from .types.create_organization_response import CreateOrganizationResponse
from .types.delete_organization_response import DeleteOrganizationResponse
from .types.get_organization_members_response import GetOrganizationMembersResponse
from .types.get_organization_response import GetOrganizationResponse
from .types.organizations_read_response_item import OrganizationsReadResponseItem
from .types.remove_organization_member_response import RemoveOrganizationMemberResponse
from .types.update_organization_member_role_response import UpdateOrganizationMemberRoleResponse


OMIT = typing.cast(typing.Any, ...)


class OrganizationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOrganizationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOrganizationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOrganizationsClient
        """
        return self._raw_client

    def read(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[OrganizationsReadResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[OrganizationsReadResponseItem]
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.organizations.read()
        """
        _response = self._raw_client.read(request_options=request_options)
        return _response.data

    def create_organization(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateOrganizationResponse:
        """
        Create a new organization.

        Parameters
        ----------
        name : str
            Name of the new organization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateOrganizationResponse
            Successfully created a new organization

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.organizations.create_organization(
            name="name",
        )
        """
        _response = self._raw_client.create_organization(name=name, request_options=request_options)
        return _response.data

    def get_organization(
        self, org_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetOrganizationResponse:
        """
        Get a organization.

        Parameters
        ----------
        org_id : str
            The unique identifier of the organization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOrganizationResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.organizations.get_organization(
            org_id="org_id",
        )
        """
        _response = self._raw_client.get_organization(org_id, request_options=request_options)
        return _response.data

    def delete_organization(
        self, org_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteOrganizationResponse:
        """
        Delete an organization by its ID.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteOrganizationResponse
            Organization deleted successfully!

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.organizations.delete_organization(
            org_id="org_id",
        )
        """
        _response = self._raw_client.delete_organization(org_id, request_options=request_options)
        return _response.data

    def get_organization_members(
        self, org_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetOrganizationMembersResponse:
        """
        Retrieve a list of members for a specific organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOrganizationMembersResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.organizations.get_organization_members(
            org_id="org_id",
        )
        """
        _response = self._raw_client.get_organization_members(org_id, request_options=request_options)
        return _response.data

    def add_organization_member(
        self, org_id: str, *, username: str, role: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AddOrganizationMemberResponse:
        """
        Add a new member to a specific organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        username : str
            Username of the member to be added

        role : str
            Role of the member in the organization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddOrganizationMemberResponse
            Member added successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.organizations.add_organization_member(
            org_id="org_id",
            username="username",
            role="role",
        )
        """
        _response = self._raw_client.add_organization_member(
            org_id, username=username, role=role, request_options=request_options
        )
        return _response.data

    def update_organization_member_role(
        self, org_id: str, *, username: str, role: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateOrganizationMemberRoleResponse:
        """
        Update the role of an existing member in a specific organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        username : str
            Username of the member whose role is to be updated

        role : str
            New role of the member in the organization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateOrganizationMemberRoleResponse
            User role updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.organizations.update_organization_member_role(
            org_id="org_id",
            username="username",
            role="role",
        )
        """
        _response = self._raw_client.update_organization_member_role(
            org_id, username=username, role=role, request_options=request_options
        )
        return _response.data

    def remove_organization_member(
        self, org_id: str, *, username: str, request_options: typing.Optional[RequestOptions] = None
    ) -> RemoveOrganizationMemberResponse:
        """
        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        username : str
            Username of the member to be removed

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RemoveOrganizationMemberResponse
            Member removed successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.organizations.remove_organization_member(
            org_id="org_id",
            username="username",
        )
        """
        _response = self._raw_client.remove_organization_member(
            org_id, username=username, request_options=request_options
        )
        return _response.data


class AsyncOrganizationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOrganizationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOrganizationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOrganizationsClient
        """
        return self._raw_client

    async def read(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[OrganizationsReadResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[OrganizationsReadResponseItem]
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.organizations.read()


        asyncio.run(main())
        """
        _response = await self._raw_client.read(request_options=request_options)
        return _response.data

    async def create_organization(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateOrganizationResponse:
        """
        Create a new organization.

        Parameters
        ----------
        name : str
            Name of the new organization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateOrganizationResponse
            Successfully created a new organization

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.organizations.create_organization(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_organization(name=name, request_options=request_options)
        return _response.data

    async def get_organization(
        self, org_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetOrganizationResponse:
        """
        Get a organization.

        Parameters
        ----------
        org_id : str
            The unique identifier of the organization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOrganizationResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.organizations.get_organization(
                org_id="org_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_organization(org_id, request_options=request_options)
        return _response.data

    async def delete_organization(
        self, org_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteOrganizationResponse:
        """
        Delete an organization by its ID.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteOrganizationResponse
            Organization deleted successfully!

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.organizations.delete_organization(
                org_id="org_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_organization(org_id, request_options=request_options)
        return _response.data

    async def get_organization_members(
        self, org_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetOrganizationMembersResponse:
        """
        Retrieve a list of members for a specific organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOrganizationMembersResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.organizations.get_organization_members(
                org_id="org_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_organization_members(org_id, request_options=request_options)
        return _response.data

    async def add_organization_member(
        self, org_id: str, *, username: str, role: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AddOrganizationMemberResponse:
        """
        Add a new member to a specific organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        username : str
            Username of the member to be added

        role : str
            Role of the member in the organization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddOrganizationMemberResponse
            Member added successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.organizations.add_organization_member(
                org_id="org_id",
                username="username",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_organization_member(
            org_id, username=username, role=role, request_options=request_options
        )
        return _response.data

    async def update_organization_member_role(
        self, org_id: str, *, username: str, role: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateOrganizationMemberRoleResponse:
        """
        Update the role of an existing member in a specific organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        username : str
            Username of the member whose role is to be updated

        role : str
            New role of the member in the organization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateOrganizationMemberRoleResponse
            User role updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.organizations.update_organization_member_role(
                org_id="org_id",
                username="username",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_organization_member_role(
            org_id, username=username, role=role, request_options=request_options
        )
        return _response.data

    async def remove_organization_member(
        self, org_id: str, *, username: str, request_options: typing.Optional[RequestOptions] = None
    ) -> RemoveOrganizationMemberResponse:
        """
        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        username : str
            Username of the member to be removed

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RemoveOrganizationMemberResponse
            Member removed successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.organizations.remove_organization_member(
                org_id="org_id",
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_organization_member(
            org_id, username=username, request_options=request_options
        )
        return _response.data
