

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bulk_runner_status import BulkRunnerStatus
from .raw_client import AsyncRawPrivacyPolicyClient, RawPrivacyPolicyClient
from .types.get_api_policy_status_app_id_response import GetApiPolicyStatusAppIdResponse


OMIT = typing.cast(typing.Any, ...)


class PrivacyPolicyClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPrivacyPolicyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPrivacyPolicyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPrivacyPolicyClient
        """
        return self._raw_client

    def inspect_bulk_policy_sync_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BulkRunnerStatus:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkRunnerStatus
            Current run state.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.privacy_policy.inspect_bulk_policy_sync_status()
        """
        _response = self._raw_client.inspect_bulk_policy_sync_status(request_options=request_options)
        return _response.data

    def start_a_bulk_policy_sync(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Re-fetches every app's privacy policy, hashes it, and re-summarises only when the hash changes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.privacy_policy.start_a_bulk_policy_sync()
        """
        _response = self._raw_client.start_a_bulk_policy_sync(request_options=request_options)
        return _response.data

    def force_regenerate_ai_summaries(
        self, *, app_ids: typing.Sequence[int], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        app_ids : typing.Sequence[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.privacy_policy.force_regenerate_ai_summaries(
            app_ids=[1000000],
        )
        """
        _response = self._raw_client.force_regenerate_ai_summaries(app_ids=app_ids, request_options=request_options)
        return _response.data

    def poll_one_apps_policy_summary_status(
        self, app_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiPolicyStatusAppIdResponse:
        """
        Parameters
        ----------
        app_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiPolicyStatusAppIdResponse
            Current state of the policy summarisation pipeline for this app.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.privacy_policy.poll_one_apps_policy_summary_status(
            app_id=1000000,
        )
        """
        _response = self._raw_client.poll_one_apps_policy_summary_status(app_id, request_options=request_options)
        return _response.data

    def read_a_stored_policy_version(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Policy version row.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.privacy_policy.read_a_stored_policy_version(
            id=1000000,
        )
        """
        _response = self._raw_client.read_a_stored_policy_version(id, request_options=request_options)
        return _response.data

    def diff_a_policy_version_against_its_predecessor(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Per-section diff.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.privacy_policy.diff_a_policy_version_against_its_predecessor(
            id=1000000,
        )
        """
        _response = self._raw_client.diff_a_policy_version_against_its_predecessor(id, request_options=request_options)
        return _response.data


class AsyncPrivacyPolicyClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPrivacyPolicyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPrivacyPolicyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPrivacyPolicyClient
        """
        return self._raw_client

    async def inspect_bulk_policy_sync_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BulkRunnerStatus:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkRunnerStatus
            Current run state.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.privacy_policy.inspect_bulk_policy_sync_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.inspect_bulk_policy_sync_status(request_options=request_options)
        return _response.data

    async def start_a_bulk_policy_sync(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Re-fetches every app's privacy policy, hashes it, and re-summarises only when the hash changes.

        Parameters
        ----------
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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.privacy_policy.start_a_bulk_policy_sync()


        asyncio.run(main())
        """
        _response = await self._raw_client.start_a_bulk_policy_sync(request_options=request_options)
        return _response.data

    async def force_regenerate_ai_summaries(
        self, *, app_ids: typing.Sequence[int], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        app_ids : typing.Sequence[int]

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.privacy_policy.force_regenerate_ai_summaries(
                app_ids=[1000000],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.force_regenerate_ai_summaries(
            app_ids=app_ids, request_options=request_options
        )
        return _response.data

    async def poll_one_apps_policy_summary_status(
        self, app_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiPolicyStatusAppIdResponse:
        """
        Parameters
        ----------
        app_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiPolicyStatusAppIdResponse
            Current state of the policy summarisation pipeline for this app.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.privacy_policy.poll_one_apps_policy_summary_status(
                app_id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.poll_one_apps_policy_summary_status(app_id, request_options=request_options)
        return _response.data

    async def read_a_stored_policy_version(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Policy version row.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.privacy_policy.read_a_stored_policy_version(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_a_stored_policy_version(id, request_options=request_options)
        return _response.data

    async def diff_a_policy_version_against_its_predecessor(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Per-section diff.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.privacy_policy.diff_a_policy_version_against_its_predecessor(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.diff_a_policy_version_against_its_predecessor(
            id, request_options=request_options
        )
        return _response.data
