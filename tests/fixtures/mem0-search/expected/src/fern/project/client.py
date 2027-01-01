

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawProjectClient, RawProjectClient
from .types.delete_project_member_response import DeleteProjectMemberResponse


class ProjectClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProjectClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProjectClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProjectClient
        """
        return self._raw_client

    def delete_project_member(
        self, org_id: str, project_id: str, *, username: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteProjectMemberResponse:
        """
        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project

        username : str
            Username of the member to be removed

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteProjectMemberResponse
            Member removed from the project successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.project.delete_project_member(
            org_id="org_id",
            project_id="project_id",
            username="username",
        )
        """
        _response = self._raw_client.delete_project_member(
            org_id, project_id, username=username, request_options=request_options
        )
        return _response.data


class AsyncProjectClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProjectClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProjectClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProjectClient
        """
        return self._raw_client

    async def delete_project_member(
        self, org_id: str, project_id: str, *, username: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteProjectMemberResponse:
        """
        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project

        username : str
            Username of the member to be removed

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteProjectMemberResponse
            Member removed from the project successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.project.delete_project_member(
                org_id="org_id",
                project_id="project_id",
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_project_member(
            org_id, project_id, username=username, request_options=request_options
        )
        return _response.data
