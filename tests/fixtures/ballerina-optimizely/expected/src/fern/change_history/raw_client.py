

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.change_history_change import ChangeHistoryChange
from pydantic import ValidationError


class RawChangeHistoryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_change_history(
        self,
        *,
        project_id: int,
        id: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        user: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        entity_type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        entity: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ChangeHistoryChange]]:
        """
        Get a list of changes for a given project using optional filters.

        Parameters
        ----------
        project_id : int
            ID of the Project you want to list changes for.

        id : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            A specific Change ID to filter by. Can be specified multiple times to include multiple specific changes.

        start_time : typing.Optional[dt.datetime]
            Start of the time interval (inclusive) to list changes. The time is formatted in ISO 8601.

        end_time : typing.Optional[dt.datetime]
            End of the time interval (exclusive) to look for changes. The time is formatted in ISO 8601.

        user : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Email of the user who made the change. Can be specified multiple times to include changes from multiple users.

        entity_type : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The type of the entity (with optional subtype delimited by a : (colon) you want to list changes for) e.g. experiment or experiment:feature. Can be specified multiple times to include changes for multiple entity types.

        entity : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Colon (:) delimited string containing the entity_type and entity_id of the entity wanted. e.g. experiment:123. Can be specified multiple times to filter changes to a specific set of entities.

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ChangeHistoryChange]]
            Returns changes.
        """
        _response = self._client_wrapper.httpx_client.request(
            "changes",
            method="GET",
            params={
                "project_id": project_id,
                "id": id,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "user": user,
                "entity_type": entity_type,
                "entity": entity,
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ChangeHistoryChange],
                    parse_obj_as(
                        type_=typing.List[ChangeHistoryChange],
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


class AsyncRawChangeHistoryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_change_history(
        self,
        *,
        project_id: int,
        id: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        user: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        entity_type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        entity: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ChangeHistoryChange]]:
        """
        Get a list of changes for a given project using optional filters.

        Parameters
        ----------
        project_id : int
            ID of the Project you want to list changes for.

        id : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            A specific Change ID to filter by. Can be specified multiple times to include multiple specific changes.

        start_time : typing.Optional[dt.datetime]
            Start of the time interval (inclusive) to list changes. The time is formatted in ISO 8601.

        end_time : typing.Optional[dt.datetime]
            End of the time interval (exclusive) to look for changes. The time is formatted in ISO 8601.

        user : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Email of the user who made the change. Can be specified multiple times to include changes from multiple users.

        entity_type : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The type of the entity (with optional subtype delimited by a : (colon) you want to list changes for) e.g. experiment or experiment:feature. Can be specified multiple times to include changes for multiple entity types.

        entity : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Colon (:) delimited string containing the entity_type and entity_id of the entity wanted. e.g. experiment:123. Can be specified multiple times to filter changes to a specific set of entities.

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ChangeHistoryChange]]
            Returns changes.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "changes",
            method="GET",
            params={
                "project_id": project_id,
                "id": id,
                "start_time": serialize_datetime(start_time) if start_time is not None else None,
                "end_time": serialize_datetime(end_time) if end_time is not None else None,
                "user": user,
                "entity_type": entity_type,
                "entity": entity,
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ChangeHistoryChange],
                    parse_obj_as(
                        type_=typing.List[ChangeHistoryChange],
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
