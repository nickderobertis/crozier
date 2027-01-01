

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
from ..types.o_data_errors_o_data_error import ODataErrorsODataError
from ..types.teamwork_tag_tag_type import TeamworkTagTagType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTeamsTeamworkTagClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_tags(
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
        Get a list of the tag objects and their properties.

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
            f"teams/{encode_path_param(team_id)}/tags",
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

    def create_tag(
        self,
        team_id_: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        member_count: typing.Optional[int] = OMIT,
        team_id: typing.Optional[str] = OMIT,
        tag_type: typing.Optional[TeamworkTagTagType] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Create a standard tag for members in a team.

        Parameters
        ----------
        team_id_ : str
            The unique identifier of team

        display_name : typing.Optional[str]
            The name of the tag as it appears to the user in Microsoft Teams

        odata_type : typing.Optional[str]

        member_count : typing.Optional[int]
            The number of users assigned to the tag

        team_id : typing.Optional[str]
            ID of the team in which the tag is defined

        tag_type : typing.Optional[TeamworkTagTagType]
            The type of the tag. Default is standard

        description : typing.Optional[str]
            The description of the tag as it appears to the user in Microsoft Teams. A teamworkTag can't have more than 200 teamworkTagMembers

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id_)}/tags",
            method="POST",
            json={
                "displayName": display_name,
                "@odata.type": odata_type,
                "memberCount": member_count,
                "teamId": team_id,
                "tagType": convert_and_respect_annotation_metadata(
                    object_=tag_type, annotation=TeamworkTagTagType, direction="write"
                ),
                "description": description,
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

    def get_tag(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Read the properties and relationships of a tag object.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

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
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}",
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

    def delete_tag(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Delete a tag object permanently.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}",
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

    def update_tag(
        self,
        team_id_: str,
        teamwork_tag_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        member_count: typing.Optional[int] = OMIT,
        team_id: typing.Optional[str] = OMIT,
        tag_type: typing.Optional[TeamworkTagTagType] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Update the properties of a tag object.

        Parameters
        ----------
        team_id_ : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        display_name : typing.Optional[str]
            The name of the tag as it appears to the user in Microsoft Teams

        odata_type : typing.Optional[str]

        member_count : typing.Optional[int]
            The number of users assigned to the tag

        team_id : typing.Optional[str]
            ID of the team in which the tag is defined

        tag_type : typing.Optional[TeamworkTagTagType]
            The type of the tag. Default is standard

        description : typing.Optional[str]
            The description of the tag as it appears to the user in Microsoft Teams. A teamworkTag can't have more than 200 teamworkTagMembers

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id_)}/tags/{encode_path_param(teamwork_tag_id)}",
            method="PATCH",
            json={
                "displayName": display_name,
                "@odata.type": odata_type,
                "memberCount": member_count,
                "teamId": team_id,
                "tagType": convert_and_respect_annotation_metadata(
                    object_=tag_type, annotation=TeamworkTagTagType, direction="write"
                ),
                "description": description,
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

    def list_tag_members(
        self,
        team_id: str,
        teamwork_tag_id: str,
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
        Get a list of the members of a standard tag in a team and their properties.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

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
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}/members",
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

    def create_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Create a new teamworkTagMember object in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        display_name : typing.Optional[str]
            The member's display name

        odata_type : typing.Optional[str]

        tenant_id : typing.Optional[str]
            The ID of the tenant that the tag member is a part of

        user_id : typing.Optional[str]
            The user ID of the member

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}/members",
            method="POST",
            json={
                "displayName": display_name,
                "@odata.type": odata_type,
                "tenantId": tenant_id,
                "userId": user_id,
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

    def get_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        teamwork_tag_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Get the properties and relationships of a member of a standard tag in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        teamwork_tag_member_id : str
            The unique identifier of teamworkTagMember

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
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}/members/{encode_path_param(teamwork_tag_member_id)}",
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

    def delete_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        teamwork_tag_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Delete a member from a standard tag in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        teamwork_tag_member_id : str
            The unique identifier of teamworkTagMember

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}/members/{encode_path_param(teamwork_tag_member_id)}",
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

    def update_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        teamwork_tag_member_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        teamwork_tag_member_id : str
            The unique identifier of teamworkTagMember

        display_name : typing.Optional[str]
            The member's display name

        odata_type : typing.Optional[str]

        tenant_id : typing.Optional[str]
            The ID of the tenant that the tag member is a part of

        user_id : typing.Optional[str]
            The user ID of the member

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}/members/{encode_path_param(teamwork_tag_member_id)}",
            method="PATCH",
            json={
                "displayName": display_name,
                "@odata.type": odata_type,
                "tenantId": tenant_id,
                "userId": user_id,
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

    def count_tag_members(
        self,
        team_id: str,
        teamwork_tag_id: str,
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

        teamwork_tag_id : str
            The unique identifier of teamworkTag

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
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}/members/$count",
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

    def count_tags(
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
            f"teams/{encode_path_param(team_id)}/tags/$count",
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


class AsyncRawTeamsTeamworkTagClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_tags(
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
        Get a list of the tag objects and their properties.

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
            f"teams/{encode_path_param(team_id)}/tags",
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

    async def create_tag(
        self,
        team_id_: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        member_count: typing.Optional[int] = OMIT,
        team_id: typing.Optional[str] = OMIT,
        tag_type: typing.Optional[TeamworkTagTagType] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Create a standard tag for members in a team.

        Parameters
        ----------
        team_id_ : str
            The unique identifier of team

        display_name : typing.Optional[str]
            The name of the tag as it appears to the user in Microsoft Teams

        odata_type : typing.Optional[str]

        member_count : typing.Optional[int]
            The number of users assigned to the tag

        team_id : typing.Optional[str]
            ID of the team in which the tag is defined

        tag_type : typing.Optional[TeamworkTagTagType]
            The type of the tag. Default is standard

        description : typing.Optional[str]
            The description of the tag as it appears to the user in Microsoft Teams. A teamworkTag can't have more than 200 teamworkTagMembers

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id_)}/tags",
            method="POST",
            json={
                "displayName": display_name,
                "@odata.type": odata_type,
                "memberCount": member_count,
                "teamId": team_id,
                "tagType": convert_and_respect_annotation_metadata(
                    object_=tag_type, annotation=TeamworkTagTagType, direction="write"
                ),
                "description": description,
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

    async def get_tag(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Read the properties and relationships of a tag object.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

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
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}",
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

    async def delete_tag(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Delete a tag object permanently.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}",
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

    async def update_tag(
        self,
        team_id_: str,
        teamwork_tag_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        member_count: typing.Optional[int] = OMIT,
        team_id: typing.Optional[str] = OMIT,
        tag_type: typing.Optional[TeamworkTagTagType] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Update the properties of a tag object.

        Parameters
        ----------
        team_id_ : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        display_name : typing.Optional[str]
            The name of the tag as it appears to the user in Microsoft Teams

        odata_type : typing.Optional[str]

        member_count : typing.Optional[int]
            The number of users assigned to the tag

        team_id : typing.Optional[str]
            ID of the team in which the tag is defined

        tag_type : typing.Optional[TeamworkTagTagType]
            The type of the tag. Default is standard

        description : typing.Optional[str]
            The description of the tag as it appears to the user in Microsoft Teams. A teamworkTag can't have more than 200 teamworkTagMembers

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id_)}/tags/{encode_path_param(teamwork_tag_id)}",
            method="PATCH",
            json={
                "displayName": display_name,
                "@odata.type": odata_type,
                "memberCount": member_count,
                "teamId": team_id,
                "tagType": convert_and_respect_annotation_metadata(
                    object_=tag_type, annotation=TeamworkTagTagType, direction="write"
                ),
                "description": description,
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

    async def list_tag_members(
        self,
        team_id: str,
        teamwork_tag_id: str,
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
        Get a list of the members of a standard tag in a team and their properties.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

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
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}/members",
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

    async def create_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Create a new teamworkTagMember object in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        display_name : typing.Optional[str]
            The member's display name

        odata_type : typing.Optional[str]

        tenant_id : typing.Optional[str]
            The ID of the tenant that the tag member is a part of

        user_id : typing.Optional[str]
            The user ID of the member

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}/members",
            method="POST",
            json={
                "displayName": display_name,
                "@odata.type": odata_type,
                "tenantId": tenant_id,
                "userId": user_id,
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

    async def get_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        teamwork_tag_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Get the properties and relationships of a member of a standard tag in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        teamwork_tag_member_id : str
            The unique identifier of teamworkTagMember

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
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}/members/{encode_path_param(teamwork_tag_member_id)}",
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

    async def delete_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        teamwork_tag_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Delete a member from a standard tag in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        teamwork_tag_member_id : str
            The unique identifier of teamworkTagMember

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}/members/{encode_path_param(teamwork_tag_member_id)}",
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

    async def update_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        teamwork_tag_member_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        teamwork_tag_member_id : str
            The unique identifier of teamworkTagMember

        display_name : typing.Optional[str]
            The member's display name

        odata_type : typing.Optional[str]

        tenant_id : typing.Optional[str]
            The ID of the tenant that the tag member is a part of

        user_id : typing.Optional[str]
            The user ID of the member

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}/members/{encode_path_param(teamwork_tag_member_id)}",
            method="PATCH",
            json={
                "displayName": display_name,
                "@odata.type": odata_type,
                "tenantId": tenant_id,
                "userId": user_id,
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

    async def count_tag_members(
        self,
        team_id: str,
        teamwork_tag_id: str,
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

        teamwork_tag_id : str
            The unique identifier of teamworkTag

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
            f"teams/{encode_path_param(team_id)}/tags/{encode_path_param(teamwork_tag_id)}/members/$count",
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

    async def count_tags(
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
            f"teams/{encode_path_param(team_id)}/tags/$count",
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
