

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.cont1a import Cont1A
from ..types.cont1a_cont2a import Cont1ACont2A
from ..types.cont1a_list2a_list import Cont1AList2AList
from ..types.cont1a_list4list import Cont1AList4List
from ..types.cont1a_list5list import Cont1AList5List
from ..types.cont1b_state import Cont1BState
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def getcont1a(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Cont1A]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Cont1A]
            GET OK 200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Cont1A,
                    parse_obj_as(
                        type_=Cont1A,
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

    def postcont1a(
        self,
        target: str,
        *,
        cont2a: typing.Optional[Cont1ACont2A] = OMIT,
        leaf1a: typing.Optional[str] = OMIT,
        list2a: typing.Optional[Cont1AList2AList] = OMIT,
        list4: typing.Optional[Cont1AList4List] = OMIT,
        list5: typing.Optional[Cont1AList5List] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        cont2a : typing.Optional[Cont1ACont2A]

        leaf1a : typing.Optional[str]
            Leaf inside Container 1a

        list2a : typing.Optional[Cont1AList2AList]

        list4 : typing.Optional[Cont1AList4List]

        list5 : typing.Optional[Cont1AList5List]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a",
            method="POST",
            json={
                "cont2a": convert_and_respect_annotation_metadata(
                    object_=cont2a, annotation=Cont1ACont2A, direction="write"
                ),
                "leaf1a": leaf1a,
                "list2a": convert_and_respect_annotation_metadata(
                    object_=list2a, annotation=Cont1AList2AList, direction="write"
                ),
                "list4": convert_and_respect_annotation_metadata(
                    object_=list4, annotation=Cont1AList4List, direction="write"
                ),
                "list5": convert_and_respect_annotation_metadata(
                    object_=list5, annotation=Cont1AList5List, direction="write"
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
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def deletecont1a(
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
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a",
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

    def getcont1b_state(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Cont1BState]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Cont1BState]
            GET OK 200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1b-state",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Cont1BState,
                    parse_obj_as(
                        type_=Cont1BState,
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


class AsyncRawClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def getcont1a(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Cont1A]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Cont1A]
            GET OK 200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Cont1A,
                    parse_obj_as(
                        type_=Cont1A,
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

    async def postcont1a(
        self,
        target: str,
        *,
        cont2a: typing.Optional[Cont1ACont2A] = OMIT,
        leaf1a: typing.Optional[str] = OMIT,
        list2a: typing.Optional[Cont1AList2AList] = OMIT,
        list4: typing.Optional[Cont1AList4List] = OMIT,
        list5: typing.Optional[Cont1AList5List] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        cont2a : typing.Optional[Cont1ACont2A]

        leaf1a : typing.Optional[str]
            Leaf inside Container 1a

        list2a : typing.Optional[Cont1AList2AList]

        list4 : typing.Optional[Cont1AList4List]

        list5 : typing.Optional[Cont1AList5List]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a",
            method="POST",
            json={
                "cont2a": convert_and_respect_annotation_metadata(
                    object_=cont2a, annotation=Cont1ACont2A, direction="write"
                ),
                "leaf1a": leaf1a,
                "list2a": convert_and_respect_annotation_metadata(
                    object_=list2a, annotation=Cont1AList2AList, direction="write"
                ),
                "list4": convert_and_respect_annotation_metadata(
                    object_=list4, annotation=Cont1AList4List, direction="write"
                ),
                "list5": convert_and_respect_annotation_metadata(
                    object_=list5, annotation=Cont1AList5List, direction="write"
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
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def deletecont1a(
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
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1a",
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

    async def getcont1b_state(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Cont1BState]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Cont1BState]
            GET OK 200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/cont1b-state",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Cont1BState,
                    parse_obj_as(
                        type_=Cont1BState,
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
