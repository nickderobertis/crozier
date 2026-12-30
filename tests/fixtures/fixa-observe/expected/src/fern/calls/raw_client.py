

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.get_call_response import GetCallResponse
from .types.upload_call_request_language import UploadCallRequestLanguage
from .types.upload_call_response import UploadCallResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCallsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_call(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetCallResponse]:
        """
        get a call by id

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCallResponse]
            call retrieved successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"calls/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCallResponse,
                    parse_obj_as(
                        type_=GetCallResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[UploadCallResponse]:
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
        HttpResponse[UploadCallResponse]
            call uploaded successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "upload-call",
            method="POST",
            json={
                "callId": call_id,
                "agentId": agent_id,
                "stereoRecordingUrl": stereo_recording_url,
                "saveRecording": save_recording,
                "language": language,
                "metadata": metadata,
                "webhookUrl": webhook_url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UploadCallResponse,
                    parse_obj_as(
                        type_=UploadCallResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawCallsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_call(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetCallResponse]:
        """
        get a call by id

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCallResponse]
            call retrieved successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"calls/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCallResponse,
                    parse_obj_as(
                        type_=GetCallResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[UploadCallResponse]:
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
        AsyncHttpResponse[UploadCallResponse]
            call uploaded successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "upload-call",
            method="POST",
            json={
                "callId": call_id,
                "agentId": agent_id,
                "stereoRecordingUrl": stereo_recording_url,
                "saveRecording": save_recording,
                "language": language,
                "metadata": metadata,
                "webhookUrl": webhook_url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UploadCallResponse,
                    parse_obj_as(
                        type_=UploadCallResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
