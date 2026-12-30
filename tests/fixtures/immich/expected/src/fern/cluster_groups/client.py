

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cluster_group_request_response_dto import ClusterGroupRequestResponseDto
from ..types.user_response_dto import UserResponseDto
from .raw_client import AsyncRawClusterGroupsClient, RawClusterGroupsClient


OMIT = typing.cast(typing.Any, ...)


class ClusterGroupsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawClusterGroupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawClusterGroupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawClusterGroupsClient
        """
        return self._raw_client

    def get_cluster_group_requests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ClusterGroupRequestResponseDto]:
        """
        Retrieve the pending requests for the current user to join a cluster group.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ClusterGroupRequestResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.cluster_groups.get_cluster_group_requests()
        """
        _response = self._raw_client.get_cluster_group_requests(request_options=request_options)
        return _response.data

    def delete_cluster_group_request(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a pending request to join a cluster group.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.cluster_groups.delete_cluster_group_request(
            id="id",
        )
        """
        _response = self._raw_client.delete_cluster_group_request(id, request_options=request_options)
        return _response.data

    def accept_cluster_group_request(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Join the cluster group the request was created for.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.cluster_groups.accept_cluster_group_request(
            id="id",
        )
        """
        _response = self._raw_client.accept_cluster_group_request(id, request_options=request_options)
        return _response.data

    def leave_cluster_group(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Move the current user into a new cluster group of their own.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.cluster_groups.leave_cluster_group(
            id="id",
        )
        """
        _response = self._raw_client.leave_cluster_group(id, request_options=request_options)
        return _response.data

    def cluster_group_regenerate_people(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Forcefully re-run facial recognition for all faces of users in this group.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.cluster_groups.cluster_group_regenerate_people(
            id="id",
        )
        """
        _response = self._raw_client.cluster_group_regenerate_people(id, request_options=request_options)
        return _response.data

    def get_cluster_group_requests_for_group(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ClusterGroupRequestResponseDto]:
        """
        Retrieve the pending requests for other users to join the cluster group.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ClusterGroupRequestResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.cluster_groups.get_cluster_group_requests_for_group(
            id="id",
        )
        """
        _response = self._raw_client.get_cluster_group_requests_for_group(id, request_options=request_options)
        return _response.data

    def create_cluster_group_request(
        self, id: str, *, user_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ClusterGroupRequestResponseDto:
        """
        Ask another user to join the cluster group of the current user.

        Parameters
        ----------
        id : str

        user_id : str
            User to invite into the cluster group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterGroupRequestResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.cluster_groups.create_cluster_group_request(
            id="id",
            user_id="userId",
        )
        """
        _response = self._raw_client.create_cluster_group_request(id, user_id=user_id, request_options=request_options)
        return _response.data

    def get_cluster_group_users(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UserResponseDto]:
        """
        Retrieve the users that are a member of the cluster group.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.cluster_groups.get_cluster_group_users(
            id="id",
        )
        """
        _response = self._raw_client.get_cluster_group_users(id, request_options=request_options)
        return _response.data


class AsyncClusterGroupsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawClusterGroupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawClusterGroupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawClusterGroupsClient
        """
        return self._raw_client

    async def get_cluster_group_requests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ClusterGroupRequestResponseDto]:
        """
        Retrieve the pending requests for the current user to join a cluster group.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ClusterGroupRequestResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cluster_groups.get_cluster_group_requests()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cluster_group_requests(request_options=request_options)
        return _response.data

    async def delete_cluster_group_request(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a pending request to join a cluster group.

        Parameters
        ----------
        id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cluster_groups.delete_cluster_group_request(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cluster_group_request(id, request_options=request_options)
        return _response.data

    async def accept_cluster_group_request(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Join the cluster group the request was created for.

        Parameters
        ----------
        id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cluster_groups.accept_cluster_group_request(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.accept_cluster_group_request(id, request_options=request_options)
        return _response.data

    async def leave_cluster_group(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Move the current user into a new cluster group of their own.

        Parameters
        ----------
        id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cluster_groups.leave_cluster_group(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.leave_cluster_group(id, request_options=request_options)
        return _response.data

    async def cluster_group_regenerate_people(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Forcefully re-run facial recognition for all faces of users in this group.

        Parameters
        ----------
        id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cluster_groups.cluster_group_regenerate_people(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cluster_group_regenerate_people(id, request_options=request_options)
        return _response.data

    async def get_cluster_group_requests_for_group(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ClusterGroupRequestResponseDto]:
        """
        Retrieve the pending requests for other users to join the cluster group.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ClusterGroupRequestResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cluster_groups.get_cluster_group_requests_for_group(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cluster_group_requests_for_group(id, request_options=request_options)
        return _response.data

    async def create_cluster_group_request(
        self, id: str, *, user_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ClusterGroupRequestResponseDto:
        """
        Ask another user to join the cluster group of the current user.

        Parameters
        ----------
        id : str

        user_id : str
            User to invite into the cluster group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterGroupRequestResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cluster_groups.create_cluster_group_request(
                id="id",
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_cluster_group_request(
            id, user_id=user_id, request_options=request_options
        )
        return _response.data

    async def get_cluster_group_users(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UserResponseDto]:
        """
        Retrieve the users that are a member of the cluster group.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cluster_groups.get_cluster_group_users(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cluster_group_users(id, request_options=request_options)
        return _response.data
