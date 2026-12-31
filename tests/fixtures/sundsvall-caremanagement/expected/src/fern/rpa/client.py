

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawRpaClient, RawRpaClient
from .types.rpa_task_request_action import RpaTaskRequestAction


OMIT = typing.cast(typing.Any, ...)


class RpaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRpaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRpaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRpaClient
        """
        return self._raw_client

    def enqueue(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        action: RpaTaskRequestAction,
        parameters: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        action : RpaTaskRequestAction
            The RPA action — selects the Lifecare flow the robot runs

        parameters : typing.Optional[typing.Dict[str, str]]
            Optional extra hints for the robot, merged into the queue item SpecificContent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.rpa import RpaTaskRequestAction

        from fern import FernApi

        client = FernApi()
        client.rpa.enqueue(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            action=RpaTaskRequestAction.FETCH_SUPPLEMENTS,
        )
        """
        _response = self._raw_client.enqueue(
            municipality_id, namespace, errand_id, action=action, parameters=parameters, request_options=request_options
        )
        return _response.data


class AsyncRpaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRpaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRpaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRpaClient
        """
        return self._raw_client

    async def enqueue(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        action: RpaTaskRequestAction,
        parameters: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        action : RpaTaskRequestAction
            The RPA action — selects the Lifecare flow the robot runs

        parameters : typing.Optional[typing.Dict[str, str]]
            Optional extra hints for the robot, merged into the queue item SpecificContent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.rpa import RpaTaskRequestAction

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.rpa.enqueue(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                action=RpaTaskRequestAction.FETCH_SUPPLEMENTS,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enqueue(
            municipality_id, namespace, errand_id, action=action, parameters=parameters, request_options=request_options
        )
        return _response.data
