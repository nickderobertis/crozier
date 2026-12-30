

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_found_error import NotFoundError
from ..types.note import Note
from ..types.note_input_color import NoteInputColor
from ..types.success import Success
from .types.get_api_notes_request_filter import GetApiNotesRequestFilter
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawNotesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_notes(
        self,
        *,
        filter: typing.Optional[GetApiNotesRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Note]]:
        """
        Parameters
        ----------
        filter : typing.Optional[GetApiNotesRequestFilter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Note]]
            Array of notes
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/notes",
            method="GET",
            params={
                "filter": filter,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Note],
                    parse_obj_as(
                        type_=typing.List[Note],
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

    def create_a_note(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        color: typing.Optional[NoteInputColor] = OMIT,
        pinned: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        trashed: typing.Optional[bool] = OMIT,
        checklist_mode: typing.Optional[bool] = OMIT,
        sort_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Note]:
        """
        Parameters
        ----------
        id : typing.Optional[str]
            Optional — generated if omitted

        title : typing.Optional[str]

        content : typing.Optional[str]

        color : typing.Optional[NoteInputColor]

        pinned : typing.Optional[bool]

        archived : typing.Optional[bool]

        trashed : typing.Optional[bool]

        checklist_mode : typing.Optional[bool]

        sort_order : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Note]
            Created note
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/notes",
            method="POST",
            json={
                "id": id,
                "title": title,
                "content": content,
                "color": color,
                "pinned": pinned,
                "archived": archived,
                "trashed": trashed,
                "checklistMode": checklist_mode,
                "sortOrder": sort_order,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Note,
                    parse_obj_as(
                        type_=Note,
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

    def get_a_note(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Note]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Note]
            Note with tags
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/notes/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Note,
                    parse_obj_as(
                        type_=Note,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def permanently_delete_a_note(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Success]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Success]
            Deleted
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/notes/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Success,
                    parse_obj_as(
                        type_=Success,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def update_a_note(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        color: typing.Optional[NoteInputColor] = OMIT,
        pinned: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        trashed: typing.Optional[bool] = OMIT,
        checklist_mode: typing.Optional[bool] = OMIT,
        sort_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Note]:
        """
        Partial update — only include changed fields.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]
            Optional — generated if omitted

        title : typing.Optional[str]

        content : typing.Optional[str]

        color : typing.Optional[NoteInputColor]

        pinned : typing.Optional[bool]

        archived : typing.Optional[bool]

        trashed : typing.Optional[bool]

        checklist_mode : typing.Optional[bool]

        sort_order : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Note]
            Updated note
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/notes/{encode_path_param(id_)}",
            method="PATCH",
            json={
                "id": id,
                "title": title,
                "content": content,
                "color": color,
                "pinned": pinned,
                "archived": archived,
                "trashed": trashed,
                "checklistMode": checklist_mode,
                "sortOrder": sort_order,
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
                    Note,
                    parse_obj_as(
                        type_=Note,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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


class AsyncRawNotesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_notes(
        self,
        *,
        filter: typing.Optional[GetApiNotesRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Note]]:
        """
        Parameters
        ----------
        filter : typing.Optional[GetApiNotesRequestFilter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Note]]
            Array of notes
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/notes",
            method="GET",
            params={
                "filter": filter,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Note],
                    parse_obj_as(
                        type_=typing.List[Note],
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

    async def create_a_note(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        color: typing.Optional[NoteInputColor] = OMIT,
        pinned: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        trashed: typing.Optional[bool] = OMIT,
        checklist_mode: typing.Optional[bool] = OMIT,
        sort_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Note]:
        """
        Parameters
        ----------
        id : typing.Optional[str]
            Optional — generated if omitted

        title : typing.Optional[str]

        content : typing.Optional[str]

        color : typing.Optional[NoteInputColor]

        pinned : typing.Optional[bool]

        archived : typing.Optional[bool]

        trashed : typing.Optional[bool]

        checklist_mode : typing.Optional[bool]

        sort_order : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Note]
            Created note
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/notes",
            method="POST",
            json={
                "id": id,
                "title": title,
                "content": content,
                "color": color,
                "pinned": pinned,
                "archived": archived,
                "trashed": trashed,
                "checklistMode": checklist_mode,
                "sortOrder": sort_order,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Note,
                    parse_obj_as(
                        type_=Note,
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

    async def get_a_note(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Note]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Note]
            Note with tags
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/notes/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Note,
                    parse_obj_as(
                        type_=Note,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def permanently_delete_a_note(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Success]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Success]
            Deleted
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/notes/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Success,
                    parse_obj_as(
                        type_=Success,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def update_a_note(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        color: typing.Optional[NoteInputColor] = OMIT,
        pinned: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        trashed: typing.Optional[bool] = OMIT,
        checklist_mode: typing.Optional[bool] = OMIT,
        sort_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Note]:
        """
        Partial update — only include changed fields.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]
            Optional — generated if omitted

        title : typing.Optional[str]

        content : typing.Optional[str]

        color : typing.Optional[NoteInputColor]

        pinned : typing.Optional[bool]

        archived : typing.Optional[bool]

        trashed : typing.Optional[bool]

        checklist_mode : typing.Optional[bool]

        sort_order : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Note]
            Updated note
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/notes/{encode_path_param(id_)}",
            method="PATCH",
            json={
                "id": id,
                "title": title,
                "content": content,
                "color": color,
                "pinned": pinned,
                "archived": archived,
                "trashed": trashed,
                "checklistMode": checklist_mode,
                "sortOrder": sort_order,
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
                    Note,
                    parse_obj_as(
                        type_=Note,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
