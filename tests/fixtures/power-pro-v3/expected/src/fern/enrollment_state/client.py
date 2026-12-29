

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.enrollment_response import EnrollmentResponse
from .raw_client import AsyncRawEnrollmentStateClient, RawEnrollmentStateClient


class EnrollmentStateClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEnrollmentStateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEnrollmentStateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEnrollmentStateClient
        """
        return self._raw_client

    def start_next_cycle(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnrollmentResponse:
        """
        Start a new cycle when the enrollment is in BETWEEN_CYCLES state (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnrollmentResponse
            Next cycle started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.enrollment_state.start_next_cycle(
            user_id="userId",
        )
        """
        _response = self._raw_client.start_next_cycle(user_id, request_options=request_options)
        return _response.data

    def advance_to_next_week(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnrollmentResponse:
        """
        Advance to the next week in the cycle. If at the final week, transitions to BETWEEN_CYCLES (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnrollmentResponse
            Advanced to next week

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.enrollment_state.advance_to_next_week(
            user_id="userId",
        )
        """
        _response = self._raw_client.advance_to_next_week(user_id, request_options=request_options)
        return _response.data


class AsyncEnrollmentStateClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEnrollmentStateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEnrollmentStateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEnrollmentStateClient
        """
        return self._raw_client

    async def start_next_cycle(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnrollmentResponse:
        """
        Start a new cycle when the enrollment is in BETWEEN_CYCLES state (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnrollmentResponse
            Next cycle started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.enrollment_state.start_next_cycle(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_next_cycle(user_id, request_options=request_options)
        return _response.data

    async def advance_to_next_week(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EnrollmentResponse:
        """
        Advance to the next week in the cycle. If at the final week, transitions to BETWEEN_CYCLES (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EnrollmentResponse
            Advanced to next week

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.enrollment_state.advance_to_next_week(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.advance_to_next_week(user_id, request_options=request_options)
        return _response.data
