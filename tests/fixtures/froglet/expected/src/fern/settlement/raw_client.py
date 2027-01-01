

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..types.stripe_webhook_response import StripeWebhookResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSettlementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def stripe_webhook(
        self,
        *,
        stripe_signature: str,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[StripeWebhookResponse]:
        """
        Public Stripe webhook receiver for local/self-hosted Stripe MPP nodes. The route requires `FROGLET_STRIPE_WEBHOOK_SECRET`, verifies the raw request body against the `Stripe-Signature` header, and records each Stripe event id once so retries are idempotent. Use an HTTPS URL in Stripe test or live mode.

        Parameters
        ----------
        stripe_signature : str
            Stripe webhook signature header (`t=...,v1=...`).

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[StripeWebhookResponse]
            Event accepted or duplicate event ignored idempotently.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/webhooks/stripe",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
                "Stripe-Signature": str(stripe_signature) if stripe_signature is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StripeWebhookResponse,
                    parse_obj_as(
                        type_=StripeWebhookResponse,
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
            if _response.status_code == 404:
                raise NotFoundError(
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


class AsyncRawSettlementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def stripe_webhook(
        self,
        *,
        stripe_signature: str,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[StripeWebhookResponse]:
        """
        Public Stripe webhook receiver for local/self-hosted Stripe MPP nodes. The route requires `FROGLET_STRIPE_WEBHOOK_SECRET`, verifies the raw request body against the `Stripe-Signature` header, and records each Stripe event id once so retries are idempotent. Use an HTTPS URL in Stripe test or live mode.

        Parameters
        ----------
        stripe_signature : str
            Stripe webhook signature header (`t=...,v1=...`).

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[StripeWebhookResponse]
            Event accepted or duplicate event ignored idempotently.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/webhooks/stripe",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
                "Stripe-Signature": str(stripe_signature) if stripe_signature is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StripeWebhookResponse,
                    parse_obj_as(
                        type_=StripeWebhookResponse,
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
            if _response.status_code == 404:
                raise NotFoundError(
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
