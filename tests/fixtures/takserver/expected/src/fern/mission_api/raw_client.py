

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.api_response_external_mission_data import ApiResponseExternalMissionData
from ..types.api_response_integer import ApiResponseInteger
from ..types.api_response_list_entry_entry_string_string_string import ApiResponseListEntryEntryStringStringString
from ..types.api_response_list_entry_string_string import ApiResponseListEntryStringString
from ..types.api_response_list_log_entry import ApiResponseListLogEntry
from ..types.api_response_list_mission import ApiResponseListMission
from ..types.api_response_list_mission_change import ApiResponseListMissionChange
from ..types.api_response_list_mission_invitation import ApiResponseListMissionInvitation
from ..types.api_response_list_mission_layer import ApiResponseListMissionLayer
from ..types.api_response_list_mission_subscription import ApiResponseListMissionSubscription
from ..types.api_response_list_resource import ApiResponseListResource
from ..types.api_response_list_string import ApiResponseListString
from ..types.api_response_log_entry import ApiResponseLogEntry
from ..types.api_response_map_layer import ApiResponseMapLayer
from ..types.api_response_mission import ApiResponseMission
from ..types.api_response_mission_layer import ApiResponseMissionLayer
from ..types.api_response_mission_role import ApiResponseMissionRole
from ..types.api_response_mission_subscription import ApiResponseMissionSubscription
from ..types.api_response_navigable_set_resource import ApiResponseNavigableSetResource
from ..types.api_response_set_mission import ApiResponseSetMission
from ..types.api_response_set_mission_change import ApiResponseSetMissionChange
from ..types.api_response_set_mission_invitation import ApiResponseSetMissionInvitation
from ..types.api_response_set_string import ApiResponseSetString
from ..types.api_response_string import ApiResponseString
from ..types.mission_content import MissionContent
from ..types.mission_subscription import MissionSubscription
from ..types.remote_subscription import RemoteSubscription
from .types.copy_mission_request_default_role import CopyMissionRequestDefaultRole
from .types.create_mission_allow_dupe_request_default_role import CreateMissionAllowDupeRequestDefaultRole
from .types.create_mission_layer_by_guid_request_type import CreateMissionLayerByGuidRequestType
from .types.create_mission_layer_request_type import CreateMissionLayerRequestType
from .types.create_mission_request_default_role import CreateMissionRequestDefaultRole
from .types.invite_to_mission_by_guid_request_role import InviteToMissionByGuidRequestRole
from .types.invite_to_mission_by_guid_request_type import InviteToMissionByGuidRequestType
from .types.invite_to_mission_request_role import InviteToMissionRequestRole
from .types.invite_to_mission_request_type import InviteToMissionRequestType
from .types.set_mission_role_by_guid_request_role import SetMissionRoleByGuidRequestRole
from .types.set_mission_role_request_role import SetMissionRoleRequestRole
from .types.uninvite_from_mission_by_guid_request_type import UninviteFromMissionByGuidRequestType
from .types.uninvite_from_mission_request_type import UninviteFromMissionRequestType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMissionApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def set_expiration1(
        self,
        name: str,
        *,
        expiration: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        expiration : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/expiration",
            method="PUT",
            params={
                "expiration": expiration,
            },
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

    def get_mission(
        self,
        name: str,
        *,
        password: typing.Optional[str] = None,
        changes: typing.Optional[bool] = None,
        logs: typing.Optional[bool] = None,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        password : typing.Optional[str]

        changes : typing.Optional[bool]

        logs : typing.Optional[bool]

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}",
            method="GET",
            params={
                "password": password,
                "changes": changes,
                "logs": logs,
                "secago": secago,
                "start": serialize_datetime(start) if start is not None else None,
                "end": serialize_datetime(end) if end is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def create_mission_allow_dupe(
        self,
        name: str,
        *,
        request: str,
        creator_uid: typing.Optional[str] = None,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        description: typing.Optional[str] = None,
        chat_room: typing.Optional[str] = None,
        base_layer: typing.Optional[str] = None,
        bbox: typing.Optional[str] = None,
        bounding_polygon: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        path: typing.Optional[str] = None,
        classification: typing.Optional[str] = None,
        tool: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
        default_role: typing.Optional[CreateMissionAllowDupeRequestDefaultRole] = None,
        expiration: typing.Optional[int] = None,
        invite_only: typing.Optional[bool] = None,
        allow_dupe: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        request : str

        creator_uid : typing.Optional[str]

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        description : typing.Optional[str]

        chat_room : typing.Optional[str]

        base_layer : typing.Optional[str]

        bbox : typing.Optional[str]

        bounding_polygon : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        path : typing.Optional[str]

        classification : typing.Optional[str]

        tool : typing.Optional[str]

        password : typing.Optional[str]

        default_role : typing.Optional[CreateMissionAllowDupeRequestDefaultRole]

        expiration : typing.Optional[int]

        invite_only : typing.Optional[bool]

        allow_dupe : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}",
            method="POST",
            params={
                "creatorUid": creator_uid,
                "group": group,
                "description": description,
                "chatRoom": chat_room,
                "baseLayer": base_layer,
                "bbox": bbox,
                "boundingPolygon": bounding_polygon,
                "path": path,
                "classification": classification,
                "tool": tool,
                "password": password,
                "defaultRole": default_role,
                "expiration": expiration,
                "inviteOnly": invite_only,
                "allowDupe": allow_dupe,
            },
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def create_mission(
        self,
        name: str,
        *,
        request: str,
        creator_uid: typing.Optional[str] = None,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        description: typing.Optional[str] = None,
        chat_room: typing.Optional[str] = None,
        base_layer: typing.Optional[str] = None,
        bbox: typing.Optional[str] = None,
        bounding_polygon: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        path: typing.Optional[str] = None,
        classification: typing.Optional[str] = None,
        tool: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
        default_role: typing.Optional[CreateMissionRequestDefaultRole] = None,
        expiration: typing.Optional[int] = None,
        invite_only: typing.Optional[bool] = None,
        allow_group_change: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        request : str

        creator_uid : typing.Optional[str]

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        description : typing.Optional[str]

        chat_room : typing.Optional[str]

        base_layer : typing.Optional[str]

        bbox : typing.Optional[str]

        bounding_polygon : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        path : typing.Optional[str]

        classification : typing.Optional[str]

        tool : typing.Optional[str]

        password : typing.Optional[str]

        default_role : typing.Optional[CreateMissionRequestDefaultRole]

        expiration : typing.Optional[int]

        invite_only : typing.Optional[bool]

        allow_group_change : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}",
            method="PUT",
            params={
                "creatorUid": creator_uid,
                "group": group,
                "description": description,
                "chatRoom": chat_room,
                "baseLayer": base_layer,
                "bbox": bbox,
                "boundingPolygon": bounding_polygon,
                "path": path,
                "classification": classification,
                "tool": tool,
                "password": password,
                "defaultRole": default_role,
                "expiration": expiration,
                "inviteOnly": invite_only,
                "allowGroupChange": allow_group_change,
            },
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def delete_mission(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        deep_delete: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        deep_delete : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
                "deepDelete": deep_delete,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def add_uid_keyword(
        self,
        name: str,
        uid: str,
        *,
        request: typing.Sequence[str],
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        uid : str

        request : typing.Sequence[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/uid/{encode_path_param(uid)}/keywords",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json=request,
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

    def clear_uid_keywords(
        self,
        name: str,
        uid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        uid : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/uid/{encode_path_param(uid)}/keywords",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    def set_password(
        self,
        name: str,
        *,
        password: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        password : typing.Optional[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/password",
            method="PUT",
            params={
                "password": password,
                "creatorUid": creator_uid,
            },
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

    def remove_password(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/password",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    def set_keywords(
        self,
        name: str,
        *,
        request: typing.Sequence[str],
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        request : typing.Sequence[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/keywords",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def clear_keywords(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/keywords",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def invite_to_mission(
        self,
        name: str,
        type: InviteToMissionRequestType,
        invitee: str,
        *,
        creator_uid: str,
        role: typing.Optional[InviteToMissionRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        type : InviteToMissionRequestType

        invitee : str

        creator_uid : str

        role : typing.Optional[InviteToMissionRequestRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/invite/{encode_path_param(type)}/{encode_path_param(invitee)}",
            method="PUT",
            params={
                "creatorUid": creator_uid,
                "role": role,
            },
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

    def uninvite_from_mission(
        self,
        name: str,
        type: UninviteFromMissionRequestType,
        invitee: str,
        *,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        type : UninviteFromMissionRequestType

        invitee : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/invite/{encode_path_param(type)}/{encode_path_param(invitee)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    def add_mission_content(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        hashes: typing.Optional[typing.Sequence[str]] = OMIT,
        uids: typing.Optional[typing.Sequence[str]] = OMIT,
        paths: typing.Optional[typing.Dict[str, typing.Sequence[MissionContent]]] = OMIT,
        after: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        hashes : typing.Optional[typing.Sequence[str]]

        uids : typing.Optional[typing.Sequence[str]]

        paths : typing.Optional[typing.Dict[str, typing.Sequence[MissionContent]]]

        after : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/contents",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "hashes": hashes,
                "uids": uids,
                "paths": convert_and_respect_annotation_metadata(
                    object_=paths, annotation=typing.Dict[str, typing.Sequence[MissionContent]], direction="write"
                ),
                "after": after,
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
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def remove_mission_content(
        self,
        name: str,
        *,
        hash: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        hash : typing.Optional[str]

        uid : typing.Optional[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/contents",
            method="DELETE",
            params={
                "hash": hash,
                "uid": uid,
                "creatorUid": creator_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def add_mission_package(
        self, name: str, *, creator_uid: str, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListMissionChange]:
        """
        Parameters
        ----------
        name : str

        creator_uid : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListMissionChange]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/contents/missionpackage",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionChange,
                    parse_obj_as(
                        type_=ApiResponseListMissionChange,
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

    def add_content_keyword(
        self,
        name: str,
        hash: str,
        *,
        request: typing.Sequence[str],
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        hash : str

        request : typing.Sequence[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/content/{encode_path_param(hash)}/keywords",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json=request,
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

    def clear_content_keywords(
        self,
        name: str,
        hash: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        hash : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/content/{encode_path_param(hash)}/keywords",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    def get_subscription_for_user(
        self,
        mission_name: str,
        *,
        uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseMissionSubscription]:
        """
        Parameters
        ----------
        mission_name : str

        uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMissionSubscription]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/subscription",
            method="GET",
            params={
                "uid": uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionSubscription,
                    parse_obj_as(
                        type_=ApiResponseMissionSubscription,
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

    def set_subscription_role(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        request: typing.Sequence[MissionSubscription],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        request : typing.Sequence[MissionSubscription]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/subscription",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[MissionSubscription], direction="write"
            ),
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

    def create_mission_subscription(
        self,
        mission_name: str,
        *,
        uid: typing.Optional[str] = None,
        topic: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseMissionSubscription]:
        """
        Parameters
        ----------
        mission_name : str

        uid : typing.Optional[str]

        topic : typing.Optional[str]

        password : typing.Optional[str]

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMissionSubscription]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/subscription",
            method="PUT",
            params={
                "uid": uid,
                "topic": topic,
                "password": password,
                "secago": secago,
                "start": serialize_datetime(start) if start is not None else None,
                "end": serialize_datetime(end) if end is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionSubscription,
                    parse_obj_as(
                        type_=ApiResponseMissionSubscription,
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

    def delete_mission_subscription(
        self,
        mission_name: str,
        *,
        uid: typing.Optional[str] = None,
        topic: typing.Optional[str] = None,
        disconnect_only: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        uid : typing.Optional[str]

        topic : typing.Optional[str]

        disconnect_only : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/subscription",
            method="DELETE",
            params={
                "uid": uid,
                "topic": topic,
                "disconnectOnly": disconnect_only,
            },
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

    def get_mission_role_from_token(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseMissionRole]:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMissionRole]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/role",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionRole,
                    parse_obj_as(
                        type_=ApiResponseMissionRole,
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

    def set_mission_role(
        self,
        mission_name: str,
        *,
        client_uid: typing.Optional[str] = None,
        username: typing.Optional[str] = None,
        role: typing.Optional[SetMissionRoleRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        client_uid : typing.Optional[str]

        username : typing.Optional[str]

        role : typing.Optional[SetMissionRoleRequestRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/role",
            method="PUT",
            params={
                "clientUid": client_uid,
                "username": username,
                "role": role,
            },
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

    def create_map_layer(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        map_layer_creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        map_layer_creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/maplayers",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "minZoom": min_zoom,
                "maxZoom": max_zoom,
                "north": north,
                "south": south,
                "east": east,
                "west": west,
                "uid": uid,
                "creatorUid": creator_uid,
                "name": name,
                "description": description,
                "type": type,
                "url": url,
                "tileType": tile_type,
                "serverParts": server_parts,
                "backgroundColor": background_color,
                "tileUpdate": tile_update,
                "additionalParameters": additional_parameters,
                "coordinateSystem": coordinate_system,
                "version": version,
                "layers": layers,
                "path": path,
                "after": after,
                "opacity": opacity,
                "createTime": create_time,
                "modifiedTime": modified_time,
                "defaultLayer": default_layer,
                "enabled": enabled,
                "ignoreErrors": ignore_errors,
                "invertYCoordinate": invert_y_coordinate,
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
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    def update_map_layer(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        map_layer_creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        map_layer_creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/maplayers",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "minZoom": min_zoom,
                "maxZoom": max_zoom,
                "north": north,
                "south": south,
                "east": east,
                "west": west,
                "uid": uid,
                "creatorUid": creator_uid,
                "name": name,
                "description": description,
                "type": type,
                "url": url,
                "tileType": tile_type,
                "serverParts": server_parts,
                "backgroundColor": background_color,
                "tileUpdate": tile_update,
                "additionalParameters": additional_parameters,
                "coordinateSystem": coordinate_system,
                "version": version,
                "layers": layers,
                "path": path,
                "after": after,
                "opacity": opacity,
                "createTime": create_time,
                "modifiedTime": modified_time,
                "defaultLayer": default_layer,
                "enabled": enabled,
                "ignoreErrors": ignore_errors,
                "invertYCoordinate": invert_y_coordinate,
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
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    def get_mission_layers(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListMissionLayer]:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListMissionLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/layers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionLayer,
                    parse_obj_as(
                        type_=ApiResponseListMissionLayer,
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

    def create_mission_layer(
        self,
        mission_name: str,
        *,
        name: str,
        type: CreateMissionLayerRequestType,
        creator_uid: str,
        uid: typing.Optional[str] = None,
        parent_uid: typing.Optional[str] = None,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseMissionLayer]:
        """
        Parameters
        ----------
        mission_name : str

        name : str

        type : CreateMissionLayerRequestType

        creator_uid : str

        uid : typing.Optional[str]

        parent_uid : typing.Optional[str]

        after_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMissionLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/layers",
            method="PUT",
            params={
                "name": name,
                "type": type,
                "uid": uid,
                "parentUid": parent_uid,
                "afterUid": after_uid,
                "creatorUid": creator_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionLayer,
                    parse_obj_as(
                        type_=ApiResponseMissionLayer,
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

    def delete_mission_layer(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        uid : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/layers",
            method="DELETE",
            params={
                "uid": uid,
                "creatorUid": creator_uid,
            },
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

    def set_layer_name(
        self,
        mission_name: str,
        layer_uid: str,
        *,
        name: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        layer_uid : str

        name : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/layers/{encode_path_param(layer_uid)}/name",
            method="PUT",
            params={
                "name": name,
                "creatorUid": creator_uid,
            },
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

    def set_layer_parent(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        layer_uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        parent_uid: typing.Optional[str] = None,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        layer_uid : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        parent_uid : typing.Optional[str]

        after_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/layers/parent",
            method="PUT",
            params={
                "layerUid": layer_uid,
                "parentUid": parent_uid,
                "afterUid": after_uid,
                "creatorUid": creator_uid,
            },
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

    def copy_mission(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        copy_name: str,
        copy_path: typing.Optional[str] = None,
        default_role: typing.Optional[CopyMissionRequestDefaultRole] = None,
        password: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        copy_name : str

        copy_path : typing.Optional[str]

        default_role : typing.Optional[CopyMissionRequestDefaultRole]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/copy",
            method="PUT",
            params={
                "creatorUid": creator_uid,
                "copyName": copy_name,
                "copyPath": copy_path,
                "defaultRole": default_role,
                "password": password,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def set_parent(
        self, child_name: str, parent_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        child_name : str

        parent_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(child_name)}/parent/{encode_path_param(parent_name)}",
            method="PUT",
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

    def post_log_entry(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        creator_uid: typing.Optional[str] = OMIT,
        entry_uid: typing.Optional[str] = OMIT,
        mission_names: typing.Optional[typing.Sequence[str]] = OMIT,
        servertime: typing.Optional[dt.datetime] = OMIT,
        dtg: typing.Optional[dt.datetime] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        content_hashes: typing.Optional[typing.Sequence[str]] = OMIT,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseLogEntry]:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        content : typing.Optional[str]

        creator_uid : typing.Optional[str]

        entry_uid : typing.Optional[str]

        mission_names : typing.Optional[typing.Sequence[str]]

        servertime : typing.Optional[dt.datetime]

        dtg : typing.Optional[dt.datetime]

        created : typing.Optional[dt.datetime]

        content_hashes : typing.Optional[typing.Sequence[str]]

        keywords : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseLogEntry]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/missions/logs/entries",
            method="POST",
            json={
                "id": id,
                "content": content,
                "creatorUid": creator_uid,
                "entryUid": entry_uid,
                "missionNames": mission_names,
                "servertime": servertime,
                "dtg": dtg,
                "created": created,
                "contentHashes": content_hashes,
                "keywords": keywords,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseLogEntry,
                    parse_obj_as(
                        type_=ApiResponseLogEntry,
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

    def update_log_entry(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        creator_uid: typing.Optional[str] = OMIT,
        entry_uid: typing.Optional[str] = OMIT,
        mission_names: typing.Optional[typing.Sequence[str]] = OMIT,
        servertime: typing.Optional[dt.datetime] = OMIT,
        dtg: typing.Optional[dt.datetime] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        content_hashes: typing.Optional[typing.Sequence[str]] = OMIT,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseLogEntry]:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        content : typing.Optional[str]

        creator_uid : typing.Optional[str]

        entry_uid : typing.Optional[str]

        mission_names : typing.Optional[typing.Sequence[str]]

        servertime : typing.Optional[dt.datetime]

        dtg : typing.Optional[dt.datetime]

        created : typing.Optional[dt.datetime]

        content_hashes : typing.Optional[typing.Sequence[str]]

        keywords : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseLogEntry]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/missions/logs/entries",
            method="PUT",
            json={
                "id": id,
                "content": content,
                "creatorUid": creator_uid,
                "entryUid": entry_uid,
                "missionNames": mission_names,
                "servertime": servertime,
                "dtg": dtg,
                "created": created,
                "contentHashes": content_hashes,
                "keywords": keywords,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseLogEntry,
                    parse_obj_as(
                        type_=ApiResponseLogEntry,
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

    def set_layer_position(
        self,
        mission_name: str,
        layer_uid: str,
        *,
        creator_uid: str,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        layer_uid : str

        creator_uid : str

        after_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_name)}/layers/{encode_path_param(layer_uid)}/position",
            method="PUT",
            params={
                "afterUid": after_uid,
                "creatorUid": creator_uid,
            },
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

    def get_subscription_for_user_by_guid(
        self,
        mission_guid: str,
        *,
        uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseMissionSubscription]:
        """
        Parameters
        ----------
        mission_guid : str

        uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMissionSubscription]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/subscription",
            method="GET",
            params={
                "uid": uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionSubscription,
                    parse_obj_as(
                        type_=ApiResponseMissionSubscription,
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

    def set_subscription_role_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        request: typing.Sequence[MissionSubscription],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : str

        request : typing.Sequence[MissionSubscription]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/subscription",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[MissionSubscription], direction="write"
            ),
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

    def create_mission_subscription_by_guid(
        self,
        mission_guid: str,
        *,
        uid: typing.Optional[str] = None,
        topic: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseMissionSubscription]:
        """
        Parameters
        ----------
        mission_guid : str

        uid : typing.Optional[str]

        topic : typing.Optional[str]

        password : typing.Optional[str]

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMissionSubscription]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/subscription",
            method="PUT",
            params={
                "uid": uid,
                "topic": topic,
                "password": password,
                "secago": secago,
                "start": serialize_datetime(start) if start is not None else None,
                "end": serialize_datetime(end) if end is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionSubscription,
                    parse_obj_as(
                        type_=ApiResponseMissionSubscription,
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

    def delete_mission_subscription_by_guid(
        self,
        mission_guid: str,
        *,
        uid: typing.Optional[str] = None,
        topic: typing.Optional[str] = None,
        disconnect_only: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        uid : typing.Optional[str]

        topic : typing.Optional[str]

        disconnect_only : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/subscription",
            method="DELETE",
            params={
                "uid": uid,
                "topic": topic,
                "disconnectOnly": disconnect_only,
            },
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

    def get_mission_role_from_token_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseMissionRole]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMissionRole]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/role",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionRole,
                    parse_obj_as(
                        type_=ApiResponseMissionRole,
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

    def set_mission_role_by_guid(
        self,
        mission_guid: str,
        *,
        client_uid: typing.Optional[str] = None,
        username: typing.Optional[str] = None,
        role: typing.Optional[SetMissionRoleByGuidRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        client_uid : typing.Optional[str]

        username : typing.Optional[str]

        role : typing.Optional[SetMissionRoleByGuidRequestRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/role",
            method="PUT",
            params={
                "clientUid": client_uid,
                "username": username,
                "role": role,
            },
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

    def create_map_layer_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        map_layer_creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : str

        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        map_layer_creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/maplayers",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "minZoom": min_zoom,
                "maxZoom": max_zoom,
                "north": north,
                "south": south,
                "east": east,
                "west": west,
                "uid": uid,
                "creatorUid": creator_uid,
                "name": name,
                "description": description,
                "type": type,
                "url": url,
                "tileType": tile_type,
                "serverParts": server_parts,
                "backgroundColor": background_color,
                "tileUpdate": tile_update,
                "additionalParameters": additional_parameters,
                "coordinateSystem": coordinate_system,
                "version": version,
                "layers": layers,
                "path": path,
                "after": after,
                "opacity": opacity,
                "createTime": create_time,
                "modifiedTime": modified_time,
                "defaultLayer": default_layer,
                "enabled": enabled,
                "ignoreErrors": ignore_errors,
                "invertYCoordinate": invert_y_coordinate,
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
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    def update_map_layer_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        map_layer_creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : str

        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        map_layer_creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/maplayers",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "minZoom": min_zoom,
                "maxZoom": max_zoom,
                "north": north,
                "south": south,
                "east": east,
                "west": west,
                "uid": uid,
                "creatorUid": creator_uid,
                "name": name,
                "description": description,
                "type": type,
                "url": url,
                "tileType": tile_type,
                "serverParts": server_parts,
                "backgroundColor": background_color,
                "tileUpdate": tile_update,
                "additionalParameters": additional_parameters,
                "coordinateSystem": coordinate_system,
                "version": version,
                "layers": layers,
                "path": path,
                "after": after,
                "opacity": opacity,
                "createTime": create_time,
                "modifiedTime": modified_time,
                "defaultLayer": default_layer,
                "enabled": enabled,
                "ignoreErrors": ignore_errors,
                "invertYCoordinate": invert_y_coordinate,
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
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    def get_mission_layers_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListMissionLayer]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListMissionLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionLayer,
                    parse_obj_as(
                        type_=ApiResponseListMissionLayer,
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

    def create_mission_layer_by_guid(
        self,
        mission_guid: str,
        *,
        name: str,
        type: CreateMissionLayerByGuidRequestType,
        creator_uid: str,
        uid: typing.Optional[str] = None,
        parent_uid: typing.Optional[str] = None,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseMissionLayer]:
        """
        Parameters
        ----------
        mission_guid : str

        name : str

        type : CreateMissionLayerByGuidRequestType

        creator_uid : str

        uid : typing.Optional[str]

        parent_uid : typing.Optional[str]

        after_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMissionLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers",
            method="PUT",
            params={
                "name": name,
                "type": type,
                "uid": uid,
                "parentUid": parent_uid,
                "afterUid": after_uid,
                "creatorUid": creator_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionLayer,
                    parse_obj_as(
                        type_=ApiResponseMissionLayer,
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

    def delete_mission_layer_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : str

        uid : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers",
            method="DELETE",
            params={
                "uid": uid,
                "creatorUid": creator_uid,
            },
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

    def set_layer_position_by_guid(
        self,
        mission_guid: str,
        layer_uid: str,
        *,
        creator_uid: str,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        layer_uid : str

        creator_uid : str

        after_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers/{encode_path_param(layer_uid)}/position",
            method="PUT",
            params={
                "afterUid": after_uid,
                "creatorUid": creator_uid,
            },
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

    def set_layer_name_by_guid(
        self,
        mission_guid: str,
        layer_uid: str,
        *,
        name: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        layer_uid : str

        name : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers/{encode_path_param(layer_uid)}/name",
            method="PUT",
            params={
                "name": name,
                "creatorUid": creator_uid,
            },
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

    def set_layer_parent_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        layer_uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        parent_uid: typing.Optional[str] = None,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : str

        layer_uid : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        parent_uid : typing.Optional[str]

        after_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers/parent",
            method="PUT",
            params={
                "layerUid": layer_uid,
                "parentUid": parent_uid,
                "afterUid": after_uid,
                "creatorUid": creator_uid,
            },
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

    def invite_to_mission_by_guid(
        self,
        mission_guid: str,
        type: InviteToMissionByGuidRequestType,
        invitee: str,
        *,
        creator_uid: str,
        role: typing.Optional[InviteToMissionByGuidRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        type : InviteToMissionByGuidRequestType

        invitee : str

        creator_uid : str

        role : typing.Optional[InviteToMissionByGuidRequestRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/invite/{encode_path_param(type)}/{encode_path_param(invitee)}",
            method="PUT",
            params={
                "creatorUid": creator_uid,
                "role": role,
            },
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

    def uninvite_from_mission_by_guid(
        self,
        mission_guid: str,
        type: UninviteFromMissionByGuidRequestType,
        invitee: str,
        *,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        type : UninviteFromMissionByGuidRequestType

        invitee : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/invite/{encode_path_param(type)}/{encode_path_param(invitee)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    def set_expiration_by_guid(
        self,
        guid: str,
        *,
        expiration: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        guid : str

        expiration : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/expiration",
            method="PUT",
            params={
                "expiration": expiration,
            },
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

    def set_password_by_guid(
        self,
        guid: str,
        *,
        password: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        guid : str

        password : typing.Optional[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/password",
            method="PUT",
            params={
                "password": password,
                "creatorUid": creator_uid,
            },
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

    def remove_password_by_guid(
        self,
        guid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        guid : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/password",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    def add_mission_content_by_guid(
        self,
        guid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        hashes: typing.Optional[typing.Sequence[str]] = OMIT,
        uids: typing.Optional[typing.Sequence[str]] = OMIT,
        paths: typing.Optional[typing.Dict[str, typing.Sequence[MissionContent]]] = OMIT,
        after: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        guid : str

        creator_uid : typing.Optional[str]

        hashes : typing.Optional[typing.Sequence[str]]

        uids : typing.Optional[typing.Sequence[str]]

        paths : typing.Optional[typing.Dict[str, typing.Sequence[MissionContent]]]

        after : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/contents",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "hashes": hashes,
                "uids": uids,
                "paths": convert_and_respect_annotation_metadata(
                    object_=paths, annotation=typing.Dict[str, typing.Sequence[MissionContent]], direction="write"
                ),
                "after": after,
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
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def remove_mission_content_by_guid(
        self,
        guid: str,
        *,
        hash: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        guid : str

        hash : typing.Optional[str]

        uid : typing.Optional[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/contents",
            method="DELETE",
            params={
                "hash": hash,
                "uid": uid,
                "creatorUid": creator_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def set_parent_by_guid(
        self, child_guid: str, parent_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        child_guid : str

        parent_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(child_guid)}/parent/guid/{encode_path_param(parent_guid)}",
            method="PUT",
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

    def set_external_mission_data(
        self,
        name_: str,
        *,
        creator_uid: str,
        name: typing.Optional[str] = OMIT,
        tool: typing.Optional[str] = OMIT,
        url_data: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        uid: typing.Optional[str] = OMIT,
        url_view: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseExternalMissionData]:
        """
        Parameters
        ----------
        name_ : str

        creator_uid : str

        name : typing.Optional[str]

        tool : typing.Optional[str]

        url_data : typing.Optional[str]

        notes : typing.Optional[str]

        uid : typing.Optional[str]

        url_view : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseExternalMissionData]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name_)}/externaldata",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "name": name,
                "tool": tool,
                "urlData": url_data,
                "notes": notes,
                "uid": uid,
                "urlView": url_view,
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
                    ApiResponseExternalMissionData,
                    parse_obj_as(
                        type_=ApiResponseExternalMissionData,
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

    def notify_external_data_changed(
        self,
        name: str,
        id: str,
        *,
        creator_uid: str,
        notes: str,
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        id : str

        creator_uid : str

        notes : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/externaldata/{encode_path_param(id)}/change",
            method="POST",
            params={
                "creatorUid": creator_uid,
                "notes": notes,
            },
            json=request,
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

    def send_mission_archive(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/send",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def send_mission_invites(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/invite",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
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

    def add_feed(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        data_feed_uid: str,
        filter_polygon: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter_cot_types: typing.Optional[str] = None,
        filter_callsign: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        data_feed_uid : str

        filter_polygon : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        filter_cot_types : typing.Optional[str]

        filter_callsign : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/feed",
            method="POST",
            params={
                "creatorUid": creator_uid,
                "dataFeedUid": data_feed_uid,
                "filterPolygon": filter_polygon,
                "filterCotTypes": filter_cot_types,
                "filterCallsign": filter_callsign,
            },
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

    def add_feed_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        data_feed_uid: str,
        filter_polygon: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter_cot_types: typing.Optional[str] = None,
        filter_callsign: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : str

        data_feed_uid : str

        filter_polygon : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        filter_cot_types : typing.Optional[str]

        filter_callsign : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_guid)}/feed",
            method="POST",
            params={
                "creatorUid": creator_uid,
                "dataFeedUid": data_feed_uid,
                "filterPolygon": filter_polygon,
                "filterCotTypes": filter_cot_types,
                "filterCallsign": filter_callsign,
            },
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

    def send_mission_invites_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/invite",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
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

    def set_external_mission_data_by_guid(
        self,
        guid: str,
        *,
        creator_uid: str,
        name: typing.Optional[str] = OMIT,
        tool: typing.Optional[str] = OMIT,
        url_data: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        uid: typing.Optional[str] = OMIT,
        url_view: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseExternalMissionData]:
        """
        Parameters
        ----------
        guid : str

        creator_uid : str

        name : typing.Optional[str]

        tool : typing.Optional[str]

        url_data : typing.Optional[str]

        notes : typing.Optional[str]

        uid : typing.Optional[str]

        url_view : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseExternalMissionData]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/externaldata",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "name": name,
                "tool": tool,
                "urlData": url_data,
                "notes": notes,
                "uid": uid,
                "urlView": url_view,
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
                    ApiResponseExternalMissionData,
                    parse_obj_as(
                        type_=ApiResponseExternalMissionData,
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

    def notify_external_data_changed_by_guid(
        self,
        guid: str,
        id: str,
        *,
        creator_uid: str,
        notes: str,
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        guid : str

        id : str

        creator_uid : str

        notes : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/externaldata/{encode_path_param(id)}/change",
            method="POST",
            params={
                "creatorUid": creator_uid,
                "notes": notes,
            },
            json=request,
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

    def send_mission_archive_by_guid(
        self, guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/send",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def search_sync(
        self,
        *,
        box: typing.Optional[str] = None,
        circle: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        min_altitude: typing.Optional[float] = None,
        max_altitude: typing.Optional[float] = None,
        filename: typing.Optional[str] = None,
        keyword: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        mimetype: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        hash: typing.Optional[str] = None,
        mission: typing.Optional[str] = None,
        tool: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseNavigableSetResource]:
        """
        Parameters
        ----------
        box : typing.Optional[str]

        circle : typing.Optional[str]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        min_altitude : typing.Optional[float]

        max_altitude : typing.Optional[float]

        filename : typing.Optional[str]

        keyword : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        mimetype : typing.Optional[str]

        name : typing.Optional[str]

        uid : typing.Optional[str]

        hash : typing.Optional[str]

        mission : typing.Optional[str]

        tool : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseNavigableSetResource]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/sync/search",
            method="GET",
            params={
                "box": box,
                "circle": circle,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
                "minAltitude": min_altitude,
                "maxAltitude": max_altitude,
                "filename": filename,
                "keyword": keyword,
                "mimetype": mimetype,
                "name": name,
                "uid": uid,
                "hash": hash,
                "mission": mission,
                "tool": tool,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseNavigableSetResource,
                    parse_obj_as(
                        type_=ApiResponseNavigableSetResource,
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

    def get_resource(
        self, hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListResource]:
        """
        Parameters
        ----------
        hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListResource]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/resources/{encode_path_param(hash)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListResource,
                    parse_obj_as(
                        type_=ApiResponseListResource,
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

    def get_paged_missions(
        self,
        *,
        password_protected: typing.Optional[bool] = None,
        default_role: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        pagesize: typing.Optional[int] = None,
        tool: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        name_filter: typing.Optional[str] = None,
        uid_filter: typing.Optional[str] = None,
        ascending: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseListMission]:
        """
        Parameters
        ----------
        password_protected : typing.Optional[bool]

        default_role : typing.Optional[bool]

        page : typing.Optional[int]

        pagesize : typing.Optional[int]

        tool : typing.Optional[str]

        sort : typing.Optional[str]

        name_filter : typing.Optional[str]

        uid_filter : typing.Optional[str]

        ascending : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/pagedmissions",
            method="GET",
            params={
                "passwordProtected": password_protected,
                "defaultRole": default_role,
                "page": page,
                "pagesize": pagesize,
                "tool": tool,
                "sort": sort,
                "nameFilter": name_filter,
                "uidFilter": uid_filter,
                "ascending": ascending,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMission,
                    parse_obj_as(
                        type_=ApiResponseListMission,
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

    def get_all_missions(
        self,
        *,
        password_protected: typing.Optional[bool] = None,
        default_role: typing.Optional[bool] = None,
        tool: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseListMission]:
        """
        Parameters
        ----------
        password_protected : typing.Optional[bool]

        default_role : typing.Optional[bool]

        tool : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/missions",
            method="GET",
            params={
                "passwordProtected": password_protected,
                "defaultRole": default_role,
                "tool": tool,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMission,
                    parse_obj_as(
                        type_=ApiResponseListMission,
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

    def delete_mission_by_guid(
        self,
        *,
        guid: str,
        creator_uid: typing.Optional[str] = None,
        deep_delete: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        guid : str

        creator_uid : typing.Optional[str]

        deep_delete : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/missions",
            method="DELETE",
            params={
                "guid": guid,
                "creatorUid": creator_uid,
                "deepDelete": deep_delete,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def get_parent(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseMission]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/parent",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMission,
                    parse_obj_as(
                        type_=ApiResponseMission,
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

    def get_kml(
        self,
        name: str,
        *,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        Parameters
        ----------
        name : str

        download : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/kml",
            method="GET",
            params={
                "download": download,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    def get_latest_mission_cot_events(
        self, name: str, *, path: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[str]:
        """
        Parameters
        ----------
        name : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/cot",
            method="GET",
            params={
                "path": path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    def get_mission_contacts(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[RemoteSubscription]]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[RemoteSubscription]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/contacts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RemoteSubscription],
                    parse_obj_as(
                        type_=typing.List[RemoteSubscription],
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

    def get_children(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/children",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def get_mission_changes(
        self,
        name: str,
        *,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        squashed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMissionChange]:
        """
        Parameters
        ----------
        name : str

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        squashed : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMissionChange]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/changes",
            method="GET",
            params={
                "secago": secago,
                "start": serialize_datetime(start) if start is not None else None,
                "end": serialize_datetime(end) if end is not None else None,
                "squashed": squashed,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMissionChange,
                    parse_obj_as(
                        type_=ApiResponseSetMissionChange,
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

    def get_mission_archive1(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[str]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/archive",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    def get_read_only_access_token(
        self,
        mission_name: str,
        *,
        password: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        mission_name : str

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/token",
            method="GET",
            params={
                "password": password,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    def get_mission_subscriptions(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/subscriptions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListString,
                    parse_obj_as(
                        type_=ApiResponseListString,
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

    def get_mission_subscription_roles(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListMissionSubscription]:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListMissionSubscription]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/subscriptions/roles",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionSubscription,
                    parse_obj_as(
                        type_=ApiResponseListMissionSubscription,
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

    def get_log_entry(
        self,
        mission_name: str,
        *,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseListLogEntry]:
        """
        Parameters
        ----------
        mission_name : str

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListLogEntry]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/log",
            method="GET",
            params={
                "secago": secago,
                "start": serialize_datetime(start) if start is not None else None,
                "end": serialize_datetime(end) if end is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListLogEntry,
                    parse_obj_as(
                        type_=ApiResponseListLogEntry,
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

    def get_mission_layer(
        self, mission_name: str, layer_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseMissionLayer]:
        """
        Parameters
        ----------
        mission_name : str

        layer_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMissionLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/layers/{encode_path_param(layer_uid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionLayer,
                    parse_obj_as(
                        type_=ApiResponseMissionLayer,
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

    def get_mission_invitations(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListMissionInvitation]:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListMissionInvitation]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/invitations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionInvitation,
                    parse_obj_as(
                        type_=ApiResponseListMissionInvitation,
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

    def get_one_log_entry(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListLogEntry]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListLogEntry]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/logs/entries/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListLogEntry,
                    parse_obj_as(
                        type_=ApiResponseListLogEntry,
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

    def delete_log_entry(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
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
            f"Marti/api/missions/logs/entries/{encode_path_param(id)}",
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

    def get_all_mission_invitations_with_passwords(
        self, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseSetMissionInvitation]:
        """
        Parameters
        ----------
        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMissionInvitation]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/missions/invitations",
            method="GET",
            params={
                "clientUid": client_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMissionInvitation,
                    parse_obj_as(
                        type_=ApiResponseSetMissionInvitation,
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

    def get_mission_subscriptions_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/subscriptions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListString,
                    parse_obj_as(
                        type_=ApiResponseListString,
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

    def get_mission_subscription_roles_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListMissionSubscription]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListMissionSubscription]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/subscriptions/roles",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionSubscription,
                    parse_obj_as(
                        type_=ApiResponseListMissionSubscription,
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

    def get_mission_layer_by_guid(
        self, mission_guid: str, layer_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseMissionLayer]:
        """
        Parameters
        ----------
        mission_guid : str

        layer_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMissionLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers/{encode_path_param(layer_uid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionLayer,
                    parse_obj_as(
                        type_=ApiResponseMissionLayer,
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

    def get_kml_by_guid(
        self,
        mission_guid: str,
        *,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        Parameters
        ----------
        mission_guid : str

        download : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/kml",
            method="GET",
            params={
                "download": download,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    def get_mission_invitations_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListMissionInvitation]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListMissionInvitation]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/invitations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionInvitation,
                    parse_obj_as(
                        type_=ApiResponseListMissionInvitation,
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

    def get_latest_mission_cot_events_by_guid(
        self,
        mission_guid: str,
        *,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        Parameters
        ----------
        mission_guid : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/cot",
            method="GET",
            params={
                "path": path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    def get_mission_contacts_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[RemoteSubscription]]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[RemoteSubscription]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/contacts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RemoteSubscription],
                    parse_obj_as(
                        type_=typing.List[RemoteSubscription],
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

    def get_mission_by_guid(
        self,
        guid: str,
        *,
        password: typing.Optional[str] = None,
        changes: typing.Optional[bool] = None,
        logs: typing.Optional[bool] = None,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        guid : str

        password : typing.Optional[str]

        changes : typing.Optional[bool]

        logs : typing.Optional[bool]

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}",
            method="GET",
            params={
                "password": password,
                "changes": changes,
                "logs": logs,
                "secago": secago,
                "start": serialize_datetime(start) if start is not None else None,
                "end": serialize_datetime(end) if end is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def get_children_by_guid(
        self, guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/children",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def get_all_mission_subscriptions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListEntryStringString]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListEntryStringString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/missions/all/subscriptions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListEntryStringString,
                    parse_obj_as(
                        type_=ApiResponseListEntryStringString,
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

    def get_all_mission_subscriptions_with_guid(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListEntryEntryStringStringString]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListEntryEntryStringStringString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/missions/all/subscriptions/guid",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListEntryEntryStringStringString,
                    parse_obj_as(
                        type_=ApiResponseListEntryEntryStringStringString,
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

    def get_all_log_entries(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListLogEntry]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListLogEntry]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/missions/all/logs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListLogEntry,
                    parse_obj_as(
                        type_=ApiResponseListLogEntry,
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

    def get_all_mission_invitations(
        self, *, client_uid: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseSetString]:
        """
        Parameters
        ----------
        client_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/missions/all/invitations",
            method="GET",
            params={
                "clientUid": client_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetString,
                    parse_obj_as(
                        type_=ApiResponseSetString,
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

    def count_all_missions(
        self,
        *,
        password_protected: typing.Optional[bool] = None,
        default_role: typing.Optional[bool] = None,
        tool: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseInteger]:
        """
        Parameters
        ----------
        password_protected : typing.Optional[bool]

        default_role : typing.Optional[bool]

        tool : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseInteger]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/missioncount",
            method="GET",
            params={
                "passwordProtected": password_protected,
                "defaultRole": default_role,
                "tool": tool,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseInteger,
                    parse_obj_as(
                        type_=ApiResponseInteger,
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

    def delete_external_mission_data(
        self,
        name: str,
        id: str,
        *,
        notes: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        id : str

        notes : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/externaldata/{encode_path_param(id)}",
            method="DELETE",
            params={
                "notes": notes,
                "creatorUid": creator_uid,
            },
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

    def remove_keyword(
        self,
        name: str,
        keyword: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        keyword : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSetMission]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/keywords/{encode_path_param(keyword)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    def delete_map_layer(
        self, mission_name: str, uid: str, *, creator_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        uid : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/maplayers/{encode_path_param(uid)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    def remove_feed(
        self, mission_name: str, uid: str, *, creator_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        uid : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/feed/{encode_path_param(uid)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    def delete_map_layer_by_guid(
        self, mission_guid: str, uid: str, *, creator_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        uid : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_guid)}/maplayers/{encode_path_param(uid)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    def clear_parent(
        self, child_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        child_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(child_name)}/parent",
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

    def delete_external_mission_data_by_guid(
        self,
        guid: str,
        id: str,
        *,
        notes: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        guid : str

        id : str

        notes : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/externaldata/{encode_path_param(id)}",
            method="DELETE",
            params={
                "notes": notes,
                "creatorUid": creator_uid,
            },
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

    def clear_parent_by_guid(
        self, child_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        child_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(child_guid)}/parent",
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


class AsyncRawMissionApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def set_expiration1(
        self,
        name: str,
        *,
        expiration: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        expiration : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/expiration",
            method="PUT",
            params={
                "expiration": expiration,
            },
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

    async def get_mission(
        self,
        name: str,
        *,
        password: typing.Optional[str] = None,
        changes: typing.Optional[bool] = None,
        logs: typing.Optional[bool] = None,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        password : typing.Optional[str]

        changes : typing.Optional[bool]

        logs : typing.Optional[bool]

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}",
            method="GET",
            params={
                "password": password,
                "changes": changes,
                "logs": logs,
                "secago": secago,
                "start": serialize_datetime(start) if start is not None else None,
                "end": serialize_datetime(end) if end is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def create_mission_allow_dupe(
        self,
        name: str,
        *,
        request: str,
        creator_uid: typing.Optional[str] = None,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        description: typing.Optional[str] = None,
        chat_room: typing.Optional[str] = None,
        base_layer: typing.Optional[str] = None,
        bbox: typing.Optional[str] = None,
        bounding_polygon: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        path: typing.Optional[str] = None,
        classification: typing.Optional[str] = None,
        tool: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
        default_role: typing.Optional[CreateMissionAllowDupeRequestDefaultRole] = None,
        expiration: typing.Optional[int] = None,
        invite_only: typing.Optional[bool] = None,
        allow_dupe: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        request : str

        creator_uid : typing.Optional[str]

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        description : typing.Optional[str]

        chat_room : typing.Optional[str]

        base_layer : typing.Optional[str]

        bbox : typing.Optional[str]

        bounding_polygon : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        path : typing.Optional[str]

        classification : typing.Optional[str]

        tool : typing.Optional[str]

        password : typing.Optional[str]

        default_role : typing.Optional[CreateMissionAllowDupeRequestDefaultRole]

        expiration : typing.Optional[int]

        invite_only : typing.Optional[bool]

        allow_dupe : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}",
            method="POST",
            params={
                "creatorUid": creator_uid,
                "group": group,
                "description": description,
                "chatRoom": chat_room,
                "baseLayer": base_layer,
                "bbox": bbox,
                "boundingPolygon": bounding_polygon,
                "path": path,
                "classification": classification,
                "tool": tool,
                "password": password,
                "defaultRole": default_role,
                "expiration": expiration,
                "inviteOnly": invite_only,
                "allowDupe": allow_dupe,
            },
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def create_mission(
        self,
        name: str,
        *,
        request: str,
        creator_uid: typing.Optional[str] = None,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        description: typing.Optional[str] = None,
        chat_room: typing.Optional[str] = None,
        base_layer: typing.Optional[str] = None,
        bbox: typing.Optional[str] = None,
        bounding_polygon: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        path: typing.Optional[str] = None,
        classification: typing.Optional[str] = None,
        tool: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
        default_role: typing.Optional[CreateMissionRequestDefaultRole] = None,
        expiration: typing.Optional[int] = None,
        invite_only: typing.Optional[bool] = None,
        allow_group_change: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        request : str

        creator_uid : typing.Optional[str]

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        description : typing.Optional[str]

        chat_room : typing.Optional[str]

        base_layer : typing.Optional[str]

        bbox : typing.Optional[str]

        bounding_polygon : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        path : typing.Optional[str]

        classification : typing.Optional[str]

        tool : typing.Optional[str]

        password : typing.Optional[str]

        default_role : typing.Optional[CreateMissionRequestDefaultRole]

        expiration : typing.Optional[int]

        invite_only : typing.Optional[bool]

        allow_group_change : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}",
            method="PUT",
            params={
                "creatorUid": creator_uid,
                "group": group,
                "description": description,
                "chatRoom": chat_room,
                "baseLayer": base_layer,
                "bbox": bbox,
                "boundingPolygon": bounding_polygon,
                "path": path,
                "classification": classification,
                "tool": tool,
                "password": password,
                "defaultRole": default_role,
                "expiration": expiration,
                "inviteOnly": invite_only,
                "allowGroupChange": allow_group_change,
            },
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def delete_mission(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        deep_delete: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        deep_delete : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
                "deepDelete": deep_delete,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def add_uid_keyword(
        self,
        name: str,
        uid: str,
        *,
        request: typing.Sequence[str],
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        uid : str

        request : typing.Sequence[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/uid/{encode_path_param(uid)}/keywords",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json=request,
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

    async def clear_uid_keywords(
        self,
        name: str,
        uid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        uid : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/uid/{encode_path_param(uid)}/keywords",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    async def set_password(
        self,
        name: str,
        *,
        password: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        password : typing.Optional[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/password",
            method="PUT",
            params={
                "password": password,
                "creatorUid": creator_uid,
            },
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

    async def remove_password(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/password",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    async def set_keywords(
        self,
        name: str,
        *,
        request: typing.Sequence[str],
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        request : typing.Sequence[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/keywords",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def clear_keywords(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/keywords",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def invite_to_mission(
        self,
        name: str,
        type: InviteToMissionRequestType,
        invitee: str,
        *,
        creator_uid: str,
        role: typing.Optional[InviteToMissionRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        type : InviteToMissionRequestType

        invitee : str

        creator_uid : str

        role : typing.Optional[InviteToMissionRequestRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/invite/{encode_path_param(type)}/{encode_path_param(invitee)}",
            method="PUT",
            params={
                "creatorUid": creator_uid,
                "role": role,
            },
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

    async def uninvite_from_mission(
        self,
        name: str,
        type: UninviteFromMissionRequestType,
        invitee: str,
        *,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        type : UninviteFromMissionRequestType

        invitee : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/invite/{encode_path_param(type)}/{encode_path_param(invitee)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    async def add_mission_content(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        hashes: typing.Optional[typing.Sequence[str]] = OMIT,
        uids: typing.Optional[typing.Sequence[str]] = OMIT,
        paths: typing.Optional[typing.Dict[str, typing.Sequence[MissionContent]]] = OMIT,
        after: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        hashes : typing.Optional[typing.Sequence[str]]

        uids : typing.Optional[typing.Sequence[str]]

        paths : typing.Optional[typing.Dict[str, typing.Sequence[MissionContent]]]

        after : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/contents",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "hashes": hashes,
                "uids": uids,
                "paths": convert_and_respect_annotation_metadata(
                    object_=paths, annotation=typing.Dict[str, typing.Sequence[MissionContent]], direction="write"
                ),
                "after": after,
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
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def remove_mission_content(
        self,
        name: str,
        *,
        hash: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        hash : typing.Optional[str]

        uid : typing.Optional[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/contents",
            method="DELETE",
            params={
                "hash": hash,
                "uid": uid,
                "creatorUid": creator_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def add_mission_package(
        self, name: str, *, creator_uid: str, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListMissionChange]:
        """
        Parameters
        ----------
        name : str

        creator_uid : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListMissionChange]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/contents/missionpackage",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionChange,
                    parse_obj_as(
                        type_=ApiResponseListMissionChange,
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

    async def add_content_keyword(
        self,
        name: str,
        hash: str,
        *,
        request: typing.Sequence[str],
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        hash : str

        request : typing.Sequence[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/content/{encode_path_param(hash)}/keywords",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json=request,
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

    async def clear_content_keywords(
        self,
        name: str,
        hash: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        hash : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/content/{encode_path_param(hash)}/keywords",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    async def get_subscription_for_user(
        self,
        mission_name: str,
        *,
        uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseMissionSubscription]:
        """
        Parameters
        ----------
        mission_name : str

        uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMissionSubscription]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/subscription",
            method="GET",
            params={
                "uid": uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionSubscription,
                    parse_obj_as(
                        type_=ApiResponseMissionSubscription,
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

    async def set_subscription_role(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        request: typing.Sequence[MissionSubscription],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        request : typing.Sequence[MissionSubscription]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/subscription",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[MissionSubscription], direction="write"
            ),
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

    async def create_mission_subscription(
        self,
        mission_name: str,
        *,
        uid: typing.Optional[str] = None,
        topic: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseMissionSubscription]:
        """
        Parameters
        ----------
        mission_name : str

        uid : typing.Optional[str]

        topic : typing.Optional[str]

        password : typing.Optional[str]

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMissionSubscription]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/subscription",
            method="PUT",
            params={
                "uid": uid,
                "topic": topic,
                "password": password,
                "secago": secago,
                "start": serialize_datetime(start) if start is not None else None,
                "end": serialize_datetime(end) if end is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionSubscription,
                    parse_obj_as(
                        type_=ApiResponseMissionSubscription,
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

    async def delete_mission_subscription(
        self,
        mission_name: str,
        *,
        uid: typing.Optional[str] = None,
        topic: typing.Optional[str] = None,
        disconnect_only: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        uid : typing.Optional[str]

        topic : typing.Optional[str]

        disconnect_only : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/subscription",
            method="DELETE",
            params={
                "uid": uid,
                "topic": topic,
                "disconnectOnly": disconnect_only,
            },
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

    async def get_mission_role_from_token(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseMissionRole]:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMissionRole]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/role",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionRole,
                    parse_obj_as(
                        type_=ApiResponseMissionRole,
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

    async def set_mission_role(
        self,
        mission_name: str,
        *,
        client_uid: typing.Optional[str] = None,
        username: typing.Optional[str] = None,
        role: typing.Optional[SetMissionRoleRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        client_uid : typing.Optional[str]

        username : typing.Optional[str]

        role : typing.Optional[SetMissionRoleRequestRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/role",
            method="PUT",
            params={
                "clientUid": client_uid,
                "username": username,
                "role": role,
            },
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

    async def create_map_layer(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        map_layer_creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        map_layer_creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/maplayers",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "minZoom": min_zoom,
                "maxZoom": max_zoom,
                "north": north,
                "south": south,
                "east": east,
                "west": west,
                "uid": uid,
                "creatorUid": creator_uid,
                "name": name,
                "description": description,
                "type": type,
                "url": url,
                "tileType": tile_type,
                "serverParts": server_parts,
                "backgroundColor": background_color,
                "tileUpdate": tile_update,
                "additionalParameters": additional_parameters,
                "coordinateSystem": coordinate_system,
                "version": version,
                "layers": layers,
                "path": path,
                "after": after,
                "opacity": opacity,
                "createTime": create_time,
                "modifiedTime": modified_time,
                "defaultLayer": default_layer,
                "enabled": enabled,
                "ignoreErrors": ignore_errors,
                "invertYCoordinate": invert_y_coordinate,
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
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    async def update_map_layer(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        map_layer_creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        map_layer_creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/maplayers",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "minZoom": min_zoom,
                "maxZoom": max_zoom,
                "north": north,
                "south": south,
                "east": east,
                "west": west,
                "uid": uid,
                "creatorUid": creator_uid,
                "name": name,
                "description": description,
                "type": type,
                "url": url,
                "tileType": tile_type,
                "serverParts": server_parts,
                "backgroundColor": background_color,
                "tileUpdate": tile_update,
                "additionalParameters": additional_parameters,
                "coordinateSystem": coordinate_system,
                "version": version,
                "layers": layers,
                "path": path,
                "after": after,
                "opacity": opacity,
                "createTime": create_time,
                "modifiedTime": modified_time,
                "defaultLayer": default_layer,
                "enabled": enabled,
                "ignoreErrors": ignore_errors,
                "invertYCoordinate": invert_y_coordinate,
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
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    async def get_mission_layers(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListMissionLayer]:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListMissionLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/layers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionLayer,
                    parse_obj_as(
                        type_=ApiResponseListMissionLayer,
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

    async def create_mission_layer(
        self,
        mission_name: str,
        *,
        name: str,
        type: CreateMissionLayerRequestType,
        creator_uid: str,
        uid: typing.Optional[str] = None,
        parent_uid: typing.Optional[str] = None,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseMissionLayer]:
        """
        Parameters
        ----------
        mission_name : str

        name : str

        type : CreateMissionLayerRequestType

        creator_uid : str

        uid : typing.Optional[str]

        parent_uid : typing.Optional[str]

        after_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMissionLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/layers",
            method="PUT",
            params={
                "name": name,
                "type": type,
                "uid": uid,
                "parentUid": parent_uid,
                "afterUid": after_uid,
                "creatorUid": creator_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionLayer,
                    parse_obj_as(
                        type_=ApiResponseMissionLayer,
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

    async def delete_mission_layer(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        uid : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/layers",
            method="DELETE",
            params={
                "uid": uid,
                "creatorUid": creator_uid,
            },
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

    async def set_layer_name(
        self,
        mission_name: str,
        layer_uid: str,
        *,
        name: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        layer_uid : str

        name : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/layers/{encode_path_param(layer_uid)}/name",
            method="PUT",
            params={
                "name": name,
                "creatorUid": creator_uid,
            },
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

    async def set_layer_parent(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        layer_uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        parent_uid: typing.Optional[str] = None,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        layer_uid : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        parent_uid : typing.Optional[str]

        after_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/layers/parent",
            method="PUT",
            params={
                "layerUid": layer_uid,
                "parentUid": parent_uid,
                "afterUid": after_uid,
                "creatorUid": creator_uid,
            },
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

    async def copy_mission(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        copy_name: str,
        copy_path: typing.Optional[str] = None,
        default_role: typing.Optional[CopyMissionRequestDefaultRole] = None,
        password: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        copy_name : str

        copy_path : typing.Optional[str]

        default_role : typing.Optional[CopyMissionRequestDefaultRole]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/copy",
            method="PUT",
            params={
                "creatorUid": creator_uid,
                "copyName": copy_name,
                "copyPath": copy_path,
                "defaultRole": default_role,
                "password": password,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def set_parent(
        self, child_name: str, parent_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        child_name : str

        parent_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(child_name)}/parent/{encode_path_param(parent_name)}",
            method="PUT",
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

    async def post_log_entry(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        creator_uid: typing.Optional[str] = OMIT,
        entry_uid: typing.Optional[str] = OMIT,
        mission_names: typing.Optional[typing.Sequence[str]] = OMIT,
        servertime: typing.Optional[dt.datetime] = OMIT,
        dtg: typing.Optional[dt.datetime] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        content_hashes: typing.Optional[typing.Sequence[str]] = OMIT,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseLogEntry]:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        content : typing.Optional[str]

        creator_uid : typing.Optional[str]

        entry_uid : typing.Optional[str]

        mission_names : typing.Optional[typing.Sequence[str]]

        servertime : typing.Optional[dt.datetime]

        dtg : typing.Optional[dt.datetime]

        created : typing.Optional[dt.datetime]

        content_hashes : typing.Optional[typing.Sequence[str]]

        keywords : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseLogEntry]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/missions/logs/entries",
            method="POST",
            json={
                "id": id,
                "content": content,
                "creatorUid": creator_uid,
                "entryUid": entry_uid,
                "missionNames": mission_names,
                "servertime": servertime,
                "dtg": dtg,
                "created": created,
                "contentHashes": content_hashes,
                "keywords": keywords,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseLogEntry,
                    parse_obj_as(
                        type_=ApiResponseLogEntry,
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

    async def update_log_entry(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        creator_uid: typing.Optional[str] = OMIT,
        entry_uid: typing.Optional[str] = OMIT,
        mission_names: typing.Optional[typing.Sequence[str]] = OMIT,
        servertime: typing.Optional[dt.datetime] = OMIT,
        dtg: typing.Optional[dt.datetime] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        content_hashes: typing.Optional[typing.Sequence[str]] = OMIT,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseLogEntry]:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        content : typing.Optional[str]

        creator_uid : typing.Optional[str]

        entry_uid : typing.Optional[str]

        mission_names : typing.Optional[typing.Sequence[str]]

        servertime : typing.Optional[dt.datetime]

        dtg : typing.Optional[dt.datetime]

        created : typing.Optional[dt.datetime]

        content_hashes : typing.Optional[typing.Sequence[str]]

        keywords : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseLogEntry]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/missions/logs/entries",
            method="PUT",
            json={
                "id": id,
                "content": content,
                "creatorUid": creator_uid,
                "entryUid": entry_uid,
                "missionNames": mission_names,
                "servertime": servertime,
                "dtg": dtg,
                "created": created,
                "contentHashes": content_hashes,
                "keywords": keywords,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseLogEntry,
                    parse_obj_as(
                        type_=ApiResponseLogEntry,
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

    async def set_layer_position(
        self,
        mission_name: str,
        layer_uid: str,
        *,
        creator_uid: str,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        layer_uid : str

        creator_uid : str

        after_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_name)}/layers/{encode_path_param(layer_uid)}/position",
            method="PUT",
            params={
                "afterUid": after_uid,
                "creatorUid": creator_uid,
            },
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

    async def get_subscription_for_user_by_guid(
        self,
        mission_guid: str,
        *,
        uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseMissionSubscription]:
        """
        Parameters
        ----------
        mission_guid : str

        uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMissionSubscription]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/subscription",
            method="GET",
            params={
                "uid": uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionSubscription,
                    parse_obj_as(
                        type_=ApiResponseMissionSubscription,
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

    async def set_subscription_role_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        request: typing.Sequence[MissionSubscription],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : str

        request : typing.Sequence[MissionSubscription]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/subscription",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[MissionSubscription], direction="write"
            ),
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

    async def create_mission_subscription_by_guid(
        self,
        mission_guid: str,
        *,
        uid: typing.Optional[str] = None,
        topic: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseMissionSubscription]:
        """
        Parameters
        ----------
        mission_guid : str

        uid : typing.Optional[str]

        topic : typing.Optional[str]

        password : typing.Optional[str]

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMissionSubscription]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/subscription",
            method="PUT",
            params={
                "uid": uid,
                "topic": topic,
                "password": password,
                "secago": secago,
                "start": serialize_datetime(start) if start is not None else None,
                "end": serialize_datetime(end) if end is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionSubscription,
                    parse_obj_as(
                        type_=ApiResponseMissionSubscription,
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

    async def delete_mission_subscription_by_guid(
        self,
        mission_guid: str,
        *,
        uid: typing.Optional[str] = None,
        topic: typing.Optional[str] = None,
        disconnect_only: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        uid : typing.Optional[str]

        topic : typing.Optional[str]

        disconnect_only : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/subscription",
            method="DELETE",
            params={
                "uid": uid,
                "topic": topic,
                "disconnectOnly": disconnect_only,
            },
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

    async def get_mission_role_from_token_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseMissionRole]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMissionRole]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/role",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionRole,
                    parse_obj_as(
                        type_=ApiResponseMissionRole,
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

    async def set_mission_role_by_guid(
        self,
        mission_guid: str,
        *,
        client_uid: typing.Optional[str] = None,
        username: typing.Optional[str] = None,
        role: typing.Optional[SetMissionRoleByGuidRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        client_uid : typing.Optional[str]

        username : typing.Optional[str]

        role : typing.Optional[SetMissionRoleByGuidRequestRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/role",
            method="PUT",
            params={
                "clientUid": client_uid,
                "username": username,
                "role": role,
            },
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

    async def create_map_layer_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        map_layer_creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : str

        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        map_layer_creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/maplayers",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "minZoom": min_zoom,
                "maxZoom": max_zoom,
                "north": north,
                "south": south,
                "east": east,
                "west": west,
                "uid": uid,
                "creatorUid": creator_uid,
                "name": name,
                "description": description,
                "type": type,
                "url": url,
                "tileType": tile_type,
                "serverParts": server_parts,
                "backgroundColor": background_color,
                "tileUpdate": tile_update,
                "additionalParameters": additional_parameters,
                "coordinateSystem": coordinate_system,
                "version": version,
                "layers": layers,
                "path": path,
                "after": after,
                "opacity": opacity,
                "createTime": create_time,
                "modifiedTime": modified_time,
                "defaultLayer": default_layer,
                "enabled": enabled,
                "ignoreErrors": ignore_errors,
                "invertYCoordinate": invert_y_coordinate,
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
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    async def update_map_layer_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        map_layer_creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : str

        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        map_layer_creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/maplayers",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "minZoom": min_zoom,
                "maxZoom": max_zoom,
                "north": north,
                "south": south,
                "east": east,
                "west": west,
                "uid": uid,
                "creatorUid": creator_uid,
                "name": name,
                "description": description,
                "type": type,
                "url": url,
                "tileType": tile_type,
                "serverParts": server_parts,
                "backgroundColor": background_color,
                "tileUpdate": tile_update,
                "additionalParameters": additional_parameters,
                "coordinateSystem": coordinate_system,
                "version": version,
                "layers": layers,
                "path": path,
                "after": after,
                "opacity": opacity,
                "createTime": create_time,
                "modifiedTime": modified_time,
                "defaultLayer": default_layer,
                "enabled": enabled,
                "ignoreErrors": ignore_errors,
                "invertYCoordinate": invert_y_coordinate,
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
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    async def get_mission_layers_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListMissionLayer]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListMissionLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionLayer,
                    parse_obj_as(
                        type_=ApiResponseListMissionLayer,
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

    async def create_mission_layer_by_guid(
        self,
        mission_guid: str,
        *,
        name: str,
        type: CreateMissionLayerByGuidRequestType,
        creator_uid: str,
        uid: typing.Optional[str] = None,
        parent_uid: typing.Optional[str] = None,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseMissionLayer]:
        """
        Parameters
        ----------
        mission_guid : str

        name : str

        type : CreateMissionLayerByGuidRequestType

        creator_uid : str

        uid : typing.Optional[str]

        parent_uid : typing.Optional[str]

        after_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMissionLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers",
            method="PUT",
            params={
                "name": name,
                "type": type,
                "uid": uid,
                "parentUid": parent_uid,
                "afterUid": after_uid,
                "creatorUid": creator_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionLayer,
                    parse_obj_as(
                        type_=ApiResponseMissionLayer,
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

    async def delete_mission_layer_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : str

        uid : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers",
            method="DELETE",
            params={
                "uid": uid,
                "creatorUid": creator_uid,
            },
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

    async def set_layer_position_by_guid(
        self,
        mission_guid: str,
        layer_uid: str,
        *,
        creator_uid: str,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        layer_uid : str

        creator_uid : str

        after_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers/{encode_path_param(layer_uid)}/position",
            method="PUT",
            params={
                "afterUid": after_uid,
                "creatorUid": creator_uid,
            },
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

    async def set_layer_name_by_guid(
        self,
        mission_guid: str,
        layer_uid: str,
        *,
        name: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        layer_uid : str

        name : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers/{encode_path_param(layer_uid)}/name",
            method="PUT",
            params={
                "name": name,
                "creatorUid": creator_uid,
            },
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

    async def set_layer_parent_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        layer_uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        parent_uid: typing.Optional[str] = None,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : str

        layer_uid : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        parent_uid : typing.Optional[str]

        after_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers/parent",
            method="PUT",
            params={
                "layerUid": layer_uid,
                "parentUid": parent_uid,
                "afterUid": after_uid,
                "creatorUid": creator_uid,
            },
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

    async def invite_to_mission_by_guid(
        self,
        mission_guid: str,
        type: InviteToMissionByGuidRequestType,
        invitee: str,
        *,
        creator_uid: str,
        role: typing.Optional[InviteToMissionByGuidRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        type : InviteToMissionByGuidRequestType

        invitee : str

        creator_uid : str

        role : typing.Optional[InviteToMissionByGuidRequestRole]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/invite/{encode_path_param(type)}/{encode_path_param(invitee)}",
            method="PUT",
            params={
                "creatorUid": creator_uid,
                "role": role,
            },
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

    async def uninvite_from_mission_by_guid(
        self,
        mission_guid: str,
        type: UninviteFromMissionByGuidRequestType,
        invitee: str,
        *,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        type : UninviteFromMissionByGuidRequestType

        invitee : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/invite/{encode_path_param(type)}/{encode_path_param(invitee)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    async def set_expiration_by_guid(
        self,
        guid: str,
        *,
        expiration: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        guid : str

        expiration : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/expiration",
            method="PUT",
            params={
                "expiration": expiration,
            },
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

    async def set_password_by_guid(
        self,
        guid: str,
        *,
        password: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        guid : str

        password : typing.Optional[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/password",
            method="PUT",
            params={
                "password": password,
                "creatorUid": creator_uid,
            },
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

    async def remove_password_by_guid(
        self,
        guid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        guid : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/password",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    async def add_mission_content_by_guid(
        self,
        guid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        hashes: typing.Optional[typing.Sequence[str]] = OMIT,
        uids: typing.Optional[typing.Sequence[str]] = OMIT,
        paths: typing.Optional[typing.Dict[str, typing.Sequence[MissionContent]]] = OMIT,
        after: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        guid : str

        creator_uid : typing.Optional[str]

        hashes : typing.Optional[typing.Sequence[str]]

        uids : typing.Optional[typing.Sequence[str]]

        paths : typing.Optional[typing.Dict[str, typing.Sequence[MissionContent]]]

        after : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/contents",
            method="PUT",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "hashes": hashes,
                "uids": uids,
                "paths": convert_and_respect_annotation_metadata(
                    object_=paths, annotation=typing.Dict[str, typing.Sequence[MissionContent]], direction="write"
                ),
                "after": after,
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
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def remove_mission_content_by_guid(
        self,
        guid: str,
        *,
        hash: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        guid : str

        hash : typing.Optional[str]

        uid : typing.Optional[str]

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/contents",
            method="DELETE",
            params={
                "hash": hash,
                "uid": uid,
                "creatorUid": creator_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def set_parent_by_guid(
        self, child_guid: str, parent_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        child_guid : str

        parent_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(child_guid)}/parent/guid/{encode_path_param(parent_guid)}",
            method="PUT",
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

    async def set_external_mission_data(
        self,
        name_: str,
        *,
        creator_uid: str,
        name: typing.Optional[str] = OMIT,
        tool: typing.Optional[str] = OMIT,
        url_data: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        uid: typing.Optional[str] = OMIT,
        url_view: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseExternalMissionData]:
        """
        Parameters
        ----------
        name_ : str

        creator_uid : str

        name : typing.Optional[str]

        tool : typing.Optional[str]

        url_data : typing.Optional[str]

        notes : typing.Optional[str]

        uid : typing.Optional[str]

        url_view : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseExternalMissionData]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name_)}/externaldata",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "name": name,
                "tool": tool,
                "urlData": url_data,
                "notes": notes,
                "uid": uid,
                "urlView": url_view,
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
                    ApiResponseExternalMissionData,
                    parse_obj_as(
                        type_=ApiResponseExternalMissionData,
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

    async def notify_external_data_changed(
        self,
        name: str,
        id: str,
        *,
        creator_uid: str,
        notes: str,
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        id : str

        creator_uid : str

        notes : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/externaldata/{encode_path_param(id)}/change",
            method="POST",
            params={
                "creatorUid": creator_uid,
                "notes": notes,
            },
            json=request,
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

    async def send_mission_archive(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/send",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def send_mission_invites(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/invite",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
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

    async def add_feed(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        data_feed_uid: str,
        filter_polygon: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter_cot_types: typing.Optional[str] = None,
        filter_callsign: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        creator_uid : str

        data_feed_uid : str

        filter_polygon : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        filter_cot_types : typing.Optional[str]

        filter_callsign : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/feed",
            method="POST",
            params={
                "creatorUid": creator_uid,
                "dataFeedUid": data_feed_uid,
                "filterPolygon": filter_polygon,
                "filterCotTypes": filter_cot_types,
                "filterCallsign": filter_callsign,
            },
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

    async def add_feed_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        data_feed_uid: str,
        filter_polygon: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter_cot_types: typing.Optional[str] = None,
        filter_callsign: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : str

        data_feed_uid : str

        filter_polygon : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        filter_cot_types : typing.Optional[str]

        filter_callsign : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_guid)}/feed",
            method="POST",
            params={
                "creatorUid": creator_uid,
                "dataFeedUid": data_feed_uid,
                "filterPolygon": filter_polygon,
                "filterCotTypes": filter_cot_types,
                "filterCallsign": filter_callsign,
            },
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

    async def send_mission_invites_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/invite",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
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

    async def set_external_mission_data_by_guid(
        self,
        guid: str,
        *,
        creator_uid: str,
        name: typing.Optional[str] = OMIT,
        tool: typing.Optional[str] = OMIT,
        url_data: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        uid: typing.Optional[str] = OMIT,
        url_view: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseExternalMissionData]:
        """
        Parameters
        ----------
        guid : str

        creator_uid : str

        name : typing.Optional[str]

        tool : typing.Optional[str]

        url_data : typing.Optional[str]

        notes : typing.Optional[str]

        uid : typing.Optional[str]

        url_view : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseExternalMissionData]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/externaldata",
            method="POST",
            params={
                "creatorUid": creator_uid,
            },
            json={
                "name": name,
                "tool": tool,
                "urlData": url_data,
                "notes": notes,
                "uid": uid,
                "urlView": url_view,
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
                    ApiResponseExternalMissionData,
                    parse_obj_as(
                        type_=ApiResponseExternalMissionData,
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

    async def notify_external_data_changed_by_guid(
        self,
        guid: str,
        id: str,
        *,
        creator_uid: str,
        notes: str,
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        guid : str

        id : str

        creator_uid : str

        notes : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/externaldata/{encode_path_param(id)}/change",
            method="POST",
            params={
                "creatorUid": creator_uid,
                "notes": notes,
            },
            json=request,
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

    async def send_mission_archive_by_guid(
        self, guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/send",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def search_sync(
        self,
        *,
        box: typing.Optional[str] = None,
        circle: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        min_altitude: typing.Optional[float] = None,
        max_altitude: typing.Optional[float] = None,
        filename: typing.Optional[str] = None,
        keyword: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        mimetype: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        hash: typing.Optional[str] = None,
        mission: typing.Optional[str] = None,
        tool: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseNavigableSetResource]:
        """
        Parameters
        ----------
        box : typing.Optional[str]

        circle : typing.Optional[str]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        min_altitude : typing.Optional[float]

        max_altitude : typing.Optional[float]

        filename : typing.Optional[str]

        keyword : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        mimetype : typing.Optional[str]

        name : typing.Optional[str]

        uid : typing.Optional[str]

        hash : typing.Optional[str]

        mission : typing.Optional[str]

        tool : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseNavigableSetResource]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/sync/search",
            method="GET",
            params={
                "box": box,
                "circle": circle,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
                "minAltitude": min_altitude,
                "maxAltitude": max_altitude,
                "filename": filename,
                "keyword": keyword,
                "mimetype": mimetype,
                "name": name,
                "uid": uid,
                "hash": hash,
                "mission": mission,
                "tool": tool,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseNavigableSetResource,
                    parse_obj_as(
                        type_=ApiResponseNavigableSetResource,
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

    async def get_resource(
        self, hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListResource]:
        """
        Parameters
        ----------
        hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListResource]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/resources/{encode_path_param(hash)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListResource,
                    parse_obj_as(
                        type_=ApiResponseListResource,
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

    async def get_paged_missions(
        self,
        *,
        password_protected: typing.Optional[bool] = None,
        default_role: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        pagesize: typing.Optional[int] = None,
        tool: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        name_filter: typing.Optional[str] = None,
        uid_filter: typing.Optional[str] = None,
        ascending: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseListMission]:
        """
        Parameters
        ----------
        password_protected : typing.Optional[bool]

        default_role : typing.Optional[bool]

        page : typing.Optional[int]

        pagesize : typing.Optional[int]

        tool : typing.Optional[str]

        sort : typing.Optional[str]

        name_filter : typing.Optional[str]

        uid_filter : typing.Optional[str]

        ascending : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/pagedmissions",
            method="GET",
            params={
                "passwordProtected": password_protected,
                "defaultRole": default_role,
                "page": page,
                "pagesize": pagesize,
                "tool": tool,
                "sort": sort,
                "nameFilter": name_filter,
                "uidFilter": uid_filter,
                "ascending": ascending,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMission,
                    parse_obj_as(
                        type_=ApiResponseListMission,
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

    async def get_all_missions(
        self,
        *,
        password_protected: typing.Optional[bool] = None,
        default_role: typing.Optional[bool] = None,
        tool: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseListMission]:
        """
        Parameters
        ----------
        password_protected : typing.Optional[bool]

        default_role : typing.Optional[bool]

        tool : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/missions",
            method="GET",
            params={
                "passwordProtected": password_protected,
                "defaultRole": default_role,
                "tool": tool,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMission,
                    parse_obj_as(
                        type_=ApiResponseListMission,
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

    async def delete_mission_by_guid(
        self,
        *,
        guid: str,
        creator_uid: typing.Optional[str] = None,
        deep_delete: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        guid : str

        creator_uid : typing.Optional[str]

        deep_delete : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/missions",
            method="DELETE",
            params={
                "guid": guid,
                "creatorUid": creator_uid,
                "deepDelete": deep_delete,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def get_parent(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseMission]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/parent",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMission,
                    parse_obj_as(
                        type_=ApiResponseMission,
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

    async def get_kml(
        self,
        name: str,
        *,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        name : str

        download : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/kml",
            method="GET",
            params={
                "download": download,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    async def get_latest_mission_cot_events(
        self, name: str, *, path: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        name : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/cot",
            method="GET",
            params={
                "path": path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    async def get_mission_contacts(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[RemoteSubscription]]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[RemoteSubscription]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/contacts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RemoteSubscription],
                    parse_obj_as(
                        type_=typing.List[RemoteSubscription],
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

    async def get_children(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/children",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def get_mission_changes(
        self,
        name: str,
        *,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        squashed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMissionChange]:
        """
        Parameters
        ----------
        name : str

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        squashed : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMissionChange]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/changes",
            method="GET",
            params={
                "secago": secago,
                "start": serialize_datetime(start) if start is not None else None,
                "end": serialize_datetime(end) if end is not None else None,
                "squashed": squashed,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMissionChange,
                    parse_obj_as(
                        type_=ApiResponseSetMissionChange,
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

    async def get_mission_archive1(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/archive",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    async def get_read_only_access_token(
        self,
        mission_name: str,
        *,
        password: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        mission_name : str

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/token",
            method="GET",
            params={
                "password": password,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    async def get_mission_subscriptions(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/subscriptions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListString,
                    parse_obj_as(
                        type_=ApiResponseListString,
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

    async def get_mission_subscription_roles(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListMissionSubscription]:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListMissionSubscription]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/subscriptions/roles",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionSubscription,
                    parse_obj_as(
                        type_=ApiResponseListMissionSubscription,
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

    async def get_log_entry(
        self,
        mission_name: str,
        *,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseListLogEntry]:
        """
        Parameters
        ----------
        mission_name : str

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListLogEntry]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/log",
            method="GET",
            params={
                "secago": secago,
                "start": serialize_datetime(start) if start is not None else None,
                "end": serialize_datetime(end) if end is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListLogEntry,
                    parse_obj_as(
                        type_=ApiResponseListLogEntry,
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

    async def get_mission_layer(
        self, mission_name: str, layer_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseMissionLayer]:
        """
        Parameters
        ----------
        mission_name : str

        layer_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMissionLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/layers/{encode_path_param(layer_uid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionLayer,
                    parse_obj_as(
                        type_=ApiResponseMissionLayer,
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

    async def get_mission_invitations(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListMissionInvitation]:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListMissionInvitation]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/invitations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionInvitation,
                    parse_obj_as(
                        type_=ApiResponseListMissionInvitation,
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

    async def get_one_log_entry(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListLogEntry]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListLogEntry]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/logs/entries/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListLogEntry,
                    parse_obj_as(
                        type_=ApiResponseListLogEntry,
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

    async def delete_log_entry(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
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
            f"Marti/api/missions/logs/entries/{encode_path_param(id)}",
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

    async def get_all_mission_invitations_with_passwords(
        self, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseSetMissionInvitation]:
        """
        Parameters
        ----------
        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMissionInvitation]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/missions/invitations",
            method="GET",
            params={
                "clientUid": client_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMissionInvitation,
                    parse_obj_as(
                        type_=ApiResponseSetMissionInvitation,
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

    async def get_mission_subscriptions_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/subscriptions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListString,
                    parse_obj_as(
                        type_=ApiResponseListString,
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

    async def get_mission_subscription_roles_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListMissionSubscription]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListMissionSubscription]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/subscriptions/roles",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionSubscription,
                    parse_obj_as(
                        type_=ApiResponseListMissionSubscription,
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

    async def get_mission_layer_by_guid(
        self, mission_guid: str, layer_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseMissionLayer]:
        """
        Parameters
        ----------
        mission_guid : str

        layer_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMissionLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/layers/{encode_path_param(layer_uid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMissionLayer,
                    parse_obj_as(
                        type_=ApiResponseMissionLayer,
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

    async def get_kml_by_guid(
        self,
        mission_guid: str,
        *,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        mission_guid : str

        download : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/kml",
            method="GET",
            params={
                "download": download,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    async def get_mission_invitations_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListMissionInvitation]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListMissionInvitation]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/invitations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListMissionInvitation,
                    parse_obj_as(
                        type_=ApiResponseListMissionInvitation,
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

    async def get_latest_mission_cot_events_by_guid(
        self,
        mission_guid: str,
        *,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        mission_guid : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/cot",
            method="GET",
            params={
                "path": path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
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

    async def get_mission_contacts_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[RemoteSubscription]]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[RemoteSubscription]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(mission_guid)}/contacts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[RemoteSubscription],
                    parse_obj_as(
                        type_=typing.List[RemoteSubscription],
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

    async def get_mission_by_guid(
        self,
        guid: str,
        *,
        password: typing.Optional[str] = None,
        changes: typing.Optional[bool] = None,
        logs: typing.Optional[bool] = None,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        guid : str

        password : typing.Optional[str]

        changes : typing.Optional[bool]

        logs : typing.Optional[bool]

        secago : typing.Optional[int]

        start : typing.Optional[dt.datetime]

        end : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}",
            method="GET",
            params={
                "password": password,
                "changes": changes,
                "logs": logs,
                "secago": secago,
                "start": serialize_datetime(start) if start is not None else None,
                "end": serialize_datetime(end) if end is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def get_children_by_guid(
        self, guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/children",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def get_all_mission_subscriptions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListEntryStringString]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListEntryStringString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/missions/all/subscriptions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListEntryStringString,
                    parse_obj_as(
                        type_=ApiResponseListEntryStringString,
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

    async def get_all_mission_subscriptions_with_guid(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListEntryEntryStringStringString]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListEntryEntryStringStringString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/missions/all/subscriptions/guid",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListEntryEntryStringStringString,
                    parse_obj_as(
                        type_=ApiResponseListEntryEntryStringStringString,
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

    async def get_all_log_entries(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListLogEntry]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListLogEntry]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/missions/all/logs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListLogEntry,
                    parse_obj_as(
                        type_=ApiResponseListLogEntry,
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

    async def get_all_mission_invitations(
        self, *, client_uid: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseSetString]:
        """
        Parameters
        ----------
        client_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/missions/all/invitations",
            method="GET",
            params={
                "clientUid": client_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetString,
                    parse_obj_as(
                        type_=ApiResponseSetString,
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

    async def count_all_missions(
        self,
        *,
        password_protected: typing.Optional[bool] = None,
        default_role: typing.Optional[bool] = None,
        tool: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseInteger]:
        """
        Parameters
        ----------
        password_protected : typing.Optional[bool]

        default_role : typing.Optional[bool]

        tool : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseInteger]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/missioncount",
            method="GET",
            params={
                "passwordProtected": password_protected,
                "defaultRole": default_role,
                "tool": tool,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseInteger,
                    parse_obj_as(
                        type_=ApiResponseInteger,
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

    async def delete_external_mission_data(
        self,
        name: str,
        id: str,
        *,
        notes: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str

        id : str

        notes : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/externaldata/{encode_path_param(id)}",
            method="DELETE",
            params={
                "notes": notes,
                "creatorUid": creator_uid,
            },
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

    async def remove_keyword(
        self,
        name: str,
        keyword: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseSetMission]:
        """
        Parameters
        ----------
        name : str

        keyword : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSetMission]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(name)}/keywords/{encode_path_param(keyword)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSetMission,
                    parse_obj_as(
                        type_=ApiResponseSetMission,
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

    async def delete_map_layer(
        self, mission_name: str, uid: str, *, creator_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        uid : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/maplayers/{encode_path_param(uid)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    async def remove_feed(
        self, mission_name: str, uid: str, *, creator_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_name : str

        uid : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_name)}/feed/{encode_path_param(uid)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    async def delete_map_layer_by_guid(
        self, mission_guid: str, uid: str, *, creator_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        mission_guid : str

        uid : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(mission_guid)}/maplayers/{encode_path_param(uid)}",
            method="DELETE",
            params={
                "creatorUid": creator_uid,
            },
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

    async def clear_parent(
        self, child_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        child_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/{encode_path_param(child_name)}/parent",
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

    async def delete_external_mission_data_by_guid(
        self,
        guid: str,
        id: str,
        *,
        notes: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        guid : str

        id : str

        notes : str

        creator_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(guid)}/externaldata/{encode_path_param(id)}",
            method="DELETE",
            params={
                "notes": notes,
                "creatorUid": creator_uid,
            },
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

    async def clear_parent_by_guid(
        self, child_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        child_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/missions/guid/{encode_path_param(child_guid)}/parent",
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
