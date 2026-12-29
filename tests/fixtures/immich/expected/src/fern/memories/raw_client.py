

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
from ..types.bulk_id_response_dto import BulkIdResponseDto
from ..types.memory_data_dto import MemoryDataDto
from ..types.memory_response_dto import MemoryResponseDto
from ..types.memory_search_order import MemorySearchOrder
from ..types.memory_statistics_response_dto import MemoryStatisticsResponseDto
from ..types.memory_type import MemoryType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMemoriesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def search_memories(
        self,
        *,
        for_: typing.Optional[dt.date] = None,
        id: typing.Optional[str] = None,
        is_saved: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        is_upcoming: typing.Optional[bool] = None,
        order: typing.Optional[MemorySearchOrder] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        type: typing.Optional[MemoryType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[MemoryResponseDto]]:
        """
        Retrieve a list of memories. Memories are sorted descending by creation date by default, although they can also be sorted in ascending order, or randomly.

        Parameters
        ----------
        for_ : typing.Optional[dt.date]
            Filter by date

        id : typing.Optional[str]
            Memory ID

        is_saved : typing.Optional[bool]
            Filter by saved status

        is_trashed : typing.Optional[bool]
            Include trashed memories

        is_upcoming : typing.Optional[bool]
            Filter by memories that have not been shown yet

        order : typing.Optional[MemorySearchOrder]

        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Number of memories to return

        type : typing.Optional[MemoryType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MemoryResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "memories",
            method="GET",
            params={
                "for": str(for_) if for_ is not None else None,
                "id": id,
                "isSaved": is_saved,
                "isTrashed": is_trashed,
                "isUpcoming": is_upcoming,
                "order": order,
                "page": page,
                "size": size,
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MemoryResponseDto],
                    parse_obj_as(
                        type_=typing.List[MemoryResponseDto],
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

    def create_memory(
        self,
        *,
        data: MemoryDataDto,
        memory_at: dt.datetime,
        type: MemoryType,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        hide_at: typing.Optional[dt.datetime] = OMIT,
        is_saved: typing.Optional[bool] = OMIT,
        seen_at: typing.Optional[dt.datetime] = OMIT,
        show_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MemoryResponseDto]:
        """
        Create a new memory by providing a name, description, and a list of asset IDs to include in the memory.

        Parameters
        ----------
        data : MemoryDataDto

        memory_at : dt.datetime
            Memory date

        type : MemoryType

        asset_ids : typing.Optional[typing.Sequence[str]]
            Asset IDs to associate with memory

        hide_at : typing.Optional[dt.datetime]
            Date when memory should be hidden

        is_saved : typing.Optional[bool]
            Is memory saved

        seen_at : typing.Optional[dt.datetime]
            Date when memory was seen

        show_at : typing.Optional[dt.datetime]
            Date when memory should be shown

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MemoryResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "memories",
            method="POST",
            json={
                "assetIds": asset_ids,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=MemoryDataDto, direction="write"
                ),
                "hideAt": hide_at,
                "isSaved": is_saved,
                "memoryAt": memory_at,
                "seenAt": seen_at,
                "showAt": show_at,
                "type": type,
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
                    MemoryResponseDto,
                    parse_obj_as(
                        type_=MemoryResponseDto,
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

    def statistics(
        self,
        *,
        for_: typing.Optional[dt.date] = None,
        id: typing.Optional[str] = None,
        is_saved: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        is_upcoming: typing.Optional[bool] = None,
        order: typing.Optional[MemorySearchOrder] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        type: typing.Optional[MemoryType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MemoryStatisticsResponseDto]:
        """
        Retrieve statistics about memories, such as total count and other relevant metrics.

        Parameters
        ----------
        for_ : typing.Optional[dt.date]
            Filter by date

        id : typing.Optional[str]
            Memory ID

        is_saved : typing.Optional[bool]
            Filter by saved status

        is_trashed : typing.Optional[bool]
            Include trashed memories

        is_upcoming : typing.Optional[bool]
            Filter by memories that have not been shown yet

        order : typing.Optional[MemorySearchOrder]

        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Number of memories to return

        type : typing.Optional[MemoryType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MemoryStatisticsResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "memories/statistics",
            method="GET",
            params={
                "for": str(for_) if for_ is not None else None,
                "id": id,
                "isSaved": is_saved,
                "isTrashed": is_trashed,
                "isUpcoming": is_upcoming,
                "order": order,
                "page": page,
                "size": size,
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MemoryStatisticsResponseDto,
                    parse_obj_as(
                        type_=MemoryStatisticsResponseDto,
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

    def get_memory(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MemoryResponseDto]:
        """
        Retrieve a specific memory by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MemoryResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"memories/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MemoryResponseDto,
                    parse_obj_as(
                        type_=MemoryResponseDto,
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

    def update_memory(
        self,
        id: str,
        *,
        is_saved: typing.Optional[bool] = OMIT,
        memory_at: typing.Optional[dt.datetime] = OMIT,
        seen_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MemoryResponseDto]:
        """
        Update an existing memory by its ID.

        Parameters
        ----------
        id : str

        is_saved : typing.Optional[bool]
            Is memory saved

        memory_at : typing.Optional[dt.datetime]
            Memory date

        seen_at : typing.Optional[dt.datetime]
            Date when memory was seen

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MemoryResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"memories/{encode_path_param(id)}",
            method="PUT",
            json={
                "isSaved": is_saved,
                "memoryAt": memory_at,
                "seenAt": seen_at,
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
                    MemoryResponseDto,
                    parse_obj_as(
                        type_=MemoryResponseDto,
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

    def delete_memory(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete a specific memory by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"memories/{encode_path_param(id)}",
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

    def add_memory_assets(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[BulkIdResponseDto]]:
        """
        Add a list of asset IDs to a specific memory.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[BulkIdResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"memories/{encode_path_param(id)}/assets",
            method="PUT",
            json={
                "ids": ids,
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
                    typing.List[BulkIdResponseDto],
                    parse_obj_as(
                        type_=typing.List[BulkIdResponseDto],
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

    def remove_memory_assets(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[BulkIdResponseDto]]:
        """
        Remove a list of asset IDs from a specific memory.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[BulkIdResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"memories/{encode_path_param(id)}/assets",
            method="DELETE",
            json={
                "ids": ids,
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
                    typing.List[BulkIdResponseDto],
                    parse_obj_as(
                        type_=typing.List[BulkIdResponseDto],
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


class AsyncRawMemoriesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def search_memories(
        self,
        *,
        for_: typing.Optional[dt.date] = None,
        id: typing.Optional[str] = None,
        is_saved: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        is_upcoming: typing.Optional[bool] = None,
        order: typing.Optional[MemorySearchOrder] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        type: typing.Optional[MemoryType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[MemoryResponseDto]]:
        """
        Retrieve a list of memories. Memories are sorted descending by creation date by default, although they can also be sorted in ascending order, or randomly.

        Parameters
        ----------
        for_ : typing.Optional[dt.date]
            Filter by date

        id : typing.Optional[str]
            Memory ID

        is_saved : typing.Optional[bool]
            Filter by saved status

        is_trashed : typing.Optional[bool]
            Include trashed memories

        is_upcoming : typing.Optional[bool]
            Filter by memories that have not been shown yet

        order : typing.Optional[MemorySearchOrder]

        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Number of memories to return

        type : typing.Optional[MemoryType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MemoryResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "memories",
            method="GET",
            params={
                "for": str(for_) if for_ is not None else None,
                "id": id,
                "isSaved": is_saved,
                "isTrashed": is_trashed,
                "isUpcoming": is_upcoming,
                "order": order,
                "page": page,
                "size": size,
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MemoryResponseDto],
                    parse_obj_as(
                        type_=typing.List[MemoryResponseDto],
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

    async def create_memory(
        self,
        *,
        data: MemoryDataDto,
        memory_at: dt.datetime,
        type: MemoryType,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        hide_at: typing.Optional[dt.datetime] = OMIT,
        is_saved: typing.Optional[bool] = OMIT,
        seen_at: typing.Optional[dt.datetime] = OMIT,
        show_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MemoryResponseDto]:
        """
        Create a new memory by providing a name, description, and a list of asset IDs to include in the memory.

        Parameters
        ----------
        data : MemoryDataDto

        memory_at : dt.datetime
            Memory date

        type : MemoryType

        asset_ids : typing.Optional[typing.Sequence[str]]
            Asset IDs to associate with memory

        hide_at : typing.Optional[dt.datetime]
            Date when memory should be hidden

        is_saved : typing.Optional[bool]
            Is memory saved

        seen_at : typing.Optional[dt.datetime]
            Date when memory was seen

        show_at : typing.Optional[dt.datetime]
            Date when memory should be shown

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MemoryResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "memories",
            method="POST",
            json={
                "assetIds": asset_ids,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=MemoryDataDto, direction="write"
                ),
                "hideAt": hide_at,
                "isSaved": is_saved,
                "memoryAt": memory_at,
                "seenAt": seen_at,
                "showAt": show_at,
                "type": type,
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
                    MemoryResponseDto,
                    parse_obj_as(
                        type_=MemoryResponseDto,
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

    async def statistics(
        self,
        *,
        for_: typing.Optional[dt.date] = None,
        id: typing.Optional[str] = None,
        is_saved: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        is_upcoming: typing.Optional[bool] = None,
        order: typing.Optional[MemorySearchOrder] = None,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        type: typing.Optional[MemoryType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MemoryStatisticsResponseDto]:
        """
        Retrieve statistics about memories, such as total count and other relevant metrics.

        Parameters
        ----------
        for_ : typing.Optional[dt.date]
            Filter by date

        id : typing.Optional[str]
            Memory ID

        is_saved : typing.Optional[bool]
            Filter by saved status

        is_trashed : typing.Optional[bool]
            Include trashed memories

        is_upcoming : typing.Optional[bool]
            Filter by memories that have not been shown yet

        order : typing.Optional[MemorySearchOrder]

        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Number of memories to return

        type : typing.Optional[MemoryType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MemoryStatisticsResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "memories/statistics",
            method="GET",
            params={
                "for": str(for_) if for_ is not None else None,
                "id": id,
                "isSaved": is_saved,
                "isTrashed": is_trashed,
                "isUpcoming": is_upcoming,
                "order": order,
                "page": page,
                "size": size,
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MemoryStatisticsResponseDto,
                    parse_obj_as(
                        type_=MemoryStatisticsResponseDto,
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

    async def get_memory(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MemoryResponseDto]:
        """
        Retrieve a specific memory by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MemoryResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"memories/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MemoryResponseDto,
                    parse_obj_as(
                        type_=MemoryResponseDto,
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

    async def update_memory(
        self,
        id: str,
        *,
        is_saved: typing.Optional[bool] = OMIT,
        memory_at: typing.Optional[dt.datetime] = OMIT,
        seen_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MemoryResponseDto]:
        """
        Update an existing memory by its ID.

        Parameters
        ----------
        id : str

        is_saved : typing.Optional[bool]
            Is memory saved

        memory_at : typing.Optional[dt.datetime]
            Memory date

        seen_at : typing.Optional[dt.datetime]
            Date when memory was seen

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MemoryResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"memories/{encode_path_param(id)}",
            method="PUT",
            json={
                "isSaved": is_saved,
                "memoryAt": memory_at,
                "seenAt": seen_at,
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
                    MemoryResponseDto,
                    parse_obj_as(
                        type_=MemoryResponseDto,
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

    async def delete_memory(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a specific memory by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"memories/{encode_path_param(id)}",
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

    async def add_memory_assets(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[BulkIdResponseDto]]:
        """
        Add a list of asset IDs to a specific memory.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[BulkIdResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"memories/{encode_path_param(id)}/assets",
            method="PUT",
            json={
                "ids": ids,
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
                    typing.List[BulkIdResponseDto],
                    parse_obj_as(
                        type_=typing.List[BulkIdResponseDto],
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

    async def remove_memory_assets(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[BulkIdResponseDto]]:
        """
        Remove a list of asset IDs from a specific memory.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[BulkIdResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"memories/{encode_path_param(id)}/assets",
            method="DELETE",
            json={
                "ids": ids,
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
                    typing.List[BulkIdResponseDto],
                    parse_obj_as(
                        type_=typing.List[BulkIdResponseDto],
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
