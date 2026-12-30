

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.system_request import SystemRequest
from ..types.system_request_list_response import SystemRequestListResponse
from .raw_client import AsyncRawSystemRequestsClient, RawSystemRequestsClient
from .types.system_request_decision_request_decision import SystemRequestDecisionRequestDecision


OMIT = typing.cast(typing.Any, ...)


class SystemRequestsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSystemRequestsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSystemRequestsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSystemRequestsClient
        """
        return self._raw_client

    def list_system_requests(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SystemRequestListResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemRequestListResponse
            Paginated system requests

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.system_requests.list_system_requests()
        """
        _response = self._raw_client.list_system_requests(
            page=page, per_page=per_page, status=status, request_options=request_options
        )
        return _response.data

    def decide_system_request(
        self,
        request_id: str,
        *,
        decision: SystemRequestDecisionRequestDecision,
        message: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SystemRequest:
        """
        Parameters
        ----------
        request_id : str

        decision : SystemRequestDecisionRequestDecision

        message : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemRequest
            Updated system request

        Examples
        --------
        from fern.system_requests import SystemRequestDecisionRequestDecision

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.system_requests.decide_system_request(
            request_id="requestId",
            decision=SystemRequestDecisionRequestDecision.APPROVE,
        )
        """
        _response = self._raw_client.decide_system_request(
            request_id, decision=decision, message=message, request_options=request_options
        )
        return _response.data


class AsyncSystemRequestsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSystemRequestsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSystemRequestsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSystemRequestsClient
        """
        return self._raw_client

    async def list_system_requests(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SystemRequestListResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemRequestListResponse
            Paginated system requests

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system_requests.list_system_requests()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_system_requests(
            page=page, per_page=per_page, status=status, request_options=request_options
        )
        return _response.data

    async def decide_system_request(
        self,
        request_id: str,
        *,
        decision: SystemRequestDecisionRequestDecision,
        message: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SystemRequest:
        """
        Parameters
        ----------
        request_id : str

        decision : SystemRequestDecisionRequestDecision

        message : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemRequest
            Updated system request

        Examples
        --------
        import asyncio

        from fern.system_requests import SystemRequestDecisionRequestDecision

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system_requests.decide_system_request(
                request_id="requestId",
                decision=SystemRequestDecisionRequestDecision.APPROVE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.decide_system_request(
            request_id, decision=decision, message=message, request_options=request_options
        )
        return _response.data
