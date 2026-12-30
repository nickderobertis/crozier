

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawRunnerAccessClient, RawRunnerAccessClient
from .types.get_runner_access_response import GetRunnerAccessResponse


OMIT = typing.cast(typing.Any, ...)


class RunnerAccessClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRunnerAccessClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRunnerAccessClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRunnerAccessClient
        """
        return self._raw_client

    def get_runner_access(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetRunnerAccessResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRunnerAccessResponse
            Current user's policy-level Runner access states

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.runner_access.get_runner_access()
        """
        _response = self._raw_client.get_runner_access(request_options=request_options)
        return _response.data

    def request_runner_access(
        self, *, policy_id: str, reason: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        policy_id : str

        reason : str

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
        client.runner_access.request_runner_access(
            policy_id="policy_id",
            reason="reason",
        )
        """
        _response = self._raw_client.request_runner_access(
            policy_id=policy_id, reason=reason, request_options=request_options
        )
        return _response.data

    def admin_runner_access_policies(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.runner_access.admin_runner_access_policies()
        """
        _response = self._raw_client.admin_runner_access_policies(request_options=request_options)
        return _response.data

    def admin_runner_access_policy_detail(
        self, policy_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        policy_id : str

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
        client.runner_access.admin_runner_access_policy_detail(
            policy_id="policy_id",
        )
        """
        _response = self._raw_client.admin_runner_access_policy_detail(policy_id, request_options=request_options)
        return _response.data

    def admin_runner_access_events(
        self,
        *,
        policy_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        policy_id : typing.Optional[str]

        limit : typing.Optional[int]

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
        client.runner_access.admin_runner_access_events()
        """
        _response = self._raw_client.admin_runner_access_events(
            policy_id=policy_id, limit=limit, request_options=request_options
        )
        return _response.data

    def admin_clear_runner_suspension(
        self, user_id: int, policy_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        user_id : int

        policy_id : str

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
        client.runner_access.admin_clear_runner_suspension(
            user_id=1,
            policy_id="policy_id",
        )
        """
        _response = self._raw_client.admin_clear_runner_suspension(user_id, policy_id, request_options=request_options)
        return _response.data


class AsyncRunnerAccessClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRunnerAccessClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRunnerAccessClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRunnerAccessClient
        """
        return self._raw_client

    async def get_runner_access(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetRunnerAccessResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRunnerAccessResponse
            Current user's policy-level Runner access states

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runner_access.get_runner_access()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_runner_access(request_options=request_options)
        return _response.data

    async def request_runner_access(
        self, *, policy_id: str, reason: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        policy_id : str

        reason : str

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
            await client.runner_access.request_runner_access(
                policy_id="policy_id",
                reason="reason",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.request_runner_access(
            policy_id=policy_id, reason=reason, request_options=request_options
        )
        return _response.data

    async def admin_runner_access_policies(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runner_access.admin_runner_access_policies()


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_runner_access_policies(request_options=request_options)
        return _response.data

    async def admin_runner_access_policy_detail(
        self, policy_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        policy_id : str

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
            await client.runner_access.admin_runner_access_policy_detail(
                policy_id="policy_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_runner_access_policy_detail(policy_id, request_options=request_options)
        return _response.data

    async def admin_runner_access_events(
        self,
        *,
        policy_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        policy_id : typing.Optional[str]

        limit : typing.Optional[int]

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
            await client.runner_access.admin_runner_access_events()


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_runner_access_events(
            policy_id=policy_id, limit=limit, request_options=request_options
        )
        return _response.data

    async def admin_clear_runner_suspension(
        self, user_id: int, policy_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        user_id : int

        policy_id : str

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
            await client.runner_access.admin_clear_runner_suspension(
                user_id=1,
                policy_id="policy_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_clear_runner_suspension(
            user_id, policy_id, request_options=request_options
        )
        return _response.data
