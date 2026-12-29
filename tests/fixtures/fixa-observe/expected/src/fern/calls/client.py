

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCallsClient, RawCallsClient
from .types.get_call_response import GetCallResponse
from .types.upload_call_request_language import UploadCallRequestLanguage
from .types.upload_call_response import UploadCallResponse


OMIT = typing.cast(typing.Any, ...)


class CallsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCallsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCallsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCallsClient
        """
        return self._raw_client

    def get_call(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> GetCallResponse:
        """
        get a call by id

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCallResponse
            call retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.calls.get_call(
            id="id",
        )
        """
        _response = self._raw_client.get_call(id, request_options=request_options)
        return _response.data

    def upload_call(
        self,
        *,
        call_id: str,
        agent_id: str,
        stereo_recording_url: str,
        save_recording: typing.Optional[bool] = OMIT,
        language: typing.Optional[UploadCallRequestLanguage] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        webhook_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadCallResponse:
        """
        uploads a new call recording

        Parameters
        ----------
        call_id : str
            unique identifier for the call

        agent_id : str
            the ID of the agent associated with the call. this can be your internal agent ID. this is used to identify which calls came from which agent. if you haven't added an agent with this ID to fixa, it will be created automatically

        stereo_recording_url : str
            URL where the stereo call recording is stored. it can either be a presigned url or a public url to a file in your storage bucket. recordings must be two channel audio files with the caller on the left channel and your agent on the right channel.

        save_recording : typing.Optional[bool]
            whether to save the recording to fixa's storage. must be true if you are sending presigned urls.

        language : typing.Optional[UploadCallRequestLanguage]
            language of the call. defaults to english

        metadata : typing.Optional[typing.Dict[str, typing.Any]]
            optional custom metadata fields you'd like to use to analyze your call data (i.e. region, llm, tts model, etc.). these can be used to filter calls in the dashboard

        webhook_url : typing.Optional[str]
            url for fixa to post call data to when analysis is complete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadCallResponse
            call uploaded successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.calls.upload_call(
            call_id="callId",
            agent_id="agentId",
            stereo_recording_url="stereoRecordingUrl",
        )
        """
        _response = self._raw_client.upload_call(
            call_id=call_id,
            agent_id=agent_id,
            stereo_recording_url=stereo_recording_url,
            save_recording=save_recording,
            language=language,
            metadata=metadata,
            webhook_url=webhook_url,
            request_options=request_options,
        )
        return _response.data


class AsyncCallsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCallsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCallsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCallsClient
        """
        return self._raw_client

    async def get_call(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> GetCallResponse:
        """
        get a call by id

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCallResponse
            call retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.calls.get_call(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_call(id, request_options=request_options)
        return _response.data

    async def upload_call(
        self,
        *,
        call_id: str,
        agent_id: str,
        stereo_recording_url: str,
        save_recording: typing.Optional[bool] = OMIT,
        language: typing.Optional[UploadCallRequestLanguage] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        webhook_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadCallResponse:
        """
        uploads a new call recording

        Parameters
        ----------
        call_id : str
            unique identifier for the call

        agent_id : str
            the ID of the agent associated with the call. this can be your internal agent ID. this is used to identify which calls came from which agent. if you haven't added an agent with this ID to fixa, it will be created automatically

        stereo_recording_url : str
            URL where the stereo call recording is stored. it can either be a presigned url or a public url to a file in your storage bucket. recordings must be two channel audio files with the caller on the left channel and your agent on the right channel.

        save_recording : typing.Optional[bool]
            whether to save the recording to fixa's storage. must be true if you are sending presigned urls.

        language : typing.Optional[UploadCallRequestLanguage]
            language of the call. defaults to english

        metadata : typing.Optional[typing.Dict[str, typing.Any]]
            optional custom metadata fields you'd like to use to analyze your call data (i.e. region, llm, tts model, etc.). these can be used to filter calls in the dashboard

        webhook_url : typing.Optional[str]
            url for fixa to post call data to when analysis is complete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadCallResponse
            call uploaded successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.calls.upload_call(
                call_id="callId",
                agent_id="agentId",
                stereo_recording_url="stereoRecordingUrl",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_call(
            call_id=call_id,
            agent_id=agent_id,
            stereo_recording_url=stereo_recording_url,
            save_recording=save_recording,
            language=language,
            metadata=metadata,
            webhook_url=webhook_url,
            request_options=request_options,
        )
        return _response.data
