

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.proxy_check import ProxyCheck
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawProxyChecksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def proxy_checks_verify_proxy_configuration(
        self,
        *,
        domain_id: typing.Optional[str] = OMIT,
        proxy_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProxyCheck]:
        """
        This endpoint can be used to validate that a proxy-enabled domain is operational.
        It tries to verify that the proxy URL provided in the parameters maps to a functional proxy that can reach the Clerk Frontend API.

        You can use this endpoint before you set a proxy URL for a domain. This way you can ensure that switching to proxy-based
        configuration will not lead to downtime for your instance.

        The `proxy_url` parameter allows for testing proxy configurations for domains that don't have a proxy URL yet, or operate on
        a different proxy URL than the one provided. It can also be used to re-validate a domain that is already configured to work with a proxy.

        Parameters
        ----------
        domain_id : typing.Optional[str]
            The ID of the domain that will be updated.

        proxy_url : typing.Optional[str]
            The full URL of the proxy which will forward requests to the Clerk Frontend API for this domain. e.g. https://example.com/__clerk

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProxyCheck]
            Health check information about a domain's proxy configuration validation attempt.
        """
        _response = self._client_wrapper.httpx_client.request(
            "proxy_checks",
            method="POST",
            json={
                "domain_id": domain_id,
                "proxy_url": proxy_url,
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
                    ProxyCheck,
                    parse_obj_as(
                        type_=ProxyCheck,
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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


class AsyncRawProxyChecksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def proxy_checks_verify_proxy_configuration(
        self,
        *,
        domain_id: typing.Optional[str] = OMIT,
        proxy_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProxyCheck]:
        """
        This endpoint can be used to validate that a proxy-enabled domain is operational.
        It tries to verify that the proxy URL provided in the parameters maps to a functional proxy that can reach the Clerk Frontend API.

        You can use this endpoint before you set a proxy URL for a domain. This way you can ensure that switching to proxy-based
        configuration will not lead to downtime for your instance.

        The `proxy_url` parameter allows for testing proxy configurations for domains that don't have a proxy URL yet, or operate on
        a different proxy URL than the one provided. It can also be used to re-validate a domain that is already configured to work with a proxy.

        Parameters
        ----------
        domain_id : typing.Optional[str]
            The ID of the domain that will be updated.

        proxy_url : typing.Optional[str]
            The full URL of the proxy which will forward requests to the Clerk Frontend API for this domain. e.g. https://example.com/__clerk

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProxyCheck]
            Health check information about a domain's proxy configuration validation attempt.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "proxy_checks",
            method="POST",
            json={
                "domain_id": domain_id,
                "proxy_url": proxy_url,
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
                    ProxyCheck,
                    parse_obj_as(
                        type_=ProxyCheck,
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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
