

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.unauthorized_error import UnauthorizedError
from .types.submit_feedback_request_feedback import SubmitFeedbackRequestFeedback
from .types.submit_feedback_response import SubmitFeedbackResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFeedbackClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def submit_feedback(
        self,
        *,
        memory_id: str,
        feedback: typing.Optional[SubmitFeedbackRequestFeedback] = OMIT,
        feedback_reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SubmitFeedbackResponse]:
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
        HttpResponse[SubmitFeedbackResponse]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/feedback/",
            method="POST",
            json={
                "memory_id": memory_id,
                "feedback": feedback,
                "feedback_reason": feedback_reason,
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
                    SubmitFeedbackResponse,
                    parse_obj_as(
                        type_=SubmitFeedbackResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawFeedbackClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def submit_feedback(
        self,
        *,
        memory_id: str,
        feedback: typing.Optional[SubmitFeedbackRequestFeedback] = OMIT,
        feedback_reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SubmitFeedbackResponse]:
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
        AsyncHttpResponse[SubmitFeedbackResponse]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/feedback/",
            method="POST",
            json={
                "memory_id": memory_id,
                "feedback": feedback,
                "feedback_reason": feedback_reason,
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
                    SubmitFeedbackResponse,
                    parse_obj_as(
                        type_=SubmitFeedbackResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
