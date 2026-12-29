

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.archival_policy_response import ArchivalPolicyResponse
from ..types.backend_schemas_policy_storage_tier import BackendSchemasPolicyStorageTier
from ..types.cleanup_policy_response import CleanupPolicyResponse
from ..types.cleanup_target import CleanupTarget
from .raw_client import AsyncRawPoliciesClient, RawPoliciesClient


OMIT = typing.cast(typing.Any, ...)


class PoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPoliciesClient
        """
        return self._raw_client

    def list_archival_policies(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ArchivalPolicyResponse]:
        """
        List all archival policies.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ArchivalPolicyResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.policies.list_archival_policies()
        """
        _response = self._raw_client.list_archival_policies(request_options=request_options)
        return _response.data

    def create_archival_policy(
        self,
        *,
        name: str,
        days_until_archive: int,
        description: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        target_tier: typing.Optional[BackendSchemasPolicyStorageTier] = OMIT,
        filter_criteria: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArchivalPolicyResponse:
        """
        Create a new archival policy (Admin only).

        Parameters
        ----------
        name : str
            Policy name

        days_until_archive : int
            Days since creation/access before archiving

        description : typing.Optional[str]
            Policy description

        is_active : typing.Optional[bool]
            Whether policy is active

        target_tier : typing.Optional[BackendSchemasPolicyStorageTier]
            Target storage tier

        filter_criteria : typing.Optional[typing.Dict[str, typing.Any]]
            Criteria to filter datasets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArchivalPolicyResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.policies.create_archival_policy(
            name="name",
            days_until_archive=1,
        )
        """
        _response = self._raw_client.create_archival_policy(
            name=name,
            days_until_archive=days_until_archive,
            description=description,
            is_active=is_active,
            target_tier=target_tier,
            filter_criteria=filter_criteria,
            request_options=request_options,
        )
        return _response.data

    def get_archival_policy(
        self, policy_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ArchivalPolicyResponse:
        """
        Get archival policy by ID.

        Parameters
        ----------
        policy_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArchivalPolicyResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.policies.get_archival_policy(
            policy_id=1,
        )
        """
        _response = self._raw_client.get_archival_policy(policy_id, request_options=request_options)
        return _response.data

    def delete_archival_policy(
        self, policy_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete archival policy.

        Parameters
        ----------
        policy_id : int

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.policies.delete_archival_policy(
            policy_id=1,
        )
        """
        _response = self._raw_client.delete_archival_policy(policy_id, request_options=request_options)
        return _response.data

    def update_archival_policy(
        self,
        policy_id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        days_until_archive: typing.Optional[int] = OMIT,
        target_tier: typing.Optional[BackendSchemasPolicyStorageTier] = OMIT,
        filter_criteria: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArchivalPolicyResponse:
        """
        Update archival policy.

        Parameters
        ----------
        policy_id : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        is_active : typing.Optional[bool]

        days_until_archive : typing.Optional[int]

        target_tier : typing.Optional[BackendSchemasPolicyStorageTier]

        filter_criteria : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArchivalPolicyResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.policies.update_archival_policy(
            policy_id=1,
        )
        """
        _response = self._raw_client.update_archival_policy(
            policy_id,
            name=name,
            description=description,
            is_active=is_active,
            days_until_archive=days_until_archive,
            target_tier=target_tier,
            filter_criteria=filter_criteria,
            request_options=request_options,
        )
        return _response.data

    def list_cleanup_policies(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CleanupPolicyResponse]:
        """
        List all cleanup policies.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CleanupPolicyResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.policies.list_cleanup_policies()
        """
        _response = self._raw_client.list_cleanup_policies(request_options=request_options)
        return _response.data

    def create_cleanup_policy(
        self,
        *,
        name: str,
        days_until_cleanup: int,
        description: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        cleanup_target: typing.Optional[CleanupTarget] = OMIT,
        filter_criteria: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CleanupPolicyResponse:
        """
        Create a new cleanup policy (Admin only).

        Parameters
        ----------
        name : str
            Policy name

        days_until_cleanup : int
            Days since creation/completion before cleanup

        description : typing.Optional[str]
            Policy description

        is_active : typing.Optional[bool]
            Whether policy is active

        cleanup_target : typing.Optional[CleanupTarget]
            What to cleanup

        filter_criteria : typing.Optional[typing.Dict[str, typing.Any]]
            Criteria to filter datasets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CleanupPolicyResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.policies.create_cleanup_policy(
            name="name",
            days_until_cleanup=1,
        )
        """
        _response = self._raw_client.create_cleanup_policy(
            name=name,
            days_until_cleanup=days_until_cleanup,
            description=description,
            is_active=is_active,
            cleanup_target=cleanup_target,
            filter_criteria=filter_criteria,
            request_options=request_options,
        )
        return _response.data

    def get_cleanup_policy(
        self, policy_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CleanupPolicyResponse:
        """
        Get cleanup policy by ID.

        Parameters
        ----------
        policy_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CleanupPolicyResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.policies.get_cleanup_policy(
            policy_id=1,
        )
        """
        _response = self._raw_client.get_cleanup_policy(policy_id, request_options=request_options)
        return _response.data

    def delete_cleanup_policy(self, policy_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete cleanup policy.

        Parameters
        ----------
        policy_id : int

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.policies.delete_cleanup_policy(
            policy_id=1,
        )
        """
        _response = self._raw_client.delete_cleanup_policy(policy_id, request_options=request_options)
        return _response.data

    def update_cleanup_policy(
        self,
        policy_id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        days_until_cleanup: typing.Optional[int] = OMIT,
        cleanup_target: typing.Optional[CleanupTarget] = OMIT,
        filter_criteria: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CleanupPolicyResponse:
        """
        Update cleanup policy.

        Parameters
        ----------
        policy_id : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        is_active : typing.Optional[bool]

        days_until_cleanup : typing.Optional[int]

        cleanup_target : typing.Optional[CleanupTarget]

        filter_criteria : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CleanupPolicyResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.policies.update_cleanup_policy(
            policy_id=1,
        )
        """
        _response = self._raw_client.update_cleanup_policy(
            policy_id,
            name=name,
            description=description,
            is_active=is_active,
            days_until_cleanup=days_until_cleanup,
            cleanup_target=cleanup_target,
            filter_criteria=filter_criteria,
            request_options=request_options,
        )
        return _response.data

    def trigger_archival_execution(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Trigger archival policy execution manually.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.policies.trigger_archival_execution()
        """
        _response = self._raw_client.trigger_archival_execution(request_options=request_options)
        return _response.data

    def trigger_cleanup_execution(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Trigger cleanup policy execution manually.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.policies.trigger_cleanup_execution()
        """
        _response = self._raw_client.trigger_cleanup_execution(request_options=request_options)
        return _response.data


class AsyncPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPoliciesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPoliciesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPoliciesClient
        """
        return self._raw_client

    async def list_archival_policies(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ArchivalPolicyResponse]:
        """
        List all archival policies.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ArchivalPolicyResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.policies.list_archival_policies()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_archival_policies(request_options=request_options)
        return _response.data

    async def create_archival_policy(
        self,
        *,
        name: str,
        days_until_archive: int,
        description: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        target_tier: typing.Optional[BackendSchemasPolicyStorageTier] = OMIT,
        filter_criteria: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArchivalPolicyResponse:
        """
        Create a new archival policy (Admin only).

        Parameters
        ----------
        name : str
            Policy name

        days_until_archive : int
            Days since creation/access before archiving

        description : typing.Optional[str]
            Policy description

        is_active : typing.Optional[bool]
            Whether policy is active

        target_tier : typing.Optional[BackendSchemasPolicyStorageTier]
            Target storage tier

        filter_criteria : typing.Optional[typing.Dict[str, typing.Any]]
            Criteria to filter datasets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArchivalPolicyResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.policies.create_archival_policy(
                name="name",
                days_until_archive=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_archival_policy(
            name=name,
            days_until_archive=days_until_archive,
            description=description,
            is_active=is_active,
            target_tier=target_tier,
            filter_criteria=filter_criteria,
            request_options=request_options,
        )
        return _response.data

    async def get_archival_policy(
        self, policy_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ArchivalPolicyResponse:
        """
        Get archival policy by ID.

        Parameters
        ----------
        policy_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArchivalPolicyResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.policies.get_archival_policy(
                policy_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_archival_policy(policy_id, request_options=request_options)
        return _response.data

    async def delete_archival_policy(
        self, policy_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete archival policy.

        Parameters
        ----------
        policy_id : int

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.policies.delete_archival_policy(
                policy_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_archival_policy(policy_id, request_options=request_options)
        return _response.data

    async def update_archival_policy(
        self,
        policy_id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        days_until_archive: typing.Optional[int] = OMIT,
        target_tier: typing.Optional[BackendSchemasPolicyStorageTier] = OMIT,
        filter_criteria: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArchivalPolicyResponse:
        """
        Update archival policy.

        Parameters
        ----------
        policy_id : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        is_active : typing.Optional[bool]

        days_until_archive : typing.Optional[int]

        target_tier : typing.Optional[BackendSchemasPolicyStorageTier]

        filter_criteria : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArchivalPolicyResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.policies.update_archival_policy(
                policy_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_archival_policy(
            policy_id,
            name=name,
            description=description,
            is_active=is_active,
            days_until_archive=days_until_archive,
            target_tier=target_tier,
            filter_criteria=filter_criteria,
            request_options=request_options,
        )
        return _response.data

    async def list_cleanup_policies(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CleanupPolicyResponse]:
        """
        List all cleanup policies.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CleanupPolicyResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.policies.list_cleanup_policies()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_cleanup_policies(request_options=request_options)
        return _response.data

    async def create_cleanup_policy(
        self,
        *,
        name: str,
        days_until_cleanup: int,
        description: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        cleanup_target: typing.Optional[CleanupTarget] = OMIT,
        filter_criteria: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CleanupPolicyResponse:
        """
        Create a new cleanup policy (Admin only).

        Parameters
        ----------
        name : str
            Policy name

        days_until_cleanup : int
            Days since creation/completion before cleanup

        description : typing.Optional[str]
            Policy description

        is_active : typing.Optional[bool]
            Whether policy is active

        cleanup_target : typing.Optional[CleanupTarget]
            What to cleanup

        filter_criteria : typing.Optional[typing.Dict[str, typing.Any]]
            Criteria to filter datasets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CleanupPolicyResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.policies.create_cleanup_policy(
                name="name",
                days_until_cleanup=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_cleanup_policy(
            name=name,
            days_until_cleanup=days_until_cleanup,
            description=description,
            is_active=is_active,
            cleanup_target=cleanup_target,
            filter_criteria=filter_criteria,
            request_options=request_options,
        )
        return _response.data

    async def get_cleanup_policy(
        self, policy_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CleanupPolicyResponse:
        """
        Get cleanup policy by ID.

        Parameters
        ----------
        policy_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CleanupPolicyResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.policies.get_cleanup_policy(
                policy_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cleanup_policy(policy_id, request_options=request_options)
        return _response.data

    async def delete_cleanup_policy(
        self, policy_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete cleanup policy.

        Parameters
        ----------
        policy_id : int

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.policies.delete_cleanup_policy(
                policy_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cleanup_policy(policy_id, request_options=request_options)
        return _response.data

    async def update_cleanup_policy(
        self,
        policy_id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        days_until_cleanup: typing.Optional[int] = OMIT,
        cleanup_target: typing.Optional[CleanupTarget] = OMIT,
        filter_criteria: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CleanupPolicyResponse:
        """
        Update cleanup policy.

        Parameters
        ----------
        policy_id : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        is_active : typing.Optional[bool]

        days_until_cleanup : typing.Optional[int]

        cleanup_target : typing.Optional[CleanupTarget]

        filter_criteria : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CleanupPolicyResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.policies.update_cleanup_policy(
                policy_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_cleanup_policy(
            policy_id,
            name=name,
            description=description,
            is_active=is_active,
            days_until_cleanup=days_until_cleanup,
            cleanup_target=cleanup_target,
            filter_criteria=filter_criteria,
            request_options=request_options,
        )
        return _response.data

    async def trigger_archival_execution(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Trigger archival policy execution manually.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.policies.trigger_archival_execution()


        asyncio.run(main())
        """
        _response = await self._raw_client.trigger_archival_execution(request_options=request_options)
        return _response.data

    async def trigger_cleanup_execution(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Trigger cleanup policy execution manually.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.policies.trigger_cleanup_execution()


        asyncio.run(main())
        """
        _response = await self._raw_client.trigger_cleanup_execution(request_options=request_options)
        return _response.data
