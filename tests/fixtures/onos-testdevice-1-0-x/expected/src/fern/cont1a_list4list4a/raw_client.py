

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.cont1a_list4list4a import Cont1AList4List4A
from ..types.cont1a_list4list4a_list import Cont1AList4List4AList
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCont1AList4List4AClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_cont1a_list4list4a_list(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Cont1AList4List4AList]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Cont1AList4List4AList]
            GET OK 200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/list4/{encode_path_param(id)}/list4a",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Cont1AList4List4AList,
                    parse_obj_as(
                        type_=Cont1AList4List4AList,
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

    def get_cont1a_list4list4a(
        self, target: str, id: str, fkey1: str, fkey2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Cont1AList4List4A]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        fkey1 : str
            key {fkey1}

        fkey2 : str
            key {fkey2}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Cont1AList4List4A]
            GET OK 200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/list4/{encode_path_param(id)}/list4a/{encode_path_param(fkey1)}/{encode_path_param(fkey2)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Cont1AList4List4A,
                    parse_obj_as(
                        type_=Cont1AList4List4A,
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

    def post_cont1a_list4list4a(
        self,
        target: str,
        id: str,
        fkey1_: str,
        fkey2_: str,
        *,
        fkey1: str,
        fkey2: int,
        displayname: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        fkey1_ : str
            key {fkey1}

        fkey2_ : str
            key {fkey2}

        fkey1 : str
            foreign key 1 - ref to list5a/key1

        fkey2 : int
            foreign key 2 - ref to list5a/key2

        displayname : typing.Optional[str]
            an optional display name attribute with 2 different length ranges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/list4/{encode_path_param(id)}/list4a/{encode_path_param(fkey1_)}/{encode_path_param(fkey2_)}",
            method="POST",
            json={
                "displayname": displayname,
                "fkey1": fkey1,
                "fkey2": fkey2,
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

    def delete_cont1a_list4list4a(
        self, target: str, id: str, fkey1: str, fkey2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        fkey1 : str
            key {fkey1}

        fkey2 : str
            key {fkey2}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/list4/{encode_path_param(id)}/list4a/{encode_path_param(fkey1)}/{encode_path_param(fkey2)}",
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


class AsyncRawCont1AList4List4AClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_cont1a_list4list4a_list(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Cont1AList4List4AList]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Cont1AList4List4AList]
            GET OK 200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/list4/{encode_path_param(id)}/list4a",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Cont1AList4List4AList,
                    parse_obj_as(
                        type_=Cont1AList4List4AList,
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

    async def get_cont1a_list4list4a(
        self, target: str, id: str, fkey1: str, fkey2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Cont1AList4List4A]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        fkey1 : str
            key {fkey1}

        fkey2 : str
            key {fkey2}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Cont1AList4List4A]
            GET OK 200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/list4/{encode_path_param(id)}/list4a/{encode_path_param(fkey1)}/{encode_path_param(fkey2)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Cont1AList4List4A,
                    parse_obj_as(
                        type_=Cont1AList4List4A,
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

    async def post_cont1a_list4list4a(
        self,
        target: str,
        id: str,
        fkey1_: str,
        fkey2_: str,
        *,
        fkey1: str,
        fkey2: int,
        displayname: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        fkey1_ : str
            key {fkey1}

        fkey2_ : str
            key {fkey2}

        fkey1 : str
            foreign key 1 - ref to list5a/key1

        fkey2 : int
            foreign key 2 - ref to list5a/key2

        displayname : typing.Optional[str]
            an optional display name attribute with 2 different length ranges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/list4/{encode_path_param(id)}/list4a/{encode_path_param(fkey1_)}/{encode_path_param(fkey2_)}",
            method="POST",
            json={
                "displayname": displayname,
                "fkey1": fkey1,
                "fkey2": fkey2,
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

    async def delete_cont1a_list4list4a(
        self, target: str, id: str, fkey1: str, fkey2: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        fkey1 : str
            key {fkey1}

        fkey2 : str
            key {fkey2}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a/list4/{encode_path_param(id)}/list4a/{encode_path_param(fkey1)}/{encode_path_param(fkey2)}",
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
