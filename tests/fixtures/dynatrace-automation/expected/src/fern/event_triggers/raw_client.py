

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.client_request_error import ClientRequestError
from ..types.error_envelope import ErrorEnvelope
from ..types.event_trigger_config import EventTriggerConfig
from ..types.event_trigger_preview_response import EventTriggerPreviewResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEventTriggersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def preview_filter(
        self, *, trigger_configuration: EventTriggerConfig, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EventTriggerPreviewResponse]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        trigger_configuration : EventTriggerConfig

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EventTriggerPreviewResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            "event-triggers/filter-preview",
            method="POST",
            json={
                "triggerConfiguration": convert_and_respect_annotation_metadata(
                    object_=trigger_configuration, annotation=EventTriggerConfig, direction="write"
                ),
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
                    EventTriggerPreviewResponse,
                    parse_obj_as(
                        type_=EventTriggerPreviewResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawEventTriggersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def preview_filter(
        self, *, trigger_configuration: EventTriggerConfig, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EventTriggerPreviewResponse]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        trigger_configuration : EventTriggerConfig

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EventTriggerPreviewResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "event-triggers/filter-preview",
            method="POST",
            json={
                "triggerConfiguration": convert_and_respect_annotation_metadata(
                    object_=trigger_configuration, annotation=EventTriggerConfig, direction="write"
                ),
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
                    EventTriggerPreviewResponse,
                    parse_obj_as(
                        type_=EventTriggerPreviewResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
