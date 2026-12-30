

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
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.base_detail_response import BaseDetailResponse
from ..types.http_validation_error import HttpValidationError
from ..types.json_dict_input import JsonDictInput
from ..types.log_entry_response import LogEntryResponse
from .types.entries_get_log_entry_response import EntriesGetLogEntryResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEntriesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_log_entries(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[LogEntryResponse]]:
        """
        Endpoint to list all log entries.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LogEntryResponse]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "entries",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LogEntryResponse],
                    parse_obj_as(
                        type_=typing.List[LogEntryResponse],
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

    def create_log_entry(
        self,
        *,
        tracked_item_id: int,
        action: str,
        details: JsonDictInput,
        notes: typing.Optional[str] = OMIT,
        performed_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LogEntryResponse]:
        """
        Endpoint to create a new log entry.

        Parameters
        ----------
        tracked_item_id : int

        action : str

        details : JsonDictInput

        notes : typing.Optional[str]

        performed_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LogEntryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "entries",
            method="POST",
            json={
                "trackedItemId": tracked_item_id,
                "action": action,
                "notes": notes,
                "details": convert_and_respect_annotation_metadata(
                    object_=details, annotation=JsonDictInput, direction="write"
                ),
                "performedAt": performed_at,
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
                    LogEntryResponse,
                    parse_obj_as(
                        type_=LogEntryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def get_log_entry(
        self,
        entry_id: int,
        *,
        extra: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EntriesGetLogEntryResponse]:
        """
        Endpoint to get a log entry by ID, with optional extra data.

        Parameters
        ----------
        entry_id : int

        extra : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EntriesGetLogEntryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"entries/{encode_path_param(entry_id)}",
            method="GET",
            params={
                "extra": extra,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EntriesGetLogEntryResponse,
                    parse_obj_as(
                        type_=EntriesGetLogEntryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def delete_log_entry(
        self, entry_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BaseDetailResponse]:
        """
        Endpoint to delete a log entry.

        Parameters
        ----------
        entry_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BaseDetailResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"entries/{encode_path_param(entry_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseDetailResponse,
                    parse_obj_as(
                        type_=BaseDetailResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def update_log_entry(
        self,
        entry_id: int,
        *,
        tracked_item_id: int,
        action: str,
        details: JsonDictInput,
        notes: typing.Optional[str] = OMIT,
        performed_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LogEntryResponse]:
        """
        Endpoint to update an existing log entry.

        Parameters
        ----------
        entry_id : int

        tracked_item_id : int

        action : str

        details : JsonDictInput

        notes : typing.Optional[str]

        performed_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LogEntryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"entries/{encode_path_param(entry_id)}",
            method="PATCH",
            json={
                "trackedItemId": tracked_item_id,
                "action": action,
                "notes": notes,
                "details": convert_and_respect_annotation_metadata(
                    object_=details, annotation=JsonDictInput, direction="write"
                ),
                "performedAt": performed_at,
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
                    LogEntryResponse,
                    parse_obj_as(
                        type_=LogEntryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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


class AsyncRawEntriesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_log_entries(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[LogEntryResponse]]:
        """
        Endpoint to list all log entries.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LogEntryResponse]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "entries",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LogEntryResponse],
                    parse_obj_as(
                        type_=typing.List[LogEntryResponse],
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

    async def create_log_entry(
        self,
        *,
        tracked_item_id: int,
        action: str,
        details: JsonDictInput,
        notes: typing.Optional[str] = OMIT,
        performed_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LogEntryResponse]:
        """
        Endpoint to create a new log entry.

        Parameters
        ----------
        tracked_item_id : int

        action : str

        details : JsonDictInput

        notes : typing.Optional[str]

        performed_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LogEntryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "entries",
            method="POST",
            json={
                "trackedItemId": tracked_item_id,
                "action": action,
                "notes": notes,
                "details": convert_and_respect_annotation_metadata(
                    object_=details, annotation=JsonDictInput, direction="write"
                ),
                "performedAt": performed_at,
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
                    LogEntryResponse,
                    parse_obj_as(
                        type_=LogEntryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def get_log_entry(
        self,
        entry_id: int,
        *,
        extra: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EntriesGetLogEntryResponse]:
        """
        Endpoint to get a log entry by ID, with optional extra data.

        Parameters
        ----------
        entry_id : int

        extra : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EntriesGetLogEntryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"entries/{encode_path_param(entry_id)}",
            method="GET",
            params={
                "extra": extra,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EntriesGetLogEntryResponse,
                    parse_obj_as(
                        type_=EntriesGetLogEntryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def delete_log_entry(
        self, entry_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BaseDetailResponse]:
        """
        Endpoint to delete a log entry.

        Parameters
        ----------
        entry_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BaseDetailResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"entries/{encode_path_param(entry_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseDetailResponse,
                    parse_obj_as(
                        type_=BaseDetailResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def update_log_entry(
        self,
        entry_id: int,
        *,
        tracked_item_id: int,
        action: str,
        details: JsonDictInput,
        notes: typing.Optional[str] = OMIT,
        performed_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LogEntryResponse]:
        """
        Endpoint to update an existing log entry.

        Parameters
        ----------
        entry_id : int

        tracked_item_id : int

        action : str

        details : JsonDictInput

        notes : typing.Optional[str]

        performed_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LogEntryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"entries/{encode_path_param(entry_id)}",
            method="PATCH",
            json={
                "trackedItemId": tracked_item_id,
                "action": action,
                "notes": notes,
                "details": convert_and_respect_annotation_metadata(
                    object_=details, annotation=JsonDictInput, direction="write"
                ),
                "performedAt": performed_at,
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
                    LogEntryResponse,
                    parse_obj_as(
                        type_=LogEntryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
