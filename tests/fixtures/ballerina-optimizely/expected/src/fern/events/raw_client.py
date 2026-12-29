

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
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.custom_event import CustomEvent
from ..types.custom_event_event_type import CustomEventEventType
from ..types.error import Error
from ..types.event import Event
from ..types.event_categories import EventCategories
from ..types.in_page_event import InPageEvent
from ..types.in_page_event_config import InPageEventConfig
from ..types.in_page_event_event_type import InPageEventEventType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_events(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        include_classic: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Event]]:
        """
        Get all Events for a Project. This endpoint lists all types of Events including Pageview Events which are stored as Pages. You can also get Goal objects from Optimizely Classic by setting the include_classic parameter to true.

        Parameters
        ----------
        project_id : int
            The ID of the Project you would like to list all Events for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        include_classic : typing.Optional[bool]
            Whether or not to include classic Events in the list of Events. If this parameter is not provided it will default to false

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Event]]
            List of Events for the supplied Project ID
        """
        _response = self._client_wrapper.httpx_client.request(
            "events",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
                "project_id": project_id,
                "include_classic": include_classic,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Event],
                    parse_obj_as(
                        type_=typing.List[Event],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def get_event(
        self,
        event_id: int,
        *,
        include_classic: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Event]:
        """
        Get Event by ID

        Parameters
        ----------
        event_id : int
            The Event ID of the Event you want to get

        include_classic : typing.Optional[bool]
            Whether or not to return a classic Event if the specified event_id belongs to a classic Event. If this parameter is not provided it will default to false

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Event]
            Return Event specified by ID
        """
        _response = self._client_wrapper.httpx_client.request(
            f"events/{encode_path_param(event_id)}",
            method="GET",
            params={
                "include_classic": include_classic,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Event,
                    parse_obj_as(
                        type_=Event,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def create_in_page_event(
        self,
        page_id_: int,
        *,
        event_type: InPageEventEventType,
        name: str,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        config: typing.Optional[InPageEventConfig] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        is_editable: typing.Optional[bool] = OMIT,
        key: typing.Optional[str] = OMIT,
        page_id: typing.Optional[int] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[InPageEvent]:
        """
        Create an Event that occurs in the context of a Page, such as measuring clicks

        Parameters
        ----------
        page_id_ : int
            The Page ID of the Page you want to create an In-Page Event for

        event_type : InPageEventEventType
            The type of this Event

        name : str
            A human readable name for this Event

        archived : typing.Optional[bool]
            Whether or not this Event is archived

        category : typing.Optional[EventCategories]

        config : typing.Optional[InPageEventConfig]

        created : typing.Optional[dt.datetime]
            Creation date for this Event

        description : typing.Optional[str]
            A description of this Event

        id : typing.Optional[int]
            The unique identifier of the Event

        is_classic : typing.Optional[bool]
            Whether or not this Event is a classic Event. If true, the Event is read-only

        is_editable : typing.Optional[bool]
            Whether or not this Event may be edited

        key : typing.Optional[str]
            Unique string identifier for this Event within the Project

        page_id : typing.Optional[int]
            The Page ID associated with this Event

        project_id : typing.Optional[int]
            The ID of this Event's parent Project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InPageEvent]
            Return the created In-Page event
        """
        _response = self._client_wrapper.httpx_client.request(
            f"pages/{encode_path_param(page_id_)}/events",
            method="POST",
            json={
                "archived": archived,
                "category": category,
                "config": convert_and_respect_annotation_metadata(
                    object_=config, annotation=InPageEventConfig, direction="write"
                ),
                "created": created,
                "description": description,
                "event_type": event_type,
                "id": id,
                "is_classic": is_classic,
                "is_editable": is_editable,
                "key": key,
                "name": name,
                "page_id": page_id,
                "project_id": project_id,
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
                    InPageEvent,
                    parse_obj_as(
                        type_=InPageEvent,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def delete_in_page_event(
        self, page_id: int, event_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete an In-Page Event

        Parameters
        ----------
        page_id : int
            The Page ID of the In-Page Event you want to delete

        event_id : int
            The In-Page Event ID of the In-Page Event you want to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"pages/{encode_path_param(page_id)}/events/{encode_path_param(event_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def update_in_page_event(
        self,
        page_id_path_param: int,
        event_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        config: typing.Optional[InPageEventConfig] = OMIT,
        description: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[InPageEvent]:
        """
        Update an Event that occurs in the context of a Page, such as measuring clicks

        Parameters
        ----------
        page_id_path_param : int
            The Page ID of the In-Page Event you want to change

        event_id : int
            The In-Page Event ID of the In-Page Event you want to change

        archived : typing.Optional[bool]
            Whether or not to archive this Event

        category : typing.Optional[EventCategories]

        config : typing.Optional[InPageEventConfig]

        description : typing.Optional[str]
            A description of this Event

        key : typing.Optional[str]
            Unique string identifier for this Event within the Project

        name : typing.Optional[str]
            A human readable name for this Event

        page_id : typing.Optional[int]
            The Page ID associated with this Event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InPageEvent]
            Successfully updated the In-Page event
        """
        _response = self._client_wrapper.httpx_client.request(
            f"pages/{encode_path_param(page_id_path_param)}/events/{encode_path_param(event_id)}",
            method="PATCH",
            json={
                "archived": archived,
                "category": category,
                "config": convert_and_respect_annotation_metadata(
                    object_=config, annotation=InPageEventConfig, direction="write"
                ),
                "description": description,
                "key": key,
                "name": name,
                "page_id": page_id,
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
                    InPageEvent,
                    parse_obj_as(
                        type_=InPageEvent,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def create_custom_event(
        self,
        project_id_: int,
        *,
        key: str,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        event_type: typing.Optional[CustomEventEventType] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        is_editable: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CustomEvent]:
        """
        Create a Custom Event in a provided Project

        Parameters
        ----------
        project_id_ : int
            The Project ID of the Project you want to create an Custom Event in

        key : str
            Unique string identifier for this Event within the Project

        archived : typing.Optional[bool]
            Whether or not to archive this Event

        category : typing.Optional[EventCategories]

        created : typing.Optional[dt.datetime]
            Creation date for this Event

        description : typing.Optional[str]
            A description of this Event

        event_type : typing.Optional[CustomEventEventType]
            The type of this Event

        id : typing.Optional[int]
            The unique identifier of the Event

        is_classic : typing.Optional[bool]
            Whether or not this Event is a classic Event. If true, this Event is read-only

        is_editable : typing.Optional[bool]
            Whether or not this Event may be edited

        name : typing.Optional[str]
            A human readable name for this Event. If unspecified, defaults to the key

        project_id : typing.Optional[int]
            The ID of this Event's parent Project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomEvent]
            Return the created Custom Event
        """
        _response = self._client_wrapper.httpx_client.request(
            f"projects/{encode_path_param(project_id_)}/custom_events",
            method="POST",
            json={
                "archived": archived,
                "category": category,
                "created": created,
                "description": description,
                "event_type": event_type,
                "id": id,
                "is_classic": is_classic,
                "is_editable": is_editable,
                "key": key,
                "name": name,
                "project_id": project_id,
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
                    CustomEvent,
                    parse_obj_as(
                        type_=CustomEvent,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def delete_custom_event(
        self, project_id: int, event_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a Custom Event

        Parameters
        ----------
        project_id : int
            The project ID of the Project the Custom Event is stored in

        event_id : int
            The Event ID of the Custom Event you'd like to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"projects/{encode_path_param(project_id)}/custom_events/{encode_path_param(event_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def update_custom_event(
        self,
        project_id: int,
        event_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        description: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CustomEvent]:
        """
        Update a Custom Event

        Parameters
        ----------
        project_id : int
            The project ID of the Project the Custom Event is stored in

        event_id : int
            The Event ID of the Custom Event you'd like to change

        archived : typing.Optional[bool]
            Whether or not to archive this Event

        category : typing.Optional[EventCategories]

        description : typing.Optional[str]
            A description of this Event

        key : typing.Optional[str]
            Unique string identifier for this Event within the Project

        name : typing.Optional[str]
            A human readable name for this Event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomEvent]
            Return the updated Event
        """
        _response = self._client_wrapper.httpx_client.request(
            f"projects/{encode_path_param(project_id)}/custom_events/{encode_path_param(event_id)}",
            method="PATCH",
            json={
                "archived": archived,
                "category": category,
                "description": description,
                "key": key,
                "name": name,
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
                    CustomEvent,
                    parse_obj_as(
                        type_=CustomEvent,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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


class AsyncRawEventsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_events(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        include_classic: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Event]]:
        """
        Get all Events for a Project. This endpoint lists all types of Events including Pageview Events which are stored as Pages. You can also get Goal objects from Optimizely Classic by setting the include_classic parameter to true.

        Parameters
        ----------
        project_id : int
            The ID of the Project you would like to list all Events for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        include_classic : typing.Optional[bool]
            Whether or not to include classic Events in the list of Events. If this parameter is not provided it will default to false

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Event]]
            List of Events for the supplied Project ID
        """
        _response = await self._client_wrapper.httpx_client.request(
            "events",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
                "project_id": project_id,
                "include_classic": include_classic,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Event],
                    parse_obj_as(
                        type_=typing.List[Event],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def get_event(
        self,
        event_id: int,
        *,
        include_classic: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Event]:
        """
        Get Event by ID

        Parameters
        ----------
        event_id : int
            The Event ID of the Event you want to get

        include_classic : typing.Optional[bool]
            Whether or not to return a classic Event if the specified event_id belongs to a classic Event. If this parameter is not provided it will default to false

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Event]
            Return Event specified by ID
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"events/{encode_path_param(event_id)}",
            method="GET",
            params={
                "include_classic": include_classic,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Event,
                    parse_obj_as(
                        type_=Event,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def create_in_page_event(
        self,
        page_id_: int,
        *,
        event_type: InPageEventEventType,
        name: str,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        config: typing.Optional[InPageEventConfig] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        is_editable: typing.Optional[bool] = OMIT,
        key: typing.Optional[str] = OMIT,
        page_id: typing.Optional[int] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[InPageEvent]:
        """
        Create an Event that occurs in the context of a Page, such as measuring clicks

        Parameters
        ----------
        page_id_ : int
            The Page ID of the Page you want to create an In-Page Event for

        event_type : InPageEventEventType
            The type of this Event

        name : str
            A human readable name for this Event

        archived : typing.Optional[bool]
            Whether or not this Event is archived

        category : typing.Optional[EventCategories]

        config : typing.Optional[InPageEventConfig]

        created : typing.Optional[dt.datetime]
            Creation date for this Event

        description : typing.Optional[str]
            A description of this Event

        id : typing.Optional[int]
            The unique identifier of the Event

        is_classic : typing.Optional[bool]
            Whether or not this Event is a classic Event. If true, the Event is read-only

        is_editable : typing.Optional[bool]
            Whether or not this Event may be edited

        key : typing.Optional[str]
            Unique string identifier for this Event within the Project

        page_id : typing.Optional[int]
            The Page ID associated with this Event

        project_id : typing.Optional[int]
            The ID of this Event's parent Project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InPageEvent]
            Return the created In-Page event
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"pages/{encode_path_param(page_id_)}/events",
            method="POST",
            json={
                "archived": archived,
                "category": category,
                "config": convert_and_respect_annotation_metadata(
                    object_=config, annotation=InPageEventConfig, direction="write"
                ),
                "created": created,
                "description": description,
                "event_type": event_type,
                "id": id,
                "is_classic": is_classic,
                "is_editable": is_editable,
                "key": key,
                "name": name,
                "page_id": page_id,
                "project_id": project_id,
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
                    InPageEvent,
                    parse_obj_as(
                        type_=InPageEvent,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def delete_in_page_event(
        self, page_id: int, event_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an In-Page Event

        Parameters
        ----------
        page_id : int
            The Page ID of the In-Page Event you want to delete

        event_id : int
            The In-Page Event ID of the In-Page Event you want to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"pages/{encode_path_param(page_id)}/events/{encode_path_param(event_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def update_in_page_event(
        self,
        page_id_path_param: int,
        event_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        config: typing.Optional[InPageEventConfig] = OMIT,
        description: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        page_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[InPageEvent]:
        """
        Update an Event that occurs in the context of a Page, such as measuring clicks

        Parameters
        ----------
        page_id_path_param : int
            The Page ID of the In-Page Event you want to change

        event_id : int
            The In-Page Event ID of the In-Page Event you want to change

        archived : typing.Optional[bool]
            Whether or not to archive this Event

        category : typing.Optional[EventCategories]

        config : typing.Optional[InPageEventConfig]

        description : typing.Optional[str]
            A description of this Event

        key : typing.Optional[str]
            Unique string identifier for this Event within the Project

        name : typing.Optional[str]
            A human readable name for this Event

        page_id : typing.Optional[int]
            The Page ID associated with this Event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InPageEvent]
            Successfully updated the In-Page event
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"pages/{encode_path_param(page_id_path_param)}/events/{encode_path_param(event_id)}",
            method="PATCH",
            json={
                "archived": archived,
                "category": category,
                "config": convert_and_respect_annotation_metadata(
                    object_=config, annotation=InPageEventConfig, direction="write"
                ),
                "description": description,
                "key": key,
                "name": name,
                "page_id": page_id,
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
                    InPageEvent,
                    parse_obj_as(
                        type_=InPageEvent,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def create_custom_event(
        self,
        project_id_: int,
        *,
        key: str,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        event_type: typing.Optional[CustomEventEventType] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        is_editable: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CustomEvent]:
        """
        Create a Custom Event in a provided Project

        Parameters
        ----------
        project_id_ : int
            The Project ID of the Project you want to create an Custom Event in

        key : str
            Unique string identifier for this Event within the Project

        archived : typing.Optional[bool]
            Whether or not to archive this Event

        category : typing.Optional[EventCategories]

        created : typing.Optional[dt.datetime]
            Creation date for this Event

        description : typing.Optional[str]
            A description of this Event

        event_type : typing.Optional[CustomEventEventType]
            The type of this Event

        id : typing.Optional[int]
            The unique identifier of the Event

        is_classic : typing.Optional[bool]
            Whether or not this Event is a classic Event. If true, this Event is read-only

        is_editable : typing.Optional[bool]
            Whether or not this Event may be edited

        name : typing.Optional[str]
            A human readable name for this Event. If unspecified, defaults to the key

        project_id : typing.Optional[int]
            The ID of this Event's parent Project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomEvent]
            Return the created Custom Event
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"projects/{encode_path_param(project_id_)}/custom_events",
            method="POST",
            json={
                "archived": archived,
                "category": category,
                "created": created,
                "description": description,
                "event_type": event_type,
                "id": id,
                "is_classic": is_classic,
                "is_editable": is_editable,
                "key": key,
                "name": name,
                "project_id": project_id,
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
                    CustomEvent,
                    parse_obj_as(
                        type_=CustomEvent,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def delete_custom_event(
        self, project_id: int, event_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a Custom Event

        Parameters
        ----------
        project_id : int
            The project ID of the Project the Custom Event is stored in

        event_id : int
            The Event ID of the Custom Event you'd like to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"projects/{encode_path_param(project_id)}/custom_events/{encode_path_param(event_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def update_custom_event(
        self,
        project_id: int,
        event_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        category: typing.Optional[EventCategories] = OMIT,
        description: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CustomEvent]:
        """
        Update a Custom Event

        Parameters
        ----------
        project_id : int
            The project ID of the Project the Custom Event is stored in

        event_id : int
            The Event ID of the Custom Event you'd like to change

        archived : typing.Optional[bool]
            Whether or not to archive this Event

        category : typing.Optional[EventCategories]

        description : typing.Optional[str]
            A description of this Event

        key : typing.Optional[str]
            Unique string identifier for this Event within the Project

        name : typing.Optional[str]
            A human readable name for this Event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomEvent]
            Return the updated Event
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"projects/{encode_path_param(project_id)}/custom_events/{encode_path_param(event_id)}",
            method="PATCH",
            json={
                "archived": archived,
                "category": category,
                "description": description,
                "key": key,
                "name": name,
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
                    CustomEvent,
                    parse_obj_as(
                        type_=CustomEvent,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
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
