

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.cont1a_cont2a import Cont1ACont2A
from ..types.cont1a_cont2a_leaf2e import Cont1ACont2ALeaf2E
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCont1AClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_cont1a_cont2a(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Cont1ACont2A]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Cont1ACont2A]
            GET OK 200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/cont2a",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Cont1ACont2A,
                    parse_obj_as(
                        type_=Cont1ACont2A,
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

    def post_cont1a_cont2a(
        self,
        target: str,
        *,
        leaf2b: int,
        leaf2a: typing.Optional[int] = OMIT,
        leaf2c: typing.Optional[str] = OMIT,
        leaf2d: typing.Optional[int] = OMIT,
        leaf2e: typing.Optional[Cont1ACont2ALeaf2E] = OMIT,
        leaf2f: typing.Optional[str] = OMIT,
        leaf2g: typing.Optional[bool] = OMIT,
        leaf2h: typing.Optional[str] = OMIT,
        leaf2i: typing.Optional[dt.datetime] = OMIT,
        leaf2j: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        leaf2b : int
            Voltage leaf inside Container 2a

        leaf2a : typing.Optional[int]
            Numeric leaf inside Container 2a

        leaf2c : typing.Optional[str]
            Read only leaf inside Container 2a

        leaf2d : typing.Optional[int]
            Another integer inside Container 2a

        leaf2e : typing.Optional[Cont1ACont2ALeaf2E]

        leaf2f : typing.Optional[str]
            binary leaf inside container 2a

        leaf2g : typing.Optional[bool]
            Boolean leaf inside Container 2a

        leaf2h : typing.Optional[str]
            UUID leaf inside Container 2a

        leaf2i : typing.Optional[dt.datetime]
            Date and Time leaf inside Container 2a

        leaf2j : typing.Optional[str]
            yang-identifier leaf inside Container 2a

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/cont2a",
            method="POST",
            json={
                "leaf2a": leaf2a,
                "leaf2b": leaf2b,
                "leaf2c": leaf2c,
                "leaf2d": leaf2d,
                "leaf2e": leaf2e,
                "leaf2f": leaf2f,
                "leaf2g": leaf2g,
                "leaf2h": leaf2h,
                "leaf2i": leaf2i,
                "leaf2j": leaf2j,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_cont1a_cont2a(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/cont2a",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawCont1AClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_cont1a_cont2a(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Cont1ACont2A]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Cont1ACont2A]
            GET OK 200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/cont2a",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Cont1ACont2A,
                    parse_obj_as(
                        type_=Cont1ACont2A,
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

    async def post_cont1a_cont2a(
        self,
        target: str,
        *,
        leaf2b: int,
        leaf2a: typing.Optional[int] = OMIT,
        leaf2c: typing.Optional[str] = OMIT,
        leaf2d: typing.Optional[int] = OMIT,
        leaf2e: typing.Optional[Cont1ACont2ALeaf2E] = OMIT,
        leaf2f: typing.Optional[str] = OMIT,
        leaf2g: typing.Optional[bool] = OMIT,
        leaf2h: typing.Optional[str] = OMIT,
        leaf2i: typing.Optional[dt.datetime] = OMIT,
        leaf2j: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        leaf2b : int
            Voltage leaf inside Container 2a

        leaf2a : typing.Optional[int]
            Numeric leaf inside Container 2a

        leaf2c : typing.Optional[str]
            Read only leaf inside Container 2a

        leaf2d : typing.Optional[int]
            Another integer inside Container 2a

        leaf2e : typing.Optional[Cont1ACont2ALeaf2E]

        leaf2f : typing.Optional[str]
            binary leaf inside container 2a

        leaf2g : typing.Optional[bool]
            Boolean leaf inside Container 2a

        leaf2h : typing.Optional[str]
            UUID leaf inside Container 2a

        leaf2i : typing.Optional[dt.datetime]
            Date and Time leaf inside Container 2a

        leaf2j : typing.Optional[str]
            yang-identifier leaf inside Container 2a

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/cont2a",
            method="POST",
            json={
                "leaf2a": leaf2a,
                "leaf2b": leaf2b,
                "leaf2c": leaf2c,
                "leaf2d": leaf2d,
                "leaf2e": leaf2e,
                "leaf2f": leaf2f,
                "leaf2g": leaf2g,
                "leaf2h": leaf2h,
                "leaf2i": leaf2i,
                "leaf2j": leaf2j,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_cont1a_cont2a(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/cont2a",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
