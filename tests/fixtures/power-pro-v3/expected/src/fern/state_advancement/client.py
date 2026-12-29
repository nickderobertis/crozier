

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.enrollment import Enrollment
from .raw_client import AsyncRawStateAdvancementClient, RawStateAdvancementClient
from .types.advance_state_request_advance_type import AdvanceStateRequestAdvanceType


OMIT = typing.cast(typing.Any, ...)


class StateAdvancementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStateAdvancementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStateAdvancementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStateAdvancementClient
        """
        return self._raw_client

    def advance_users_program_state(
        self,
        user_id: str,
        *,
        advance_type: AdvanceStateRequestAdvanceType,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Enrollment:
        """
        Advance the user's program state (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        advance_type : AdvanceStateRequestAdvanceType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Enrollment
            State advanced

        Examples
        --------
        from fern.state_advancement import AdvanceStateRequestAdvanceType

        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.state_advancement.advance_users_program_state(
            user_id="userId",
            advance_type=AdvanceStateRequestAdvanceType.DAY,
        )
        """
        _response = self._raw_client.advance_users_program_state(
            user_id, advance_type=advance_type, request_options=request_options
        )
        return _response.data


class AsyncStateAdvancementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStateAdvancementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStateAdvancementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStateAdvancementClient
        """
        return self._raw_client

    async def advance_users_program_state(
        self,
        user_id: str,
        *,
        advance_type: AdvanceStateRequestAdvanceType,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Enrollment:
        """
        Advance the user's program state (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        advance_type : AdvanceStateRequestAdvanceType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Enrollment
            State advanced

        Examples
        --------
        import asyncio

        from fern.state_advancement import AdvanceStateRequestAdvanceType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.state_advancement.advance_users_program_state(
                user_id="userId",
                advance_type=AdvanceStateRequestAdvanceType.DAY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.advance_users_program_state(
            user_id, advance_type=advance_type, request_options=request_options
        )
        return _response.data
