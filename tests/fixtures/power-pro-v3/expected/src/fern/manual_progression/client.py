

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.manual_trigger_response import ManualTriggerResponse
from .raw_client import AsyncRawManualProgressionClient, RawManualProgressionClient


OMIT = typing.cast(typing.Any, ...)


class ManualProgressionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManualProgressionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManualProgressionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManualProgressionClient
        """
        return self._raw_client

    def manually_trigger_progression(
        self,
        user_id: str,
        *,
        progression_id: str,
        lift_id: typing.Optional[str] = OMIT,
        force: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManualTriggerResponse:
        """
        Manually apply a progression for a user (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        progression_id : str

        lift_id : typing.Optional[str]
            Specific lift (null = all configured lifts)

        force : typing.Optional[bool]
            Force apply even if already applied this period

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManualTriggerResponse
            Progression triggered

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.manual_progression.manually_trigger_progression(
            user_id="userId",
            progression_id="progressionId",
        )
        """
        _response = self._raw_client.manually_trigger_progression(
            user_id, progression_id=progression_id, lift_id=lift_id, force=force, request_options=request_options
        )
        return _response.data


class AsyncManualProgressionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManualProgressionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManualProgressionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManualProgressionClient
        """
        return self._raw_client

    async def manually_trigger_progression(
        self,
        user_id: str,
        *,
        progression_id: str,
        lift_id: typing.Optional[str] = OMIT,
        force: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManualTriggerResponse:
        """
        Manually apply a progression for a user (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        progression_id : str

        lift_id : typing.Optional[str]
            Specific lift (null = all configured lifts)

        force : typing.Optional[bool]
            Force apply even if already applied this period

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManualTriggerResponse
            Progression triggered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manual_progression.manually_trigger_progression(
                user_id="userId",
                progression_id="progressionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.manually_trigger_progression(
            user_id, progression_id=progression_id, lift_id=lift_id, force=force, request_options=request_options
        )
        return _response.data
