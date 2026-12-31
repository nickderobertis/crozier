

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
from ..types.o_data_errors_o_data_error import ODataErrorsODataError
from ..types.team_fun_settings import TeamFunSettings
from ..types.team_guest_settings import TeamGuestSettings
from ..types.team_member_settings import TeamMemberSettings
from ..types.team_messaging_settings import TeamMessagingSettings
from ..types.team_specialization import TeamSpecialization
from ..types.team_summary import TeamSummary
from ..types.team_visibility import TeamVisibility
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTeamsTeamClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_team(
        self,
        *,
        summary: typing.Optional[TeamSummary] = OMIT,
        guest_settings: typing.Optional[TeamGuestSettings] = OMIT,
        visibility: typing.Optional[TeamVisibility] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        first_channel_name: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        classification: typing.Optional[str] = OMIT,
        internal_id: typing.Optional[str] = OMIT,
        messaging_settings: typing.Optional[TeamMessagingSettings] = OMIT,
        fun_settings: typing.Optional[TeamFunSettings] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        specialization: typing.Optional[TeamSpecialization] = OMIT,
        member_settings: typing.Optional[TeamMemberSettings] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Create a new team.

        Parameters
        ----------
        summary : typing.Optional[TeamSummary]
            Contains summary information about the team, including number of owners, members, and guests

        guest_settings : typing.Optional[TeamGuestSettings]
            Settings to configure whether guests can create, update, or delete channels in the team

        visibility : typing.Optional[TeamVisibility]
            The visibility of the group and team. Defaults to Public

        display_name : typing.Optional[str]
            The name of the team

        is_archived : typing.Optional[bool]
            Whether this team is in read-only mode

        odata_type : typing.Optional[str]

        first_channel_name : typing.Optional[str]
            The name of the first channel in the team. This is an optional property, only used during team creation and isn't returned in methods to get and list teams

        created_date_time : typing.Optional[dt.datetime]
            Timestamp at which the team was created

        description : typing.Optional[str]
            An optional description for the team. Maximum length: 1,024 characters

        classification : typing.Optional[str]
            An optional label. Typically describes the data or business sensitivity of the team. Must match one of a preconfigured set in the tenant's directory

        internal_id : typing.Optional[str]
            A unique ID for the team that was used in a few places such as the audit log/Office 365 Management Activity API

        messaging_settings : typing.Optional[TeamMessagingSettings]
            Settings to configure messaging and mentions in the team

        fun_settings : typing.Optional[TeamFunSettings]
            Settings to configure use of Giphy, memes, and stickers in the team

        web_url : typing.Optional[str]
            A hyperlink that goes to the team in the Microsoft Teams client. You get this URL when you right-click a team in the Microsoft Teams client and select Get link to team. This URL should be treated as an opaque blob, and not parsed

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        specialization : typing.Optional[TeamSpecialization]
            Optional. Indicates whether the team is intended for a particular use case. Each team specialization has access to unique behaviors and experiences targeted to its use case

        member_settings : typing.Optional[TeamMemberSettings]
            Settings to configure whether members can perform certain actions, for example, create channels and add bots, in the team

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "teams",
            method="POST",
            json={
                "summary": convert_and_respect_annotation_metadata(
                    object_=summary, annotation=TeamSummary, direction="write"
                ),
                "guestSettings": convert_and_respect_annotation_metadata(
                    object_=guest_settings, annotation=TeamGuestSettings, direction="write"
                ),
                "visibility": convert_and_respect_annotation_metadata(
                    object_=visibility, annotation=TeamVisibility, direction="write"
                ),
                "displayName": display_name,
                "isArchived": is_archived,
                "@odata.type": odata_type,
                "firstChannelName": first_channel_name,
                "createdDateTime": created_date_time,
                "description": description,
                "classification": classification,
                "internalId": internal_id,
                "messagingSettings": convert_and_respect_annotation_metadata(
                    object_=messaging_settings, annotation=TeamMessagingSettings, direction="write"
                ),
                "funSettings": convert_and_respect_annotation_metadata(
                    object_=fun_settings, annotation=TeamFunSettings, direction="write"
                ),
                "webUrl": web_url,
                "tenantId": tenant_id,
                "specialization": specialization,
                "memberSettings": convert_and_respect_annotation_metadata(
                    object_=member_settings, annotation=TeamMemberSettings, direction="write"
                ),
                "id": id,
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

    def get_team(
        self,
        team_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Retrieve the properties and relationships of the specified team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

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
            f"teams/{encode_path_param(team_id)}",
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

    def delete_team(
        self,
        team_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}",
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

    def update_team(
        self,
        team_id: str,
        *,
        summary: typing.Optional[TeamSummary] = OMIT,
        guest_settings: typing.Optional[TeamGuestSettings] = OMIT,
        visibility: typing.Optional[TeamVisibility] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        first_channel_name: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        classification: typing.Optional[str] = OMIT,
        internal_id: typing.Optional[str] = OMIT,
        messaging_settings: typing.Optional[TeamMessagingSettings] = OMIT,
        fun_settings: typing.Optional[TeamFunSettings] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        specialization: typing.Optional[TeamSpecialization] = OMIT,
        member_settings: typing.Optional[TeamMemberSettings] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Update the properties of the specified team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        summary : typing.Optional[TeamSummary]
            Contains summary information about the team, including number of owners, members, and guests

        guest_settings : typing.Optional[TeamGuestSettings]
            Settings to configure whether guests can create, update, or delete channels in the team

        visibility : typing.Optional[TeamVisibility]
            The visibility of the group and team. Defaults to Public

        display_name : typing.Optional[str]
            The name of the team

        is_archived : typing.Optional[bool]
            Whether this team is in read-only mode

        odata_type : typing.Optional[str]

        first_channel_name : typing.Optional[str]
            The name of the first channel in the team. This is an optional property, only used during team creation and isn't returned in methods to get and list teams

        created_date_time : typing.Optional[dt.datetime]
            Timestamp at which the team was created

        description : typing.Optional[str]
            An optional description for the team. Maximum length: 1,024 characters

        classification : typing.Optional[str]
            An optional label. Typically describes the data or business sensitivity of the team. Must match one of a preconfigured set in the tenant's directory

        internal_id : typing.Optional[str]
            A unique ID for the team that was used in a few places such as the audit log/Office 365 Management Activity API

        messaging_settings : typing.Optional[TeamMessagingSettings]
            Settings to configure messaging and mentions in the team

        fun_settings : typing.Optional[TeamFunSettings]
            Settings to configure use of Giphy, memes, and stickers in the team

        web_url : typing.Optional[str]
            A hyperlink that goes to the team in the Microsoft Teams client. You get this URL when you right-click a team in the Microsoft Teams client and select Get link to team. This URL should be treated as an opaque blob, and not parsed

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        specialization : typing.Optional[TeamSpecialization]
            Optional. Indicates whether the team is intended for a particular use case. Each team specialization has access to unique behaviors and experiences targeted to its use case

        member_settings : typing.Optional[TeamMemberSettings]
            Settings to configure whether members can perform certain actions, for example, create channels and add bots, in the team

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}",
            method="PATCH",
            json={
                "summary": convert_and_respect_annotation_metadata(
                    object_=summary, annotation=TeamSummary, direction="write"
                ),
                "guestSettings": convert_and_respect_annotation_metadata(
                    object_=guest_settings, annotation=TeamGuestSettings, direction="write"
                ),
                "visibility": convert_and_respect_annotation_metadata(
                    object_=visibility, annotation=TeamVisibility, direction="write"
                ),
                "displayName": display_name,
                "isArchived": is_archived,
                "@odata.type": odata_type,
                "firstChannelName": first_channel_name,
                "createdDateTime": created_date_time,
                "description": description,
                "classification": classification,
                "internalId": internal_id,
                "messagingSettings": convert_and_respect_annotation_metadata(
                    object_=messaging_settings, annotation=TeamMessagingSettings, direction="write"
                ),
                "funSettings": convert_and_respect_annotation_metadata(
                    object_=fun_settings, annotation=TeamFunSettings, direction="write"
                ),
                "webUrl": web_url,
                "tenantId": tenant_id,
                "specialization": specialization,
                "memberSettings": convert_and_respect_annotation_metadata(
                    object_=member_settings, annotation=TeamMemberSettings, direction="write"
                ),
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


class AsyncRawTeamsTeamClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_team(
        self,
        *,
        summary: typing.Optional[TeamSummary] = OMIT,
        guest_settings: typing.Optional[TeamGuestSettings] = OMIT,
        visibility: typing.Optional[TeamVisibility] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        first_channel_name: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        classification: typing.Optional[str] = OMIT,
        internal_id: typing.Optional[str] = OMIT,
        messaging_settings: typing.Optional[TeamMessagingSettings] = OMIT,
        fun_settings: typing.Optional[TeamFunSettings] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        specialization: typing.Optional[TeamSpecialization] = OMIT,
        member_settings: typing.Optional[TeamMemberSettings] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Create a new team.

        Parameters
        ----------
        summary : typing.Optional[TeamSummary]
            Contains summary information about the team, including number of owners, members, and guests

        guest_settings : typing.Optional[TeamGuestSettings]
            Settings to configure whether guests can create, update, or delete channels in the team

        visibility : typing.Optional[TeamVisibility]
            The visibility of the group and team. Defaults to Public

        display_name : typing.Optional[str]
            The name of the team

        is_archived : typing.Optional[bool]
            Whether this team is in read-only mode

        odata_type : typing.Optional[str]

        first_channel_name : typing.Optional[str]
            The name of the first channel in the team. This is an optional property, only used during team creation and isn't returned in methods to get and list teams

        created_date_time : typing.Optional[dt.datetime]
            Timestamp at which the team was created

        description : typing.Optional[str]
            An optional description for the team. Maximum length: 1,024 characters

        classification : typing.Optional[str]
            An optional label. Typically describes the data or business sensitivity of the team. Must match one of a preconfigured set in the tenant's directory

        internal_id : typing.Optional[str]
            A unique ID for the team that was used in a few places such as the audit log/Office 365 Management Activity API

        messaging_settings : typing.Optional[TeamMessagingSettings]
            Settings to configure messaging and mentions in the team

        fun_settings : typing.Optional[TeamFunSettings]
            Settings to configure use of Giphy, memes, and stickers in the team

        web_url : typing.Optional[str]
            A hyperlink that goes to the team in the Microsoft Teams client. You get this URL when you right-click a team in the Microsoft Teams client and select Get link to team. This URL should be treated as an opaque blob, and not parsed

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        specialization : typing.Optional[TeamSpecialization]
            Optional. Indicates whether the team is intended for a particular use case. Each team specialization has access to unique behaviors and experiences targeted to its use case

        member_settings : typing.Optional[TeamMemberSettings]
            Settings to configure whether members can perform certain actions, for example, create channels and add bots, in the team

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "teams",
            method="POST",
            json={
                "summary": convert_and_respect_annotation_metadata(
                    object_=summary, annotation=TeamSummary, direction="write"
                ),
                "guestSettings": convert_and_respect_annotation_metadata(
                    object_=guest_settings, annotation=TeamGuestSettings, direction="write"
                ),
                "visibility": convert_and_respect_annotation_metadata(
                    object_=visibility, annotation=TeamVisibility, direction="write"
                ),
                "displayName": display_name,
                "isArchived": is_archived,
                "@odata.type": odata_type,
                "firstChannelName": first_channel_name,
                "createdDateTime": created_date_time,
                "description": description,
                "classification": classification,
                "internalId": internal_id,
                "messagingSettings": convert_and_respect_annotation_metadata(
                    object_=messaging_settings, annotation=TeamMessagingSettings, direction="write"
                ),
                "funSettings": convert_and_respect_annotation_metadata(
                    object_=fun_settings, annotation=TeamFunSettings, direction="write"
                ),
                "webUrl": web_url,
                "tenantId": tenant_id,
                "specialization": specialization,
                "memberSettings": convert_and_respect_annotation_metadata(
                    object_=member_settings, annotation=TeamMemberSettings, direction="write"
                ),
                "id": id,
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

    async def get_team(
        self,
        team_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Retrieve the properties and relationships of the specified team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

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
            f"teams/{encode_path_param(team_id)}",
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

    async def delete_team(
        self,
        team_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}",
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

    async def update_team(
        self,
        team_id: str,
        *,
        summary: typing.Optional[TeamSummary] = OMIT,
        guest_settings: typing.Optional[TeamGuestSettings] = OMIT,
        visibility: typing.Optional[TeamVisibility] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        first_channel_name: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        classification: typing.Optional[str] = OMIT,
        internal_id: typing.Optional[str] = OMIT,
        messaging_settings: typing.Optional[TeamMessagingSettings] = OMIT,
        fun_settings: typing.Optional[TeamFunSettings] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        specialization: typing.Optional[TeamSpecialization] = OMIT,
        member_settings: typing.Optional[TeamMemberSettings] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Update the properties of the specified team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        summary : typing.Optional[TeamSummary]
            Contains summary information about the team, including number of owners, members, and guests

        guest_settings : typing.Optional[TeamGuestSettings]
            Settings to configure whether guests can create, update, or delete channels in the team

        visibility : typing.Optional[TeamVisibility]
            The visibility of the group and team. Defaults to Public

        display_name : typing.Optional[str]
            The name of the team

        is_archived : typing.Optional[bool]
            Whether this team is in read-only mode

        odata_type : typing.Optional[str]

        first_channel_name : typing.Optional[str]
            The name of the first channel in the team. This is an optional property, only used during team creation and isn't returned in methods to get and list teams

        created_date_time : typing.Optional[dt.datetime]
            Timestamp at which the team was created

        description : typing.Optional[str]
            An optional description for the team. Maximum length: 1,024 characters

        classification : typing.Optional[str]
            An optional label. Typically describes the data or business sensitivity of the team. Must match one of a preconfigured set in the tenant's directory

        internal_id : typing.Optional[str]
            A unique ID for the team that was used in a few places such as the audit log/Office 365 Management Activity API

        messaging_settings : typing.Optional[TeamMessagingSettings]
            Settings to configure messaging and mentions in the team

        fun_settings : typing.Optional[TeamFunSettings]
            Settings to configure use of Giphy, memes, and stickers in the team

        web_url : typing.Optional[str]
            A hyperlink that goes to the team in the Microsoft Teams client. You get this URL when you right-click a team in the Microsoft Teams client and select Get link to team. This URL should be treated as an opaque blob, and not parsed

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        specialization : typing.Optional[TeamSpecialization]
            Optional. Indicates whether the team is intended for a particular use case. Each team specialization has access to unique behaviors and experiences targeted to its use case

        member_settings : typing.Optional[TeamMemberSettings]
            Settings to configure whether members can perform certain actions, for example, create channels and add bots, in the team

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"teams/{encode_path_param(team_id)}",
            method="PATCH",
            json={
                "summary": convert_and_respect_annotation_metadata(
                    object_=summary, annotation=TeamSummary, direction="write"
                ),
                "guestSettings": convert_and_respect_annotation_metadata(
                    object_=guest_settings, annotation=TeamGuestSettings, direction="write"
                ),
                "visibility": convert_and_respect_annotation_metadata(
                    object_=visibility, annotation=TeamVisibility, direction="write"
                ),
                "displayName": display_name,
                "isArchived": is_archived,
                "@odata.type": odata_type,
                "firstChannelName": first_channel_name,
                "createdDateTime": created_date_time,
                "description": description,
                "classification": classification,
                "internalId": internal_id,
                "messagingSettings": convert_and_respect_annotation_metadata(
                    object_=messaging_settings, annotation=TeamMessagingSettings, direction="write"
                ),
                "funSettings": convert_and_respect_annotation_metadata(
                    object_=fun_settings, annotation=TeamFunSettings, direction="write"
                ),
                "webUrl": web_url,
                "tenantId": tenant_id,
                "specialization": specialization,
                "memberSettings": convert_and_respect_annotation_metadata(
                    object_=member_settings, annotation=TeamMemberSettings, direction="write"
                ),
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
