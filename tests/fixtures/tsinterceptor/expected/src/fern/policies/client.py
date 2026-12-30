

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawPoliciesClient, RawPoliciesClient
from .types.get_interceptors_interceptor_id_policies_policy_id_response import (
    GetInterceptorsInterceptorIdPoliciesPolicyIdResponse,
)
from .types.get_interceptors_interceptor_id_policies_response import GetInterceptorsInterceptorIdPoliciesResponse
from .types.post_interceptors_interceptor_id_policies_response import PostInterceptorsInterceptorIdPoliciesResponse
from .types.put_interceptors_interceptor_id_policies_policy_id_response import (
    PutInterceptorsInterceptorIdPoliciesPolicyIdResponse,
)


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

    def list_policies_for_an_interceptor(
        self, interceptor_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetInterceptorsInterceptorIdPoliciesResponse:
        """
        Parameters
        ----------
        interceptor_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetInterceptorsInterceptorIdPoliciesResponse
            policies list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policies.list_policies_for_an_interceptor(
            interceptor_id=1,
        )
        """
        _response = self._raw_client.list_policies_for_an_interceptor(interceptor_id, request_options=request_options)
        return _response.data

    def create_policy_on_an_interceptor(
        self,
        interceptor_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostInterceptorsInterceptorIdPoliciesResponse:
        """
        Parameters
        ----------
        interceptor_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostInterceptorsInterceptorIdPoliciesResponse
            Created policy

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policies.create_policy_on_an_interceptor(
            interceptor_id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_policy_on_an_interceptor(
            interceptor_id, request=request, request_options=request_options
        )
        return _response.data

    def get_policy(
        self, interceptor_id: int, policy_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetInterceptorsInterceptorIdPoliciesPolicyIdResponse:
        """
        Parameters
        ----------
        interceptor_id : int

        policy_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetInterceptorsInterceptorIdPoliciesPolicyIdResponse

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policies.get_policy(
            interceptor_id=1,
            policy_id=1,
        )
        """
        _response = self._raw_client.get_policy(interceptor_id, policy_id, request_options=request_options)
        return _response.data

    def update_policy(
        self,
        interceptor_id: int,
        policy_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutInterceptorsInterceptorIdPoliciesPolicyIdResponse:
        """
        Parameters
        ----------
        interceptor_id : int

        policy_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutInterceptorsInterceptorIdPoliciesPolicyIdResponse

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.policies.update_policy(
            interceptor_id=1,
            policy_id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_policy(
            interceptor_id, policy_id, request=request, request_options=request_options
        )
        return _response.data

    def delete_policy(
        self, interceptor_id: int, policy_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        interceptor_id : int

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
        )
        client.policies.delete_policy(
            interceptor_id=1,
            policy_id=1,
        )
        """
        _response = self._raw_client.delete_policy(interceptor_id, policy_id, request_options=request_options)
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

    async def list_policies_for_an_interceptor(
        self, interceptor_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetInterceptorsInterceptorIdPoliciesResponse:
        """
        Parameters
        ----------
        interceptor_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetInterceptorsInterceptorIdPoliciesResponse
            policies list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policies.list_policies_for_an_interceptor(
                interceptor_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_policies_for_an_interceptor(
            interceptor_id, request_options=request_options
        )
        return _response.data

    async def create_policy_on_an_interceptor(
        self,
        interceptor_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostInterceptorsInterceptorIdPoliciesResponse:
        """
        Parameters
        ----------
        interceptor_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostInterceptorsInterceptorIdPoliciesResponse
            Created policy

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policies.create_policy_on_an_interceptor(
                interceptor_id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_policy_on_an_interceptor(
            interceptor_id, request=request, request_options=request_options
        )
        return _response.data

    async def get_policy(
        self, interceptor_id: int, policy_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetInterceptorsInterceptorIdPoliciesPolicyIdResponse:
        """
        Parameters
        ----------
        interceptor_id : int

        policy_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetInterceptorsInterceptorIdPoliciesPolicyIdResponse

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policies.get_policy(
                interceptor_id=1,
                policy_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_policy(interceptor_id, policy_id, request_options=request_options)
        return _response.data

    async def update_policy(
        self,
        interceptor_id: int,
        policy_id: int,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutInterceptorsInterceptorIdPoliciesPolicyIdResponse:
        """
        Parameters
        ----------
        interceptor_id : int

        policy_id : int

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutInterceptorsInterceptorIdPoliciesPolicyIdResponse

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.policies.update_policy(
                interceptor_id=1,
                policy_id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_policy(
            interceptor_id, policy_id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_policy(
        self, interceptor_id: int, policy_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        interceptor_id : int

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
        )


        async def main() -> None:
            await client.policies.delete_policy(
                interceptor_id=1,
                policy_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_policy(interceptor_id, policy_id, request_options=request_options)
        return _response.data
