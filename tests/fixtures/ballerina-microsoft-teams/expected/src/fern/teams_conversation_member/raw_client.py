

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
from ..errors.client_request_error import ClientRequestError
from ..errors.server_error import ServerError
from ..types.conversation_member import ConversationMember
from ..types.o_data_errors_o_data_error import ODataErrorsODataError
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTeamsConversationMemberClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_members(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Get the conversationMember collection of a team. The membership IDs returned by the server must be treated as opaque strings. The client shouldn't try to parse or make assumptions about these resource IDs. In the future, membership results can include users from various tenants, as indicated in the response. Clients should avoid assuming that all members exclusively belong to the current tenant.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members",
            method="GET",
            params={
                "$top": top,
                "$skip": skip,
                "$search": search,
                "$filter": filter,
                "$count": count,
                "$orderby": ",".join(map(str, orderby)) if isinstance(orderby, (list, tuple, set)) else orderby,
                "$select": ",".join(map(str, select)) if isinstance(select, (list, tuple, set)) else select,
                "$expand": ",".join(map(str, expand)) if isinstance(expand, (list, tuple, set)) else expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_member(
        self,
        team_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Add a new conversationMember to a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members",
            method="POST",
            json={
                "displayName": display_name,
                "@odata.type": odata_type,
                "roles": roles,
                "visibleHistoryStartDateTime": visible_history_start_date_time,
                "id": id,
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
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Get a conversationMember from a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members/{encode_path_param(conversation_member_id)}",
            method="GET",
            params={
                "$select": ",".join(map(str, select)) if isinstance(select, (list, tuple, set)) else select,
                "$expand": ",".join(map(str, expand)) if isinstance(expand, (list, tuple, set)) else expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Remove a conversationMember from a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members/{encode_path_param(conversation_member_id)}",
            method="DELETE",
            headers={
                "If-Match": str(if_match) if if_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Update the role of a conversationMember in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members/{encode_path_param(conversation_member_id)}",
            method="PATCH",
            json={
                "displayName": display_name,
                "@odata.type": odata_type,
                "roles": roles,
                "visibleHistoryStartDateTime": visible_history_start_date_time,
                "id": id,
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
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def count_members(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members/$count",
            method="GET",
            params={
                "$search": search,
                "$filter": filter,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def add_members(
        self,
        team_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members/add",
            method="POST",
            json={
                "values": convert_and_respect_annotation_metadata(
                    object_=values, annotation=typing.Sequence[ConversationMember], direction="write"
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
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def remove_members(
        self,
        team_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members/remove",
            method="POST",
            json={
                "values": convert_and_respect_annotation_metadata(
                    object_=values, annotation=typing.Sequence[ConversationMember], direction="write"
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
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawTeamsConversationMemberClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_members(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Get the conversationMember collection of a team. The membership IDs returned by the server must be treated as opaque strings. The client shouldn't try to parse or make assumptions about these resource IDs. In the future, membership results can include users from various tenants, as indicated in the response. Clients should avoid assuming that all members exclusively belong to the current tenant.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members",
            method="GET",
            params={
                "$top": top,
                "$skip": skip,
                "$search": search,
                "$filter": filter,
                "$count": count,
                "$orderby": ",".join(map(str, orderby)) if isinstance(orderby, (list, tuple, set)) else orderby,
                "$select": ",".join(map(str, select)) if isinstance(select, (list, tuple, set)) else select,
                "$expand": ",".join(map(str, expand)) if isinstance(expand, (list, tuple, set)) else expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_member(
        self,
        team_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Add a new conversationMember to a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members",
            method="POST",
            json={
                "displayName": display_name,
                "@odata.type": odata_type,
                "roles": roles,
                "visibleHistoryStartDateTime": visible_history_start_date_time,
                "id": id,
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
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Get a conversationMember from a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members/{encode_path_param(conversation_member_id)}",
            method="GET",
            params={
                "$select": ",".join(map(str, select)) if isinstance(select, (list, tuple, set)) else select,
                "$expand": ",".join(map(str, expand)) if isinstance(expand, (list, tuple, set)) else expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Remove a conversationMember from a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members/{encode_path_param(conversation_member_id)}",
            method="DELETE",
            headers={
                "If-Match": str(if_match) if if_match is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Update the role of a conversationMember in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members/{encode_path_param(conversation_member_id)}",
            method="PATCH",
            json={
                "displayName": display_name,
                "@odata.type": odata_type,
                "roles": roles,
                "visibleHistoryStartDateTime": visible_history_start_date_time,
                "id": id,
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
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def count_members(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members/$count",
            method="GET",
            params={
                "$search": search,
                "$filter": filter,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def add_members(
        self,
        team_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members/add",
            method="POST",
            json={
                "values": convert_and_respect_annotation_metadata(
                    object_=values, annotation=typing.Sequence[ConversationMember], direction="write"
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
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def remove_members(
        self,
        team_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/members/remove",
            method="POST",
            json={
                "values": convert_and_respect_annotation_metadata(
                    object_=values, annotation=typing.Sequence[ConversationMember], direction="write"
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
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            if 500 <= _response.status_code < 600:
                raise ServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ODataErrorsODataError,
                        parse_obj_as(
                            type_=ODataErrorsODataError,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
