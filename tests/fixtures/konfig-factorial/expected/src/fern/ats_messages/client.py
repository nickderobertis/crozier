

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ats_message import AtsMessage
from .raw_client import AsyncRawAtsMessagesClient, RawAtsMessagesClient


OMIT = typing.cast(typing.Any, ...)


class AtsMessagesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAtsMessagesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAtsMessagesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAtsMessagesClient
        """
        return self._raw_client

    def get_all_ats_messages(
        self, *, conversation_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AtsMessage]:
        """
        Get all ATS Messages

        Parameters
        ----------
        conversation_id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AtsMessage]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.ats_messages.get_all_ats_messages(
            conversation_id="conversation_id",
        )
        """
        _response = self._raw_client.get_all_ats_messages(
            conversation_id=conversation_id, request_options=request_options
        )
        return _response.data

    def creates_an_ats_messsage(
        self, *, job_application_id: int, content: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AtsMessage:
        """
        This endpoint allows you create and store Ats Messages in Factorial, while using your own user interface to display them.

        Parameters
        ----------
        job_application_id : int

        content : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsMessage
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.ats_messages.creates_an_ats_messsage(
            job_application_id=1,
            content="Message 1",
        )
        """
        _response = self._raw_client.creates_an_ats_messsage(
            job_application_id=job_application_id, content=content, request_options=request_options
        )
        return _response.data


class AsyncAtsMessagesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAtsMessagesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAtsMessagesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAtsMessagesClient
        """
        return self._raw_client

    async def get_all_ats_messages(
        self, *, conversation_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AtsMessage]:
        """
        Get all ATS Messages

        Parameters
        ----------
        conversation_id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AtsMessage]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ats_messages.get_all_ats_messages(
                conversation_id="conversation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_ats_messages(
            conversation_id=conversation_id, request_options=request_options
        )
        return _response.data

    async def creates_an_ats_messsage(
        self, *, job_application_id: int, content: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AtsMessage:
        """
        This endpoint allows you create and store Ats Messages in Factorial, while using your own user interface to display them.

        Parameters
        ----------
        job_application_id : int

        content : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AtsMessage
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ats_messages.creates_an_ats_messsage(
                job_application_id=1,
                content="Message 1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.creates_an_ats_messsage(
            job_application_id=job_application_id, content=content, request_options=request_options
        )
        return _response.data
