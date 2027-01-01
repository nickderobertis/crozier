

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawProcessMessagesClient, RawProcessMessagesClient


OMIT = typing.cast(typing.Any, ...)


class ProcessMessagesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProcessMessagesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProcessMessagesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProcessMessagesClient
        """
        return self._raw_client

    def send_process_message(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        message_name: str,
        variables: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Correlates a BPMN message (e.g. a caseworker's APPROVE/REJECT decision, an external event) to the process instance whose business key equals this errand id. The matching receive task or message catch event resumes with the supplied process variables.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        message_name : str
            BPMN message name, matching the `name` attribute on the `<bpmn:message>` element the receive task references

        variables : typing.Optional[typing.Dict[str, typing.Any]]
            Process variables to set when correlating the message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.process_messages.send_process_message(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
            message_name="PaymentDecisionReceived",
        )
        """
        _response = self._raw_client.send_process_message(
            municipality_id,
            namespace,
            errand_id,
            message_name=message_name,
            variables=variables,
            request_options=request_options,
        )
        return _response.data


class AsyncProcessMessagesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProcessMessagesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProcessMessagesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProcessMessagesClient
        """
        return self._raw_client

    async def send_process_message(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        message_name: str,
        variables: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Correlates a BPMN message (e.g. a caseworker's APPROVE/REJECT decision, an external event) to the process instance whose business key equals this errand id. The matching receive task or message catch event resumes with the supplied process variables.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        message_name : str
            BPMN message name, matching the `name` attribute on the `<bpmn:message>` element the receive task references

        variables : typing.Optional[typing.Dict[str, typing.Any]]
            Process variables to set when correlating the message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.process_messages.send_process_message(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
                message_name="PaymentDecisionReceived",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_process_message(
            municipality_id,
            namespace,
            errand_id,
            message_name=message_name,
            variables=variables,
            request_options=request_options,
        )
        return _response.data
