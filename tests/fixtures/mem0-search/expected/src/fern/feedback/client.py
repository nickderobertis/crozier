

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawFeedbackClient, RawFeedbackClient
from .types.submit_feedback_request_feedback import SubmitFeedbackRequestFeedback
from .types.submit_feedback_response import SubmitFeedbackResponse


OMIT = typing.cast(typing.Any, ...)


class FeedbackClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFeedbackClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFeedbackClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFeedbackClient
        """
        return self._raw_client

    def submit_feedback(
        self,
        *,
        memory_id: str,
        feedback: typing.Optional[SubmitFeedbackRequestFeedback] = OMIT,
        feedback_reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubmitFeedbackResponse:
        """
        Submit feedback for a memory.

        Parameters
        ----------
        memory_id : str
            ID of the memory to provide feedback for

        feedback : typing.Optional[SubmitFeedbackRequestFeedback]
            Type of feedback

        feedback_reason : typing.Optional[str]
            Reason for the feedback

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubmitFeedbackResponse
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.feedback.submit_feedback(
            memory_id="memory_id",
        )
        """
        _response = self._raw_client.submit_feedback(
            memory_id=memory_id, feedback=feedback, feedback_reason=feedback_reason, request_options=request_options
        )
        return _response.data


class AsyncFeedbackClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFeedbackClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFeedbackClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFeedbackClient
        """
        return self._raw_client

    async def submit_feedback(
        self,
        *,
        memory_id: str,
        feedback: typing.Optional[SubmitFeedbackRequestFeedback] = OMIT,
        feedback_reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SubmitFeedbackResponse:
        """
        Submit feedback for a memory.

        Parameters
        ----------
        memory_id : str
            ID of the memory to provide feedback for

        feedback : typing.Optional[SubmitFeedbackRequestFeedback]
            Type of feedback

        feedback_reason : typing.Optional[str]
            Reason for the feedback

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubmitFeedbackResponse
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.feedback.submit_feedback(
                memory_id="memory_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_feedback(
            memory_id=memory_id, feedback=feedback, feedback_reason=feedback_reason, request_options=request_options
        )
        return _response.data
