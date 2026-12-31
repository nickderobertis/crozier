

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.unauthorized_error import UnauthorizedError
from ..types.api_key_response import ApiKeyResponse
from ..types.response_item import ResponseItem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawLoginClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def post(
        self, *, password: str, user: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiKeyResponse]:
        """
        For security reasons, most endpoints require an API key for authorization.

        **Such keys are reusable, and can not be deleted by the user (without resetting the device completely), so they should be treated as passwords!
        Currently the device only supports up to 10 API keys.
        If an 11th API key is requested, the first one is revoked and deleted!**

        To create an API key the proof of possession (PoP) is required, which can be found on the ELTAKO code of the device.
        For identification, a username must also be submitted, but currently the only valid user is `admin`.

        After a successful login, it returns the `apiKey` a Json web token [RFC7519](https://datatracker.ietf.org/doc/html/rfc7519) that MUST be added to the Authentication Header of each request to authenticate the requesting user (`Authorization` as the key and the `apiKey` as the value).

        Parameters
        ----------
        password : str
            Proof of possession (PoP)

        user : str
            Username (use `admin`)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiKeyResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "login",
            method="POST",
            json={
                "password": password,
                "user": user,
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
                    ApiKeyResponse,
                    parse_obj_as(
                        type_=ApiKeyResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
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


class AsyncRawLoginClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def post(
        self, *, password: str, user: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiKeyResponse]:
        """
        For security reasons, most endpoints require an API key for authorization.

        **Such keys are reusable, and can not be deleted by the user (without resetting the device completely), so they should be treated as passwords!
        Currently the device only supports up to 10 API keys.
        If an 11th API key is requested, the first one is revoked and deleted!**

        To create an API key the proof of possession (PoP) is required, which can be found on the ELTAKO code of the device.
        For identification, a username must also be submitted, but currently the only valid user is `admin`.

        After a successful login, it returns the `apiKey` a Json web token [RFC7519](https://datatracker.ietf.org/doc/html/rfc7519) that MUST be added to the Authentication Header of each request to authenticate the requesting user (`Authorization` as the key and the `apiKey` as the value).

        Parameters
        ----------
        password : str
            Proof of possession (PoP)

        user : str
            Username (use `admin`)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiKeyResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "login",
            method="POST",
            json={
                "password": password,
                "user": user,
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
                    ApiKeyResponse,
                    parse_obj_as(
                        type_=ApiKeyResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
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
