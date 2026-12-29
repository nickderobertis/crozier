

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.create_webhook_endpoint_request_events_item import CreateWebhookEndpointRequestEventsItem
from .types.create_webhook_endpoint_response import CreateWebhookEndpointResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawWebhooksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_webhook_endpoint(
        self,
        *,
        url: str,
        events: typing.Sequence[CreateWebhookEndpointRequestEventsItem],
        description: typing.Optional[str] = OMIT,
        secret: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateWebhookEndpointResponse]:
        """
        Register a URL to receive event notifications. VaultPay signs all webhook
        payloads with HMAC-SHA256. See the [Webhook Verification Guide](#) for details.

        **Retry policy:** Failed deliveries are retried up to 5 times with exponential
        backoff (1min, 5min, 30min, 2hr, 24hr).

        Parameters
        ----------
        url : str
            The HTTPS URL that will receive webhook events

        events : typing.Sequence[CreateWebhookEndpointRequestEventsItem]
            List of event types to subscribe to. Use `["*"]` for all events.

        description : typing.Optional[str]
            Optional description for this endpoint

        secret : typing.Optional[str]
            Optional custom signing secret. If omitted, VaultPay generates one.
            Must be at least 32 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateWebhookEndpointResponse]
            Webhook endpoint created
        """
        _response = self._client_wrapper.httpx_client.request(
            "webhooks/endpoints",
            method="POST",
            json={
                "url": url,
                "events": events,
                "description": description,
                "secret": secret,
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
                    CreateWebhookEndpointResponse,
                    parse_obj_as(
                        type_=CreateWebhookEndpointResponse,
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


class AsyncRawWebhooksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_webhook_endpoint(
        self,
        *,
        url: str,
        events: typing.Sequence[CreateWebhookEndpointRequestEventsItem],
        description: typing.Optional[str] = OMIT,
        secret: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateWebhookEndpointResponse]:
        """
        Register a URL to receive event notifications. VaultPay signs all webhook
        payloads with HMAC-SHA256. See the [Webhook Verification Guide](#) for details.

        **Retry policy:** Failed deliveries are retried up to 5 times with exponential
        backoff (1min, 5min, 30min, 2hr, 24hr).

        Parameters
        ----------
        url : str
            The HTTPS URL that will receive webhook events

        events : typing.Sequence[CreateWebhookEndpointRequestEventsItem]
            List of event types to subscribe to. Use `["*"]` for all events.

        description : typing.Optional[str]
            Optional description for this endpoint

        secret : typing.Optional[str]
            Optional custom signing secret. If omitted, VaultPay generates one.
            Must be at least 32 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateWebhookEndpointResponse]
            Webhook endpoint created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "webhooks/endpoints",
            method="POST",
            json={
                "url": url,
                "events": events,
                "description": description,
                "secret": secret,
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
                    CreateWebhookEndpointResponse,
                    parse_obj_as(
                        type_=CreateWebhookEndpointResponse,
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
