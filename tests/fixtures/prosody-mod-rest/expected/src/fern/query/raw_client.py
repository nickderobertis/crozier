

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.iq_pong import IqPong
from ..types.iq_result_version import IqResultVersion
from ..types.stanza import Stanza
from ..types.to import To
from .types.get_rest_upload_request_to_response import GetRestUploadRequestToResponse
from pydantic import ValidationError


class RawQueryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def ping_a_local_or_remote_server_or_other_entity(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[IqPong]:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IqPong]
            Test reachability of some address
        """
        _response = self._client_wrapper.httpx_client.request(
            f"rest/ping/{encode_path_param(to)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IqPong,
                    parse_obj_as(
                        type_=IqPong,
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

    def ask_what_software_version_is_used(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[IqResultVersion]:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IqResultVersion]
            Version query response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"rest/version/{encode_path_param(to)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IqResultVersion,
                    parse_obj_as(
                        type_=IqResultVersion,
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

    def query_a_remote_entity_for_supported_features(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Stanza]:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"rest/disco/{encode_path_param(to)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    def query_an_entity_for_related_services_chat_rooms_or_other_items(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Stanza]:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"rest/items/{encode_path_param(to)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    def query_for_external_services_usually_stun_and_turn(
        self, to: To, *, type: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Stanza]:
        """
        Parameters
        ----------
        to : To

        type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"rest/extdisco/{encode_path_param(to)}",
            method="GET",
            params={
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    def query_a_message_archive(
        self,
        to: To,
        *,
        with_: typing.Optional[str] = None,
        start: typing.Optional[str] = None,
        end: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        after_id: typing.Optional[str] = None,
        ids: typing.Optional[str] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        max: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Stanza]:
        """
        Parameters
        ----------
        to : To

        with_ : typing.Optional[str]

        start : typing.Optional[str]

        end : typing.Optional[str]

        before_id : typing.Optional[str]

        after_id : typing.Optional[str]

        ids : typing.Optional[str]
            comma-separated list of archive ids

        after : typing.Optional[str]

        before : typing.Optional[str]

        max : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"rest/archive/{encode_path_param(to)}",
            method="GET",
            params={
                "with": with_,
                "start": start,
                "end": end,
                "before-id": before_id,
                "after-id": after_id,
                "ids": ids,
                "after": after,
                "before": before,
                "max": max,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    def query_last_activity_of_an_entity_sometimes_used_as_uptime_for_servers(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Stanza]:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"rest/lastactivity/{encode_path_param(to)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    def query_an_entity_for_statistics(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Stanza]:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"rest/stats/{encode_path_param(to)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    def request_space_for_uploading_a_file_to_the_server(
        self,
        to: To,
        *,
        filename: str,
        size: int,
        content_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetRestUploadRequestToResponse]:
        """
        Parameters
        ----------
        to : To

        filename : str

        size : int

        content_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetRestUploadRequestToResponse]
            Successful slot request.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"rest/upload_request/{encode_path_param(to)}",
            method="GET",
            params={
                "filename": filename,
                "size": size,
                "content-type": content_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetRestUploadRequestToResponse,
                    parse_obj_as(
                        type_=GetRestUploadRequestToResponse,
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


class AsyncRawQueryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def ping_a_local_or_remote_server_or_other_entity(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[IqPong]:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IqPong]
            Test reachability of some address
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"rest/ping/{encode_path_param(to)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IqPong,
                    parse_obj_as(
                        type_=IqPong,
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

    async def ask_what_software_version_is_used(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[IqResultVersion]:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IqResultVersion]
            Version query response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"rest/version/{encode_path_param(to)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IqResultVersion,
                    parse_obj_as(
                        type_=IqResultVersion,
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

    async def query_a_remote_entity_for_supported_features(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Stanza]:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"rest/disco/{encode_path_param(to)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    async def query_an_entity_for_related_services_chat_rooms_or_other_items(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Stanza]:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"rest/items/{encode_path_param(to)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    async def query_for_external_services_usually_stun_and_turn(
        self, to: To, *, type: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Stanza]:
        """
        Parameters
        ----------
        to : To

        type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"rest/extdisco/{encode_path_param(to)}",
            method="GET",
            params={
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    async def query_a_message_archive(
        self,
        to: To,
        *,
        with_: typing.Optional[str] = None,
        start: typing.Optional[str] = None,
        end: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        after_id: typing.Optional[str] = None,
        ids: typing.Optional[str] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        max: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Stanza]:
        """
        Parameters
        ----------
        to : To

        with_ : typing.Optional[str]

        start : typing.Optional[str]

        end : typing.Optional[str]

        before_id : typing.Optional[str]

        after_id : typing.Optional[str]

        ids : typing.Optional[str]
            comma-separated list of archive ids

        after : typing.Optional[str]

        before : typing.Optional[str]

        max : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"rest/archive/{encode_path_param(to)}",
            method="GET",
            params={
                "with": with_,
                "start": start,
                "end": end,
                "before-id": before_id,
                "after-id": after_id,
                "ids": ids,
                "after": after,
                "before": before,
                "max": max,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    async def query_last_activity_of_an_entity_sometimes_used_as_uptime_for_servers(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Stanza]:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"rest/lastactivity/{encode_path_param(to)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    async def query_an_entity_for_statistics(
        self, to: To, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Stanza]:
        """
        Parameters
        ----------
        to : To

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"rest/stats/{encode_path_param(to)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    async def request_space_for_uploading_a_file_to_the_server(
        self,
        to: To,
        *,
        filename: str,
        size: int,
        content_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetRestUploadRequestToResponse]:
        """
        Parameters
        ----------
        to : To

        filename : str

        size : int

        content_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetRestUploadRequestToResponse]
            Successful slot request.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"rest/upload_request/{encode_path_param(to)}",
            method="GET",
            params={
                "filename": filename,
                "size": size,
                "content-type": content_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetRestUploadRequestToResponse,
                    parse_obj_as(
                        type_=GetRestUploadRequestToResponse,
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
