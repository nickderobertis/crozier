

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from pydantic import ValidationError


class RawAuthClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def callback(
        self,
        *,
        state: str,
        token: typing.Optional[str] = None,
        device_id: typing.Optional[str] = None,
        user_name: typing.Optional[str] = None,
        user_email: typing.Optional[str] = None,
        user_image: typing.Optional[str] = None,
        web_app_url: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        Stores the device token and user identity, then renders an HTML page. Responses are HTML, not JSON.

        Parameters
        ----------
        state : str

        token : typing.Optional[str]

        device_id : typing.Optional[str]

        user_name : typing.Optional[str]

        user_email : typing.Optional[str]

        user_image : typing.Optional[str]

        web_app_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            Connected page
        """
        _response = self._client_wrapper.httpx_client.request(
            "auth/callback",
            method="GET",
            params={
                "state": state,
                "token": token,
                "deviceId": device_id,
                "userName": user_name,
                "userEmail": user_email,
                "userImage": user_image,
                "webAppUrl": web_app_url,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=_response.text)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawAuthClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def callback(
        self,
        *,
        state: str,
        token: typing.Optional[str] = None,
        device_id: typing.Optional[str] = None,
        user_name: typing.Optional[str] = None,
        user_email: typing.Optional[str] = None,
        user_image: typing.Optional[str] = None,
        web_app_url: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        Stores the device token and user identity, then renders an HTML page. Responses are HTML, not JSON.

        Parameters
        ----------
        state : str

        token : typing.Optional[str]

        device_id : typing.Optional[str]

        user_name : typing.Optional[str]

        user_email : typing.Optional[str]

        user_image : typing.Optional[str]

        web_app_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            Connected page
        """
        _response = await self._client_wrapper.httpx_client.request(
            "auth/callback",
            method="GET",
            params={
                "state": state,
                "token": token,
                "deviceId": device_id,
                "userName": user_name,
                "userEmail": user_email,
                "userImage": user_image,
                "webAppUrl": web_app_url,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=_response.text)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
