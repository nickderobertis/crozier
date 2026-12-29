

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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
from .raw_client import AsyncRawMissionApiClient, RawMissionApiClient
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


OMIT = typing.cast(typing.Any, ...)


class MissionApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMissionApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMissionApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMissionApiClient
        """
        return self._raw_client

    def set_expiration1(
        self,
        name: str,
        *,
        expiration: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str

        expiration : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_expiration1(
            name="name",
        )
        """
        _response = self._raw_client.set_expiration1(name, expiration=expiration, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission(
            name="name",
        )
        """
        _response = self._raw_client.get_mission(
            name,
            password=password,
            changes=changes,
            logs=logs,
            secago=secago,
            start=start,
            end=end,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.create_mission_allow_dupe(
            name="name",
            request="string",
        )
        """
        _response = self._raw_client.create_mission_allow_dupe(
            name,
            request=request,
            creator_uid=creator_uid,
            group=group,
            description=description,
            chat_room=chat_room,
            base_layer=base_layer,
            bbox=bbox,
            bounding_polygon=bounding_polygon,
            path=path,
            classification=classification,
            tool=tool,
            password=password,
            default_role=default_role,
            expiration=expiration,
            invite_only=invite_only,
            allow_dupe=allow_dupe,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.create_mission(
            name="name",
            request="string",
        )
        """
        _response = self._raw_client.create_mission(
            name,
            request=request,
            creator_uid=creator_uid,
            group=group,
            description=description,
            chat_room=chat_room,
            base_layer=base_layer,
            bbox=bbox,
            bounding_polygon=bounding_polygon,
            path=path,
            classification=classification,
            tool=tool,
            password=password,
            default_role=default_role,
            expiration=expiration,
            invite_only=invite_only,
            allow_group_change=allow_group_change,
            request_options=request_options,
        )
        return _response.data

    def delete_mission(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        deep_delete: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.delete_mission(
            name="name",
        )
        """
        _response = self._raw_client.delete_mission(
            name, creator_uid=creator_uid, deep_delete=deep_delete, request_options=request_options
        )
        return _response.data

    def add_uid_keyword(
        self,
        name: str,
        uid: str,
        *,
        request: typing.Sequence[str],
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.add_uid_keyword(
            name="name",
            uid="uid",
            request=["string"],
        )
        """
        _response = self._raw_client.add_uid_keyword(
            name, uid, request=request, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def clear_uid_keywords(
        self,
        name: str,
        uid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.clear_uid_keywords(
            name="name",
            uid="uid",
        )
        """
        _response = self._raw_client.clear_uid_keywords(
            name, uid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def set_password(
        self,
        name: str,
        *,
        password: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_password(
            name="name",
        )
        """
        _response = self._raw_client.set_password(
            name, password=password, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def remove_password(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.remove_password(
            name="name",
        )
        """
        _response = self._raw_client.remove_password(name, creator_uid=creator_uid, request_options=request_options)
        return _response.data

    def set_keywords(
        self,
        name: str,
        *,
        request: typing.Sequence[str],
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_keywords(
            name="name",
            request=["string"],
        )
        """
        _response = self._raw_client.set_keywords(
            name, request=request, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def clear_keywords(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.clear_keywords(
            name="name",
        )
        """
        _response = self._raw_client.clear_keywords(name, creator_uid=creator_uid, request_options=request_options)
        return _response.data

    def invite_to_mission(
        self,
        name: str,
        type: InviteToMissionRequestType,
        invitee: str,
        *,
        creator_uid: str,
        role: typing.Optional[InviteToMissionRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern.mission_api import InviteToMissionRequestType

        from fern import FernApi

        client = FernApi()
        client.mission_api.invite_to_mission(
            name="name",
            type=InviteToMissionRequestType.CLIENT_UID,
            invitee="invitee",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.invite_to_mission(
            name, type, invitee, creator_uid=creator_uid, role=role, request_options=request_options
        )
        return _response.data

    def uninvite_from_mission(
        self,
        name: str,
        type: UninviteFromMissionRequestType,
        invitee: str,
        *,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern.mission_api import UninviteFromMissionRequestType

        from fern import FernApi

        client = FernApi()
        client.mission_api.uninvite_from_mission(
            name="name",
            type=UninviteFromMissionRequestType.CLIENT_UID,
            invitee="invitee",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.uninvite_from_mission(
            name, type, invitee, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.add_mission_content(
            name="name",
        )
        """
        _response = self._raw_client.add_mission_content(
            name,
            creator_uid=creator_uid,
            hashes=hashes,
            uids=uids,
            paths=paths,
            after=after,
            request_options=request_options,
        )
        return _response.data

    def remove_mission_content(
        self,
        name: str,
        *,
        hash: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.remove_mission_content(
            name="name",
        )
        """
        _response = self._raw_client.remove_mission_content(
            name, hash=hash, uid=uid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def add_mission_package(
        self, name: str, *, creator_uid: str, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionChange:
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
        ApiResponseListMissionChange
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.add_mission_package(
            name="name",
            creator_uid="creatorUid",
            request="string",
        )
        """
        _response = self._raw_client.add_mission_package(
            name, creator_uid=creator_uid, request=request, request_options=request_options
        )
        return _response.data

    def add_content_keyword(
        self,
        name: str,
        hash: str,
        *,
        request: typing.Sequence[str],
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.add_content_keyword(
            name="name",
            hash="hash",
            request=["string"],
        )
        """
        _response = self._raw_client.add_content_keyword(
            name, hash, request=request, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def clear_content_keywords(
        self,
        name: str,
        hash: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.clear_content_keywords(
            name="name",
            hash="hash",
        )
        """
        _response = self._raw_client.clear_content_keywords(
            name, hash, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def get_subscription_for_user(
        self,
        mission_name: str,
        *,
        uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseMissionSubscription:
        """
        Parameters
        ----------
        mission_name : str

        uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionSubscription
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_subscription_for_user(
            mission_name="missionName",
        )
        """
        _response = self._raw_client.get_subscription_for_user(mission_name, uid=uid, request_options=request_options)
        return _response.data

    def set_subscription_role(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        request: typing.Sequence[MissionSubscription],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi, MissionSubscription

        client = FernApi()
        client.mission_api.set_subscription_role(
            mission_name="missionName",
            creator_uid="creatorUid",
            request=[MissionSubscription()],
        )
        """
        _response = self._raw_client.set_subscription_role(
            mission_name, creator_uid=creator_uid, request=request, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseMissionSubscription:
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
        ApiResponseMissionSubscription
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.create_mission_subscription(
            mission_name="missionName",
        )
        """
        _response = self._raw_client.create_mission_subscription(
            mission_name,
            uid=uid,
            topic=topic,
            password=password,
            secago=secago,
            start=start,
            end=end,
            request_options=request_options,
        )
        return _response.data

    def delete_mission_subscription(
        self,
        mission_name: str,
        *,
        uid: typing.Optional[str] = None,
        topic: typing.Optional[str] = None,
        disconnect_only: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.delete_mission_subscription(
            mission_name="missionName",
        )
        """
        _response = self._raw_client.delete_mission_subscription(
            mission_name, uid=uid, topic=topic, disconnect_only=disconnect_only, request_options=request_options
        )
        return _response.data

    def get_mission_role_from_token(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMissionRole:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionRole
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_role_from_token(
            mission_name="missionName",
        )
        """
        _response = self._raw_client.get_mission_role_from_token(mission_name, request_options=request_options)
        return _response.data

    def set_mission_role(
        self,
        mission_name: str,
        *,
        client_uid: typing.Optional[str] = None,
        username: typing.Optional[str] = None,
        role: typing.Optional[SetMissionRoleRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_mission_role(
            mission_name="missionName",
        )
        """
        _response = self._raw_client.set_mission_role(
            mission_name, client_uid=client_uid, username=username, role=role, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseMapLayer:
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
        ApiResponseMapLayer
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.create_map_layer(
            mission_name="missionName",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.create_map_layer(
            mission_name,
            creator_uid=creator_uid,
            min_zoom=min_zoom,
            max_zoom=max_zoom,
            north=north,
            south=south,
            east=east,
            west=west,
            uid=uid,
            map_layer_creator_uid=map_layer_creator_uid,
            name=name,
            description=description,
            type=type,
            url=url,
            tile_type=tile_type,
            server_parts=server_parts,
            background_color=background_color,
            tile_update=tile_update,
            additional_parameters=additional_parameters,
            coordinate_system=coordinate_system,
            version=version,
            layers=layers,
            path=path,
            after=after,
            opacity=opacity,
            create_time=create_time,
            modified_time=modified_time,
            default_layer=default_layer,
            enabled=enabled,
            ignore_errors=ignore_errors,
            invert_y_coordinate=invert_y_coordinate,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseMapLayer:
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
        ApiResponseMapLayer
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.update_map_layer(
            mission_name="missionName",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.update_map_layer(
            mission_name,
            creator_uid=creator_uid,
            min_zoom=min_zoom,
            max_zoom=max_zoom,
            north=north,
            south=south,
            east=east,
            west=west,
            uid=uid,
            map_layer_creator_uid=map_layer_creator_uid,
            name=name,
            description=description,
            type=type,
            url=url,
            tile_type=tile_type,
            server_parts=server_parts,
            background_color=background_color,
            tile_update=tile_update,
            additional_parameters=additional_parameters,
            coordinate_system=coordinate_system,
            version=version,
            layers=layers,
            path=path,
            after=after,
            opacity=opacity,
            create_time=create_time,
            modified_time=modified_time,
            default_layer=default_layer,
            enabled=enabled,
            ignore_errors=ignore_errors,
            invert_y_coordinate=invert_y_coordinate,
            request_options=request_options,
        )
        return _response.data

    def get_mission_layers(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionLayer:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMissionLayer
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_layers(
            mission_name="missionName",
        )
        """
        _response = self._raw_client.get_mission_layers(mission_name, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseMissionLayer:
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
        ApiResponseMissionLayer
            OK

        Examples
        --------
        from fern.mission_api import CreateMissionLayerRequestType

        from fern import FernApi

        client = FernApi()
        client.mission_api.create_mission_layer(
            mission_name="missionName",
            name="name",
            type=CreateMissionLayerRequestType.GROUP,
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.create_mission_layer(
            mission_name,
            name=name,
            type=type,
            creator_uid=creator_uid,
            uid=uid,
            parent_uid=parent_uid,
            after_uid=after_uid,
            request_options=request_options,
        )
        return _response.data

    def delete_mission_layer(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.delete_mission_layer(
            mission_name="missionName",
            uid=["uid"],
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.delete_mission_layer(
            mission_name, creator_uid=creator_uid, uid=uid, request_options=request_options
        )
        return _response.data

    def set_layer_name(
        self,
        mission_name: str,
        layer_uid: str,
        *,
        name: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_layer_name(
            mission_name="missionName",
            layer_uid="layerUid",
            name="name",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.set_layer_name(
            mission_name, layer_uid, name=name, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def set_layer_parent(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        layer_uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        parent_uid: typing.Optional[str] = None,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_layer_parent(
            mission_name="missionName",
            layer_uid=["layerUid"],
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.set_layer_parent(
            mission_name,
            creator_uid=creator_uid,
            layer_uid=layer_uid,
            parent_uid=parent_uid,
            after_uid=after_uid,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.copy_mission(
            mission_name="missionName",
            creator_uid="creatorUid",
            copy_name="copyName",
        )
        """
        _response = self._raw_client.copy_mission(
            mission_name,
            creator_uid=creator_uid,
            copy_name=copy_name,
            copy_path=copy_path,
            default_role=default_role,
            password=password,
            request_options=request_options,
        )
        return _response.data

    def set_parent(
        self, child_name: str, parent_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        child_name : str

        parent_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_parent(
            child_name="childName",
            parent_name="parentName",
        )
        """
        _response = self._raw_client.set_parent(child_name, parent_name, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseLogEntry:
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
        ApiResponseLogEntry
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.post_log_entry()
        """
        _response = self._raw_client.post_log_entry(
            id=id,
            content=content,
            creator_uid=creator_uid,
            entry_uid=entry_uid,
            mission_names=mission_names,
            servertime=servertime,
            dtg=dtg,
            created=created,
            content_hashes=content_hashes,
            keywords=keywords,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseLogEntry:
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
        ApiResponseLogEntry
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.update_log_entry()
        """
        _response = self._raw_client.update_log_entry(
            id=id,
            content=content,
            creator_uid=creator_uid,
            entry_uid=entry_uid,
            mission_names=mission_names,
            servertime=servertime,
            dtg=dtg,
            created=created,
            content_hashes=content_hashes,
            keywords=keywords,
            request_options=request_options,
        )
        return _response.data

    def set_layer_position(
        self,
        mission_name: str,
        layer_uid: str,
        *,
        creator_uid: str,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_layer_position(
            mission_name="missionName",
            layer_uid="layerUid",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.set_layer_position(
            mission_name, layer_uid, creator_uid=creator_uid, after_uid=after_uid, request_options=request_options
        )
        return _response.data

    def get_subscription_for_user_by_guid(
        self,
        mission_guid: str,
        *,
        uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseMissionSubscription:
        """
        Parameters
        ----------
        mission_guid : str

        uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionSubscription
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_subscription_for_user_by_guid(
            mission_guid="missionGuid",
        )
        """
        _response = self._raw_client.get_subscription_for_user_by_guid(
            mission_guid, uid=uid, request_options=request_options
        )
        return _response.data

    def set_subscription_role_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        request: typing.Sequence[MissionSubscription],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi, MissionSubscription

        client = FernApi()
        client.mission_api.set_subscription_role_by_guid(
            mission_guid="missionGuid",
            creator_uid="creatorUid",
            request=[MissionSubscription()],
        )
        """
        _response = self._raw_client.set_subscription_role_by_guid(
            mission_guid, creator_uid=creator_uid, request=request, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseMissionSubscription:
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
        ApiResponseMissionSubscription
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.create_mission_subscription_by_guid(
            mission_guid="missionGuid",
        )
        """
        _response = self._raw_client.create_mission_subscription_by_guid(
            mission_guid,
            uid=uid,
            topic=topic,
            password=password,
            secago=secago,
            start=start,
            end=end,
            request_options=request_options,
        )
        return _response.data

    def delete_mission_subscription_by_guid(
        self,
        mission_guid: str,
        *,
        uid: typing.Optional[str] = None,
        topic: typing.Optional[str] = None,
        disconnect_only: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.delete_mission_subscription_by_guid(
            mission_guid="missionGuid",
        )
        """
        _response = self._raw_client.delete_mission_subscription_by_guid(
            mission_guid, uid=uid, topic=topic, disconnect_only=disconnect_only, request_options=request_options
        )
        return _response.data

    def get_mission_role_from_token_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMissionRole:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionRole
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_role_from_token_by_guid(
            mission_guid="missionGuid",
        )
        """
        _response = self._raw_client.get_mission_role_from_token_by_guid(mission_guid, request_options=request_options)
        return _response.data

    def set_mission_role_by_guid(
        self,
        mission_guid: str,
        *,
        client_uid: typing.Optional[str] = None,
        username: typing.Optional[str] = None,
        role: typing.Optional[SetMissionRoleByGuidRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_mission_role_by_guid(
            mission_guid="missionGuid",
        )
        """
        _response = self._raw_client.set_mission_role_by_guid(
            mission_guid, client_uid=client_uid, username=username, role=role, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseMapLayer:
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
        ApiResponseMapLayer
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.create_map_layer_by_guid(
            mission_guid="missionGuid",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.create_map_layer_by_guid(
            mission_guid,
            creator_uid=creator_uid,
            min_zoom=min_zoom,
            max_zoom=max_zoom,
            north=north,
            south=south,
            east=east,
            west=west,
            uid=uid,
            map_layer_creator_uid=map_layer_creator_uid,
            name=name,
            description=description,
            type=type,
            url=url,
            tile_type=tile_type,
            server_parts=server_parts,
            background_color=background_color,
            tile_update=tile_update,
            additional_parameters=additional_parameters,
            coordinate_system=coordinate_system,
            version=version,
            layers=layers,
            path=path,
            after=after,
            opacity=opacity,
            create_time=create_time,
            modified_time=modified_time,
            default_layer=default_layer,
            enabled=enabled,
            ignore_errors=ignore_errors,
            invert_y_coordinate=invert_y_coordinate,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseMapLayer:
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
        ApiResponseMapLayer
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.update_map_layer_by_guid(
            mission_guid="missionGuid",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.update_map_layer_by_guid(
            mission_guid,
            creator_uid=creator_uid,
            min_zoom=min_zoom,
            max_zoom=max_zoom,
            north=north,
            south=south,
            east=east,
            west=west,
            uid=uid,
            map_layer_creator_uid=map_layer_creator_uid,
            name=name,
            description=description,
            type=type,
            url=url,
            tile_type=tile_type,
            server_parts=server_parts,
            background_color=background_color,
            tile_update=tile_update,
            additional_parameters=additional_parameters,
            coordinate_system=coordinate_system,
            version=version,
            layers=layers,
            path=path,
            after=after,
            opacity=opacity,
            create_time=create_time,
            modified_time=modified_time,
            default_layer=default_layer,
            enabled=enabled,
            ignore_errors=ignore_errors,
            invert_y_coordinate=invert_y_coordinate,
            request_options=request_options,
        )
        return _response.data

    def get_mission_layers_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionLayer:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMissionLayer
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_layers_by_guid(
            mission_guid="missionGuid",
        )
        """
        _response = self._raw_client.get_mission_layers_by_guid(mission_guid, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseMissionLayer:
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
        ApiResponseMissionLayer
            OK

        Examples
        --------
        from fern.mission_api import CreateMissionLayerByGuidRequestType

        from fern import FernApi

        client = FernApi()
        client.mission_api.create_mission_layer_by_guid(
            mission_guid="missionGuid",
            name="name",
            type=CreateMissionLayerByGuidRequestType.GROUP,
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.create_mission_layer_by_guid(
            mission_guid,
            name=name,
            type=type,
            creator_uid=creator_uid,
            uid=uid,
            parent_uid=parent_uid,
            after_uid=after_uid,
            request_options=request_options,
        )
        return _response.data

    def delete_mission_layer_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.delete_mission_layer_by_guid(
            mission_guid="missionGuid",
            uid=["uid"],
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.delete_mission_layer_by_guid(
            mission_guid, creator_uid=creator_uid, uid=uid, request_options=request_options
        )
        return _response.data

    def set_layer_position_by_guid(
        self,
        mission_guid: str,
        layer_uid: str,
        *,
        creator_uid: str,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_layer_position_by_guid(
            mission_guid="missionGuid",
            layer_uid="layerUid",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.set_layer_position_by_guid(
            mission_guid, layer_uid, creator_uid=creator_uid, after_uid=after_uid, request_options=request_options
        )
        return _response.data

    def set_layer_name_by_guid(
        self,
        mission_guid: str,
        layer_uid: str,
        *,
        name: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_layer_name_by_guid(
            mission_guid="missionGuid",
            layer_uid="layerUid",
            name="name",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.set_layer_name_by_guid(
            mission_guid, layer_uid, name=name, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def set_layer_parent_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        layer_uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        parent_uid: typing.Optional[str] = None,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_layer_parent_by_guid(
            mission_guid="missionGuid",
            layer_uid=["layerUid"],
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.set_layer_parent_by_guid(
            mission_guid,
            creator_uid=creator_uid,
            layer_uid=layer_uid,
            parent_uid=parent_uid,
            after_uid=after_uid,
            request_options=request_options,
        )
        return _response.data

    def invite_to_mission_by_guid(
        self,
        mission_guid: str,
        type: InviteToMissionByGuidRequestType,
        invitee: str,
        *,
        creator_uid: str,
        role: typing.Optional[InviteToMissionByGuidRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern.mission_api import InviteToMissionByGuidRequestType

        from fern import FernApi

        client = FernApi()
        client.mission_api.invite_to_mission_by_guid(
            mission_guid="missionGuid",
            type=InviteToMissionByGuidRequestType.CLIENT_UID,
            invitee="invitee",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.invite_to_mission_by_guid(
            mission_guid, type, invitee, creator_uid=creator_uid, role=role, request_options=request_options
        )
        return _response.data

    def uninvite_from_mission_by_guid(
        self,
        mission_guid: str,
        type: UninviteFromMissionByGuidRequestType,
        invitee: str,
        *,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern.mission_api import UninviteFromMissionByGuidRequestType

        from fern import FernApi

        client = FernApi()
        client.mission_api.uninvite_from_mission_by_guid(
            mission_guid="missionGuid",
            type=UninviteFromMissionByGuidRequestType.CLIENT_UID,
            invitee="invitee",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.uninvite_from_mission_by_guid(
            mission_guid, type, invitee, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def set_expiration_by_guid(
        self,
        guid: str,
        *,
        expiration: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        guid : str

        expiration : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_expiration_by_guid(
            guid="guid",
        )
        """
        _response = self._raw_client.set_expiration_by_guid(
            guid, expiration=expiration, request_options=request_options
        )
        return _response.data

    def set_password_by_guid(
        self,
        guid: str,
        *,
        password: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_password_by_guid(
            guid="guid",
        )
        """
        _response = self._raw_client.set_password_by_guid(
            guid, password=password, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def remove_password_by_guid(
        self,
        guid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        guid : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.remove_password_by_guid(
            guid="guid",
        )
        """
        _response = self._raw_client.remove_password_by_guid(
            guid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.add_mission_content_by_guid(
            guid="guid",
        )
        """
        _response = self._raw_client.add_mission_content_by_guid(
            guid,
            creator_uid=creator_uid,
            hashes=hashes,
            uids=uids,
            paths=paths,
            after=after,
            request_options=request_options,
        )
        return _response.data

    def remove_mission_content_by_guid(
        self,
        guid: str,
        *,
        hash: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.remove_mission_content_by_guid(
            guid="guid",
        )
        """
        _response = self._raw_client.remove_mission_content_by_guid(
            guid, hash=hash, uid=uid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def set_parent_by_guid(
        self, child_guid: str, parent_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        child_guid : str

        parent_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_parent_by_guid(
            child_guid="childGuid",
            parent_guid="parentGuid",
        )
        """
        _response = self._raw_client.set_parent_by_guid(child_guid, parent_guid, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseExternalMissionData:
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
        ApiResponseExternalMissionData
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_external_mission_data(
            name_="name",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.set_external_mission_data(
            name_,
            creator_uid=creator_uid,
            name=name,
            tool=tool,
            url_data=url_data,
            notes=notes,
            uid=uid,
            url_view=url_view,
            request_options=request_options,
        )
        return _response.data

    def notify_external_data_changed(
        self,
        name: str,
        id: str,
        *,
        creator_uid: str,
        notes: str,
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.notify_external_data_changed(
            name="name",
            id="id",
            creator_uid="creatorUid",
            notes="notes",
            request="string",
        )
        """
        _response = self._raw_client.notify_external_data_changed(
            name, id, creator_uid=creator_uid, notes=notes, request=request, request_options=request_options
        )
        return _response.data

    def send_mission_archive(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetMission:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.send_mission_archive(
            name="name",
        )
        """
        _response = self._raw_client.send_mission_archive(name, request_options=request_options)
        return _response.data

    def send_mission_invites(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.send_mission_invites(
            name="name",
        )
        """
        _response = self._raw_client.send_mission_invites(
            name, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.add_feed(
            mission_name="missionName",
            creator_uid="creatorUid",
            data_feed_uid="dataFeedUid",
        )
        """
        _response = self._raw_client.add_feed(
            mission_name,
            creator_uid=creator_uid,
            data_feed_uid=data_feed_uid,
            filter_polygon=filter_polygon,
            filter_cot_types=filter_cot_types,
            filter_callsign=filter_callsign,
            request_options=request_options,
        )
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.add_feed_by_guid(
            mission_guid="missionGuid",
            creator_uid="creatorUid",
            data_feed_uid="dataFeedUid",
        )
        """
        _response = self._raw_client.add_feed_by_guid(
            mission_guid,
            creator_uid=creator_uid,
            data_feed_uid=data_feed_uid,
            filter_polygon=filter_polygon,
            filter_cot_types=filter_cot_types,
            filter_callsign=filter_callsign,
            request_options=request_options,
        )
        return _response.data

    def send_mission_invites_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.send_mission_invites_by_guid(
            mission_guid="missionGuid",
        )
        """
        _response = self._raw_client.send_mission_invites_by_guid(
            mission_guid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseExternalMissionData:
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
        ApiResponseExternalMissionData
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.set_external_mission_data_by_guid(
            guid="guid",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.set_external_mission_data_by_guid(
            guid,
            creator_uid=creator_uid,
            name=name,
            tool=tool,
            url_data=url_data,
            notes=notes,
            uid=uid,
            url_view=url_view,
            request_options=request_options,
        )
        return _response.data

    def notify_external_data_changed_by_guid(
        self,
        guid: str,
        id: str,
        *,
        creator_uid: str,
        notes: str,
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.notify_external_data_changed_by_guid(
            guid="guid",
            id="id",
            creator_uid="creatorUid",
            notes="notes",
            request="string",
        )
        """
        _response = self._raw_client.notify_external_data_changed_by_guid(
            guid, id, creator_uid=creator_uid, notes=notes, request=request, request_options=request_options
        )
        return _response.data

    def send_mission_archive_by_guid(
        self, guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetMission:
        """
        Parameters
        ----------
        guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.send_mission_archive_by_guid(
            guid="guid",
        )
        """
        _response = self._raw_client.send_mission_archive_by_guid(guid, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseNavigableSetResource:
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
        ApiResponseNavigableSetResource
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.search_sync()
        """
        _response = self._raw_client.search_sync(
            box=box,
            circle=circle,
            start_time=start_time,
            end_time=end_time,
            min_altitude=min_altitude,
            max_altitude=max_altitude,
            filename=filename,
            keyword=keyword,
            mimetype=mimetype,
            name=name,
            uid=uid,
            hash=hash,
            mission=mission,
            tool=tool,
            request_options=request_options,
        )
        return _response.data

    def get_resource(
        self, hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListResource:
        """
        Parameters
        ----------
        hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListResource
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_resource(
            hash="hash",
        )
        """
        _response = self._raw_client.get_resource(hash, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseListMission:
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
        ApiResponseListMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_paged_missions()
        """
        _response = self._raw_client.get_paged_missions(
            password_protected=password_protected,
            default_role=default_role,
            page=page,
            pagesize=pagesize,
            tool=tool,
            sort=sort,
            name_filter=name_filter,
            uid_filter=uid_filter,
            ascending=ascending,
            request_options=request_options,
        )
        return _response.data

    def get_all_missions(
        self,
        *,
        password_protected: typing.Optional[bool] = None,
        default_role: typing.Optional[bool] = None,
        tool: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseListMission:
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
        ApiResponseListMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_all_missions()
        """
        _response = self._raw_client.get_all_missions(
            password_protected=password_protected, default_role=default_role, tool=tool, request_options=request_options
        )
        return _response.data

    def delete_mission_by_guid(
        self,
        *,
        guid: str,
        creator_uid: typing.Optional[str] = None,
        deep_delete: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.delete_mission_by_guid(
            guid="guid",
        )
        """
        _response = self._raw_client.delete_mission_by_guid(
            guid=guid, creator_uid=creator_uid, deep_delete=deep_delete, request_options=request_options
        )
        return _response.data

    def get_parent(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseMission:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_parent(
            name="name",
        )
        """
        _response = self._raw_client.get_parent(name, request_options=request_options)
        return _response.data

    def get_kml(
        self,
        name: str,
        *,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        name : str

        download : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_kml(
            name="name",
        )
        """
        _response = self._raw_client.get_kml(name, download=download, request_options=request_options)
        return _response.data

    def get_latest_mission_cot_events(
        self, name: str, *, path: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        name : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_latest_mission_cot_events(
            name="name",
        )
        """
        _response = self._raw_client.get_latest_mission_cot_events(name, path=path, request_options=request_options)
        return _response.data

    def get_mission_contacts(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RemoteSubscription]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RemoteSubscription]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_contacts(
            name="name",
        )
        """
        _response = self._raw_client.get_mission_contacts(name, request_options=request_options)
        return _response.data

    def get_children(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetMission:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_children(
            name="name",
        )
        """
        _response = self._raw_client.get_children(name, request_options=request_options)
        return _response.data

    def get_mission_changes(
        self,
        name: str,
        *,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        squashed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMissionChange:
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
        ApiResponseSetMissionChange
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_changes(
            name="name",
        )
        """
        _response = self._raw_client.get_mission_changes(
            name, secago=secago, start=start, end=end, squashed=squashed, request_options=request_options
        )
        return _response.data

    def get_mission_archive1(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_archive1(
            name="name",
        )
        """
        _response = self._raw_client.get_mission_archive1(name, request_options=request_options)
        return _response.data

    def get_read_only_access_token(
        self,
        mission_name: str,
        *,
        password: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        mission_name : str

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_read_only_access_token(
            mission_name="missionName",
        )
        """
        _response = self._raw_client.get_read_only_access_token(
            mission_name, password=password, request_options=request_options
        )
        return _response.data

    def get_mission_subscriptions(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_subscriptions(
            mission_name="missionName",
        )
        """
        _response = self._raw_client.get_mission_subscriptions(mission_name, request_options=request_options)
        return _response.data

    def get_mission_subscription_roles(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionSubscription:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMissionSubscription
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_subscription_roles(
            mission_name="missionName",
        )
        """
        _response = self._raw_client.get_mission_subscription_roles(mission_name, request_options=request_options)
        return _response.data

    def get_log_entry(
        self,
        mission_name: str,
        *,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseListLogEntry:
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
        ApiResponseListLogEntry
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_log_entry(
            mission_name="missionName",
        )
        """
        _response = self._raw_client.get_log_entry(
            mission_name, secago=secago, start=start, end=end, request_options=request_options
        )
        return _response.data

    def get_mission_layer(
        self, mission_name: str, layer_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMissionLayer:
        """
        Parameters
        ----------
        mission_name : str

        layer_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionLayer
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_layer(
            mission_name="missionName",
            layer_uid="layerUid",
        )
        """
        _response = self._raw_client.get_mission_layer(mission_name, layer_uid, request_options=request_options)
        return _response.data

    def get_mission_invitations(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionInvitation:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMissionInvitation
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_invitations(
            mission_name="missionName",
        )
        """
        _response = self._raw_client.get_mission_invitations(mission_name, request_options=request_options)
        return _response.data

    def get_one_log_entry(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListLogEntry:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListLogEntry
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_one_log_entry(
            id="id",
        )
        """
        _response = self._raw_client.get_one_log_entry(id, request_options=request_options)
        return _response.data

    def delete_log_entry(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.delete_log_entry(
            id="id",
        )
        """
        _response = self._raw_client.delete_log_entry(id, request_options=request_options)
        return _response.data

    def get_all_mission_invitations_with_passwords(
        self, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetMissionInvitation:
        """
        Parameters
        ----------
        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetMissionInvitation
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_all_mission_invitations_with_passwords(
            client_uid="clientUid",
        )
        """
        _response = self._raw_client.get_all_mission_invitations_with_passwords(
            client_uid=client_uid, request_options=request_options
        )
        return _response.data

    def get_mission_subscriptions_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_subscriptions_by_guid(
            mission_guid="missionGuid",
        )
        """
        _response = self._raw_client.get_mission_subscriptions_by_guid(mission_guid, request_options=request_options)
        return _response.data

    def get_mission_subscription_roles_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionSubscription:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMissionSubscription
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_subscription_roles_by_guid(
            mission_guid="missionGuid",
        )
        """
        _response = self._raw_client.get_mission_subscription_roles_by_guid(
            mission_guid, request_options=request_options
        )
        return _response.data

    def get_mission_layer_by_guid(
        self, mission_guid: str, layer_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMissionLayer:
        """
        Parameters
        ----------
        mission_guid : str

        layer_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionLayer
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_layer_by_guid(
            mission_guid="missionGuid",
            layer_uid="layerUid",
        )
        """
        _response = self._raw_client.get_mission_layer_by_guid(mission_guid, layer_uid, request_options=request_options)
        return _response.data

    def get_kml_by_guid(
        self,
        mission_guid: str,
        *,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        mission_guid : str

        download : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_kml_by_guid(
            mission_guid="missionGuid",
        )
        """
        _response = self._raw_client.get_kml_by_guid(mission_guid, download=download, request_options=request_options)
        return _response.data

    def get_mission_invitations_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionInvitation:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMissionInvitation
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_invitations_by_guid(
            mission_guid="missionGuid",
        )
        """
        _response = self._raw_client.get_mission_invitations_by_guid(mission_guid, request_options=request_options)
        return _response.data

    def get_latest_mission_cot_events_by_guid(
        self,
        mission_guid: str,
        *,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        mission_guid : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_latest_mission_cot_events_by_guid(
            mission_guid="missionGuid",
        )
        """
        _response = self._raw_client.get_latest_mission_cot_events_by_guid(
            mission_guid, path=path, request_options=request_options
        )
        return _response.data

    def get_mission_contacts_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RemoteSubscription]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RemoteSubscription]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_contacts_by_guid(
            mission_guid="missionGuid",
        )
        """
        _response = self._raw_client.get_mission_contacts_by_guid(mission_guid, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_mission_by_guid(
            guid="guid",
        )
        """
        _response = self._raw_client.get_mission_by_guid(
            guid,
            password=password,
            changes=changes,
            logs=logs,
            secago=secago,
            start=start,
            end=end,
            request_options=request_options,
        )
        return _response.data

    def get_children_by_guid(
        self, guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetMission:
        """
        Parameters
        ----------
        guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_children_by_guid(
            guid="guid",
        )
        """
        _response = self._raw_client.get_children_by_guid(guid, request_options=request_options)
        return _response.data

    def get_all_mission_subscriptions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListEntryStringString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListEntryStringString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_all_mission_subscriptions()
        """
        _response = self._raw_client.get_all_mission_subscriptions(request_options=request_options)
        return _response.data

    def get_all_mission_subscriptions_with_guid(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListEntryEntryStringStringString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListEntryEntryStringStringString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_all_mission_subscriptions_with_guid()
        """
        _response = self._raw_client.get_all_mission_subscriptions_with_guid(request_options=request_options)
        return _response.data

    def get_all_log_entries(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListLogEntry:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListLogEntry
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_all_log_entries()
        """
        _response = self._raw_client.get_all_log_entries(request_options=request_options)
        return _response.data

    def get_all_mission_invitations(
        self, *, client_uid: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetString:
        """
        Parameters
        ----------
        client_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.get_all_mission_invitations()
        """
        _response = self._raw_client.get_all_mission_invitations(client_uid=client_uid, request_options=request_options)
        return _response.data

    def count_all_missions(
        self,
        *,
        password_protected: typing.Optional[bool] = None,
        default_role: typing.Optional[bool] = None,
        tool: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseInteger:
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
        ApiResponseInteger
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.count_all_missions()
        """
        _response = self._raw_client.count_all_missions(
            password_protected=password_protected, default_role=default_role, tool=tool, request_options=request_options
        )
        return _response.data

    def delete_external_mission_data(
        self,
        name: str,
        id: str,
        *,
        notes: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.delete_external_mission_data(
            name="name",
            id="id",
            notes="notes",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.delete_external_mission_data(
            name, id, notes=notes, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def remove_keyword(
        self,
        name: str,
        keyword: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.remove_keyword(
            name="name",
            keyword="keyword",
        )
        """
        _response = self._raw_client.remove_keyword(
            name, keyword, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def delete_map_layer(
        self, mission_name: str, uid: str, *, creator_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.delete_map_layer(
            mission_name="missionName",
            uid="uid",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.delete_map_layer(
            mission_name, uid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def remove_feed(
        self, mission_name: str, uid: str, *, creator_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.remove_feed(
            mission_name="missionName",
            uid="uid",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.remove_feed(
            mission_name, uid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def delete_map_layer_by_guid(
        self, mission_guid: str, uid: str, *, creator_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.delete_map_layer_by_guid(
            mission_guid="missionGuid",
            uid="uid",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.delete_map_layer_by_guid(
            mission_guid, uid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def clear_parent(self, child_name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        child_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.clear_parent(
            child_name="childName",
        )
        """
        _response = self._raw_client.clear_parent(child_name, request_options=request_options)
        return _response.data

    def delete_external_mission_data_by_guid(
        self,
        guid: str,
        id: str,
        *,
        notes: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.delete_external_mission_data_by_guid(
            guid="guid",
            id="id",
            notes="notes",
            creator_uid="creatorUid",
        )
        """
        _response = self._raw_client.delete_external_mission_data_by_guid(
            guid, id, notes=notes, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    def clear_parent_by_guid(self, child_guid: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        child_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.mission_api.clear_parent_by_guid(
            child_guid="childGuid",
        )
        """
        _response = self._raw_client.clear_parent_by_guid(child_guid, request_options=request_options)
        return _response.data


class AsyncMissionApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMissionApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMissionApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMissionApiClient
        """
        return self._raw_client

    async def set_expiration1(
        self,
        name: str,
        *,
        expiration: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str

        expiration : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_expiration1(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_expiration1(name, expiration=expiration, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission(
            name,
            password=password,
            changes=changes,
            logs=logs,
            secago=secago,
            start=start,
            end=end,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.create_mission_allow_dupe(
                name="name",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_mission_allow_dupe(
            name,
            request=request,
            creator_uid=creator_uid,
            group=group,
            description=description,
            chat_room=chat_room,
            base_layer=base_layer,
            bbox=bbox,
            bounding_polygon=bounding_polygon,
            path=path,
            classification=classification,
            tool=tool,
            password=password,
            default_role=default_role,
            expiration=expiration,
            invite_only=invite_only,
            allow_dupe=allow_dupe,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.create_mission(
                name="name",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_mission(
            name,
            request=request,
            creator_uid=creator_uid,
            group=group,
            description=description,
            chat_room=chat_room,
            base_layer=base_layer,
            bbox=bbox,
            bounding_polygon=bounding_polygon,
            path=path,
            classification=classification,
            tool=tool,
            password=password,
            default_role=default_role,
            expiration=expiration,
            invite_only=invite_only,
            allow_group_change=allow_group_change,
            request_options=request_options,
        )
        return _response.data

    async def delete_mission(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        deep_delete: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.delete_mission(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_mission(
            name, creator_uid=creator_uid, deep_delete=deep_delete, request_options=request_options
        )
        return _response.data

    async def add_uid_keyword(
        self,
        name: str,
        uid: str,
        *,
        request: typing.Sequence[str],
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.add_uid_keyword(
                name="name",
                uid="uid",
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_uid_keyword(
            name, uid, request=request, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def clear_uid_keywords(
        self,
        name: str,
        uid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.clear_uid_keywords(
                name="name",
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_uid_keywords(
            name, uid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def set_password(
        self,
        name: str,
        *,
        password: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_password(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_password(
            name, password=password, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def remove_password(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.remove_password(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_password(
            name, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def set_keywords(
        self,
        name: str,
        *,
        request: typing.Sequence[str],
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_keywords(
                name="name",
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_keywords(
            name, request=request, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def clear_keywords(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.clear_keywords(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_keywords(
            name, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def invite_to_mission(
        self,
        name: str,
        type: InviteToMissionRequestType,
        invitee: str,
        *,
        creator_uid: str,
        role: typing.Optional[InviteToMissionRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern.mission_api import InviteToMissionRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.invite_to_mission(
                name="name",
                type=InviteToMissionRequestType.CLIENT_UID,
                invitee="invitee",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.invite_to_mission(
            name, type, invitee, creator_uid=creator_uid, role=role, request_options=request_options
        )
        return _response.data

    async def uninvite_from_mission(
        self,
        name: str,
        type: UninviteFromMissionRequestType,
        invitee: str,
        *,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern.mission_api import UninviteFromMissionRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.uninvite_from_mission(
                name="name",
                type=UninviteFromMissionRequestType.CLIENT_UID,
                invitee="invitee",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.uninvite_from_mission(
            name, type, invitee, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.add_mission_content(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_mission_content(
            name,
            creator_uid=creator_uid,
            hashes=hashes,
            uids=uids,
            paths=paths,
            after=after,
            request_options=request_options,
        )
        return _response.data

    async def remove_mission_content(
        self,
        name: str,
        *,
        hash: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.remove_mission_content(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_mission_content(
            name, hash=hash, uid=uid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def add_mission_package(
        self, name: str, *, creator_uid: str, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionChange:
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
        ApiResponseListMissionChange
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.add_mission_package(
                name="name",
                creator_uid="creatorUid",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_mission_package(
            name, creator_uid=creator_uid, request=request, request_options=request_options
        )
        return _response.data

    async def add_content_keyword(
        self,
        name: str,
        hash: str,
        *,
        request: typing.Sequence[str],
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.add_content_keyword(
                name="name",
                hash="hash",
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_content_keyword(
            name, hash, request=request, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def clear_content_keywords(
        self,
        name: str,
        hash: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.clear_content_keywords(
                name="name",
                hash="hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_content_keywords(
            name, hash, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def get_subscription_for_user(
        self,
        mission_name: str,
        *,
        uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseMissionSubscription:
        """
        Parameters
        ----------
        mission_name : str

        uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionSubscription
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_subscription_for_user(
                mission_name="missionName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_subscription_for_user(
            mission_name, uid=uid, request_options=request_options
        )
        return _response.data

    async def set_subscription_role(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        request: typing.Sequence[MissionSubscription],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MissionSubscription

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_subscription_role(
                mission_name="missionName",
                creator_uid="creatorUid",
                request=[MissionSubscription()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_subscription_role(
            mission_name, creator_uid=creator_uid, request=request, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseMissionSubscription:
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
        ApiResponseMissionSubscription
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.create_mission_subscription(
                mission_name="missionName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_mission_subscription(
            mission_name,
            uid=uid,
            topic=topic,
            password=password,
            secago=secago,
            start=start,
            end=end,
            request_options=request_options,
        )
        return _response.data

    async def delete_mission_subscription(
        self,
        mission_name: str,
        *,
        uid: typing.Optional[str] = None,
        topic: typing.Optional[str] = None,
        disconnect_only: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.delete_mission_subscription(
                mission_name="missionName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_mission_subscription(
            mission_name, uid=uid, topic=topic, disconnect_only=disconnect_only, request_options=request_options
        )
        return _response.data

    async def get_mission_role_from_token(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMissionRole:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionRole
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_role_from_token(
                mission_name="missionName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_role_from_token(mission_name, request_options=request_options)
        return _response.data

    async def set_mission_role(
        self,
        mission_name: str,
        *,
        client_uid: typing.Optional[str] = None,
        username: typing.Optional[str] = None,
        role: typing.Optional[SetMissionRoleRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_mission_role(
                mission_name="missionName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_mission_role(
            mission_name, client_uid=client_uid, username=username, role=role, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseMapLayer:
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
        ApiResponseMapLayer
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.create_map_layer(
                mission_name="missionName",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_map_layer(
            mission_name,
            creator_uid=creator_uid,
            min_zoom=min_zoom,
            max_zoom=max_zoom,
            north=north,
            south=south,
            east=east,
            west=west,
            uid=uid,
            map_layer_creator_uid=map_layer_creator_uid,
            name=name,
            description=description,
            type=type,
            url=url,
            tile_type=tile_type,
            server_parts=server_parts,
            background_color=background_color,
            tile_update=tile_update,
            additional_parameters=additional_parameters,
            coordinate_system=coordinate_system,
            version=version,
            layers=layers,
            path=path,
            after=after,
            opacity=opacity,
            create_time=create_time,
            modified_time=modified_time,
            default_layer=default_layer,
            enabled=enabled,
            ignore_errors=ignore_errors,
            invert_y_coordinate=invert_y_coordinate,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseMapLayer:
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
        ApiResponseMapLayer
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.update_map_layer(
                mission_name="missionName",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_map_layer(
            mission_name,
            creator_uid=creator_uid,
            min_zoom=min_zoom,
            max_zoom=max_zoom,
            north=north,
            south=south,
            east=east,
            west=west,
            uid=uid,
            map_layer_creator_uid=map_layer_creator_uid,
            name=name,
            description=description,
            type=type,
            url=url,
            tile_type=tile_type,
            server_parts=server_parts,
            background_color=background_color,
            tile_update=tile_update,
            additional_parameters=additional_parameters,
            coordinate_system=coordinate_system,
            version=version,
            layers=layers,
            path=path,
            after=after,
            opacity=opacity,
            create_time=create_time,
            modified_time=modified_time,
            default_layer=default_layer,
            enabled=enabled,
            ignore_errors=ignore_errors,
            invert_y_coordinate=invert_y_coordinate,
            request_options=request_options,
        )
        return _response.data

    async def get_mission_layers(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionLayer:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMissionLayer
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_layers(
                mission_name="missionName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_layers(mission_name, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseMissionLayer:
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
        ApiResponseMissionLayer
            OK

        Examples
        --------
        import asyncio

        from fern.mission_api import CreateMissionLayerRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.create_mission_layer(
                mission_name="missionName",
                name="name",
                type=CreateMissionLayerRequestType.GROUP,
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_mission_layer(
            mission_name,
            name=name,
            type=type,
            creator_uid=creator_uid,
            uid=uid,
            parent_uid=parent_uid,
            after_uid=after_uid,
            request_options=request_options,
        )
        return _response.data

    async def delete_mission_layer(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.delete_mission_layer(
                mission_name="missionName",
                uid=["uid"],
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_mission_layer(
            mission_name, creator_uid=creator_uid, uid=uid, request_options=request_options
        )
        return _response.data

    async def set_layer_name(
        self,
        mission_name: str,
        layer_uid: str,
        *,
        name: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_layer_name(
                mission_name="missionName",
                layer_uid="layerUid",
                name="name",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_layer_name(
            mission_name, layer_uid, name=name, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def set_layer_parent(
        self,
        mission_name: str,
        *,
        creator_uid: str,
        layer_uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        parent_uid: typing.Optional[str] = None,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_layer_parent(
                mission_name="missionName",
                layer_uid=["layerUid"],
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_layer_parent(
            mission_name,
            creator_uid=creator_uid,
            layer_uid=layer_uid,
            parent_uid=parent_uid,
            after_uid=after_uid,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.copy_mission(
                mission_name="missionName",
                creator_uid="creatorUid",
                copy_name="copyName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.copy_mission(
            mission_name,
            creator_uid=creator_uid,
            copy_name=copy_name,
            copy_path=copy_path,
            default_role=default_role,
            password=password,
            request_options=request_options,
        )
        return _response.data

    async def set_parent(
        self, child_name: str, parent_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        child_name : str

        parent_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_parent(
                child_name="childName",
                parent_name="parentName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_parent(child_name, parent_name, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseLogEntry:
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
        ApiResponseLogEntry
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.post_log_entry()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_log_entry(
            id=id,
            content=content,
            creator_uid=creator_uid,
            entry_uid=entry_uid,
            mission_names=mission_names,
            servertime=servertime,
            dtg=dtg,
            created=created,
            content_hashes=content_hashes,
            keywords=keywords,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseLogEntry:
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
        ApiResponseLogEntry
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.update_log_entry()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_log_entry(
            id=id,
            content=content,
            creator_uid=creator_uid,
            entry_uid=entry_uid,
            mission_names=mission_names,
            servertime=servertime,
            dtg=dtg,
            created=created,
            content_hashes=content_hashes,
            keywords=keywords,
            request_options=request_options,
        )
        return _response.data

    async def set_layer_position(
        self,
        mission_name: str,
        layer_uid: str,
        *,
        creator_uid: str,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_layer_position(
                mission_name="missionName",
                layer_uid="layerUid",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_layer_position(
            mission_name, layer_uid, creator_uid=creator_uid, after_uid=after_uid, request_options=request_options
        )
        return _response.data

    async def get_subscription_for_user_by_guid(
        self,
        mission_guid: str,
        *,
        uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseMissionSubscription:
        """
        Parameters
        ----------
        mission_guid : str

        uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionSubscription
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_subscription_for_user_by_guid(
                mission_guid="missionGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_subscription_for_user_by_guid(
            mission_guid, uid=uid, request_options=request_options
        )
        return _response.data

    async def set_subscription_role_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        request: typing.Sequence[MissionSubscription],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MissionSubscription

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_subscription_role_by_guid(
                mission_guid="missionGuid",
                creator_uid="creatorUid",
                request=[MissionSubscription()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_subscription_role_by_guid(
            mission_guid, creator_uid=creator_uid, request=request, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseMissionSubscription:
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
        ApiResponseMissionSubscription
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.create_mission_subscription_by_guid(
                mission_guid="missionGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_mission_subscription_by_guid(
            mission_guid,
            uid=uid,
            topic=topic,
            password=password,
            secago=secago,
            start=start,
            end=end,
            request_options=request_options,
        )
        return _response.data

    async def delete_mission_subscription_by_guid(
        self,
        mission_guid: str,
        *,
        uid: typing.Optional[str] = None,
        topic: typing.Optional[str] = None,
        disconnect_only: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.delete_mission_subscription_by_guid(
                mission_guid="missionGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_mission_subscription_by_guid(
            mission_guid, uid=uid, topic=topic, disconnect_only=disconnect_only, request_options=request_options
        )
        return _response.data

    async def get_mission_role_from_token_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMissionRole:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionRole
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_role_from_token_by_guid(
                mission_guid="missionGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_role_from_token_by_guid(
            mission_guid, request_options=request_options
        )
        return _response.data

    async def set_mission_role_by_guid(
        self,
        mission_guid: str,
        *,
        client_uid: typing.Optional[str] = None,
        username: typing.Optional[str] = None,
        role: typing.Optional[SetMissionRoleByGuidRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_mission_role_by_guid(
                mission_guid="missionGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_mission_role_by_guid(
            mission_guid, client_uid=client_uid, username=username, role=role, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseMapLayer:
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
        ApiResponseMapLayer
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.create_map_layer_by_guid(
                mission_guid="missionGuid",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_map_layer_by_guid(
            mission_guid,
            creator_uid=creator_uid,
            min_zoom=min_zoom,
            max_zoom=max_zoom,
            north=north,
            south=south,
            east=east,
            west=west,
            uid=uid,
            map_layer_creator_uid=map_layer_creator_uid,
            name=name,
            description=description,
            type=type,
            url=url,
            tile_type=tile_type,
            server_parts=server_parts,
            background_color=background_color,
            tile_update=tile_update,
            additional_parameters=additional_parameters,
            coordinate_system=coordinate_system,
            version=version,
            layers=layers,
            path=path,
            after=after,
            opacity=opacity,
            create_time=create_time,
            modified_time=modified_time,
            default_layer=default_layer,
            enabled=enabled,
            ignore_errors=ignore_errors,
            invert_y_coordinate=invert_y_coordinate,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseMapLayer:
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
        ApiResponseMapLayer
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.update_map_layer_by_guid(
                mission_guid="missionGuid",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_map_layer_by_guid(
            mission_guid,
            creator_uid=creator_uid,
            min_zoom=min_zoom,
            max_zoom=max_zoom,
            north=north,
            south=south,
            east=east,
            west=west,
            uid=uid,
            map_layer_creator_uid=map_layer_creator_uid,
            name=name,
            description=description,
            type=type,
            url=url,
            tile_type=tile_type,
            server_parts=server_parts,
            background_color=background_color,
            tile_update=tile_update,
            additional_parameters=additional_parameters,
            coordinate_system=coordinate_system,
            version=version,
            layers=layers,
            path=path,
            after=after,
            opacity=opacity,
            create_time=create_time,
            modified_time=modified_time,
            default_layer=default_layer,
            enabled=enabled,
            ignore_errors=ignore_errors,
            invert_y_coordinate=invert_y_coordinate,
            request_options=request_options,
        )
        return _response.data

    async def get_mission_layers_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionLayer:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMissionLayer
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_layers_by_guid(
                mission_guid="missionGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_layers_by_guid(mission_guid, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseMissionLayer:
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
        ApiResponseMissionLayer
            OK

        Examples
        --------
        import asyncio

        from fern.mission_api import CreateMissionLayerByGuidRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.create_mission_layer_by_guid(
                mission_guid="missionGuid",
                name="name",
                type=CreateMissionLayerByGuidRequestType.GROUP,
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_mission_layer_by_guid(
            mission_guid,
            name=name,
            type=type,
            creator_uid=creator_uid,
            uid=uid,
            parent_uid=parent_uid,
            after_uid=after_uid,
            request_options=request_options,
        )
        return _response.data

    async def delete_mission_layer_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.delete_mission_layer_by_guid(
                mission_guid="missionGuid",
                uid=["uid"],
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_mission_layer_by_guid(
            mission_guid, creator_uid=creator_uid, uid=uid, request_options=request_options
        )
        return _response.data

    async def set_layer_position_by_guid(
        self,
        mission_guid: str,
        layer_uid: str,
        *,
        creator_uid: str,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_layer_position_by_guid(
                mission_guid="missionGuid",
                layer_uid="layerUid",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_layer_position_by_guid(
            mission_guid, layer_uid, creator_uid=creator_uid, after_uid=after_uid, request_options=request_options
        )
        return _response.data

    async def set_layer_name_by_guid(
        self,
        mission_guid: str,
        layer_uid: str,
        *,
        name: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_layer_name_by_guid(
                mission_guid="missionGuid",
                layer_uid="layerUid",
                name="name",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_layer_name_by_guid(
            mission_guid, layer_uid, name=name, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def set_layer_parent_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: str,
        layer_uid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        parent_uid: typing.Optional[str] = None,
        after_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_layer_parent_by_guid(
                mission_guid="missionGuid",
                layer_uid=["layerUid"],
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_layer_parent_by_guid(
            mission_guid,
            creator_uid=creator_uid,
            layer_uid=layer_uid,
            parent_uid=parent_uid,
            after_uid=after_uid,
            request_options=request_options,
        )
        return _response.data

    async def invite_to_mission_by_guid(
        self,
        mission_guid: str,
        type: InviteToMissionByGuidRequestType,
        invitee: str,
        *,
        creator_uid: str,
        role: typing.Optional[InviteToMissionByGuidRequestRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern.mission_api import InviteToMissionByGuidRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.invite_to_mission_by_guid(
                mission_guid="missionGuid",
                type=InviteToMissionByGuidRequestType.CLIENT_UID,
                invitee="invitee",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.invite_to_mission_by_guid(
            mission_guid, type, invitee, creator_uid=creator_uid, role=role, request_options=request_options
        )
        return _response.data

    async def uninvite_from_mission_by_guid(
        self,
        mission_guid: str,
        type: UninviteFromMissionByGuidRequestType,
        invitee: str,
        *,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern.mission_api import UninviteFromMissionByGuidRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.uninvite_from_mission_by_guid(
                mission_guid="missionGuid",
                type=UninviteFromMissionByGuidRequestType.CLIENT_UID,
                invitee="invitee",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.uninvite_from_mission_by_guid(
            mission_guid, type, invitee, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def set_expiration_by_guid(
        self,
        guid: str,
        *,
        expiration: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        guid : str

        expiration : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_expiration_by_guid(
                guid="guid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_expiration_by_guid(
            guid, expiration=expiration, request_options=request_options
        )
        return _response.data

    async def set_password_by_guid(
        self,
        guid: str,
        *,
        password: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_password_by_guid(
                guid="guid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_password_by_guid(
            guid, password=password, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def remove_password_by_guid(
        self,
        guid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        guid : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.remove_password_by_guid(
                guid="guid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_password_by_guid(
            guid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.add_mission_content_by_guid(
                guid="guid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_mission_content_by_guid(
            guid,
            creator_uid=creator_uid,
            hashes=hashes,
            uids=uids,
            paths=paths,
            after=after,
            request_options=request_options,
        )
        return _response.data

    async def remove_mission_content_by_guid(
        self,
        guid: str,
        *,
        hash: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.remove_mission_content_by_guid(
                guid="guid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_mission_content_by_guid(
            guid, hash=hash, uid=uid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def set_parent_by_guid(
        self, child_guid: str, parent_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        child_guid : str

        parent_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_parent_by_guid(
                child_guid="childGuid",
                parent_guid="parentGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_parent_by_guid(child_guid, parent_guid, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseExternalMissionData:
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
        ApiResponseExternalMissionData
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_external_mission_data(
                name_="name",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_external_mission_data(
            name_,
            creator_uid=creator_uid,
            name=name,
            tool=tool,
            url_data=url_data,
            notes=notes,
            uid=uid,
            url_view=url_view,
            request_options=request_options,
        )
        return _response.data

    async def notify_external_data_changed(
        self,
        name: str,
        id: str,
        *,
        creator_uid: str,
        notes: str,
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.notify_external_data_changed(
                name="name",
                id="id",
                creator_uid="creatorUid",
                notes="notes",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.notify_external_data_changed(
            name, id, creator_uid=creator_uid, notes=notes, request=request, request_options=request_options
        )
        return _response.data

    async def send_mission_archive(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetMission:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.send_mission_archive(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_mission_archive(name, request_options=request_options)
        return _response.data

    async def send_mission_invites(
        self,
        name: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.send_mission_invites(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_mission_invites(
            name, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.add_feed(
                mission_name="missionName",
                creator_uid="creatorUid",
                data_feed_uid="dataFeedUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_feed(
            mission_name,
            creator_uid=creator_uid,
            data_feed_uid=data_feed_uid,
            filter_polygon=filter_polygon,
            filter_cot_types=filter_cot_types,
            filter_callsign=filter_callsign,
            request_options=request_options,
        )
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.add_feed_by_guid(
                mission_guid="missionGuid",
                creator_uid="creatorUid",
                data_feed_uid="dataFeedUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_feed_by_guid(
            mission_guid,
            creator_uid=creator_uid,
            data_feed_uid=data_feed_uid,
            filter_polygon=filter_polygon,
            filter_cot_types=filter_cot_types,
            filter_callsign=filter_callsign,
            request_options=request_options,
        )
        return _response.data

    async def send_mission_invites_by_guid(
        self,
        mission_guid: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        mission_guid : str

        creator_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.send_mission_invites_by_guid(
                mission_guid="missionGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_mission_invites_by_guid(
            mission_guid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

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
    ) -> ApiResponseExternalMissionData:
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
        ApiResponseExternalMissionData
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.set_external_mission_data_by_guid(
                guid="guid",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_external_mission_data_by_guid(
            guid,
            creator_uid=creator_uid,
            name=name,
            tool=tool,
            url_data=url_data,
            notes=notes,
            uid=uid,
            url_view=url_view,
            request_options=request_options,
        )
        return _response.data

    async def notify_external_data_changed_by_guid(
        self,
        guid: str,
        id: str,
        *,
        creator_uid: str,
        notes: str,
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.notify_external_data_changed_by_guid(
                guid="guid",
                id="id",
                creator_uid="creatorUid",
                notes="notes",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.notify_external_data_changed_by_guid(
            guid, id, creator_uid=creator_uid, notes=notes, request=request, request_options=request_options
        )
        return _response.data

    async def send_mission_archive_by_guid(
        self, guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetMission:
        """
        Parameters
        ----------
        guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.send_mission_archive_by_guid(
                guid="guid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_mission_archive_by_guid(guid, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseNavigableSetResource:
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
        ApiResponseNavigableSetResource
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.search_sync()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_sync(
            box=box,
            circle=circle,
            start_time=start_time,
            end_time=end_time,
            min_altitude=min_altitude,
            max_altitude=max_altitude,
            filename=filename,
            keyword=keyword,
            mimetype=mimetype,
            name=name,
            uid=uid,
            hash=hash,
            mission=mission,
            tool=tool,
            request_options=request_options,
        )
        return _response.data

    async def get_resource(
        self, hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListResource:
        """
        Parameters
        ----------
        hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListResource
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_resource(
                hash="hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_resource(hash, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseListMission:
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
        ApiResponseListMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_paged_missions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_paged_missions(
            password_protected=password_protected,
            default_role=default_role,
            page=page,
            pagesize=pagesize,
            tool=tool,
            sort=sort,
            name_filter=name_filter,
            uid_filter=uid_filter,
            ascending=ascending,
            request_options=request_options,
        )
        return _response.data

    async def get_all_missions(
        self,
        *,
        password_protected: typing.Optional[bool] = None,
        default_role: typing.Optional[bool] = None,
        tool: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseListMission:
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
        ApiResponseListMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_all_missions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_missions(
            password_protected=password_protected, default_role=default_role, tool=tool, request_options=request_options
        )
        return _response.data

    async def delete_mission_by_guid(
        self,
        *,
        guid: str,
        creator_uid: typing.Optional[str] = None,
        deep_delete: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.delete_mission_by_guid(
                guid="guid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_mission_by_guid(
            guid=guid, creator_uid=creator_uid, deep_delete=deep_delete, request_options=request_options
        )
        return _response.data

    async def get_parent(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMission:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_parent(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_parent(name, request_options=request_options)
        return _response.data

    async def get_kml(
        self,
        name: str,
        *,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        name : str

        download : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_kml(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_kml(name, download=download, request_options=request_options)
        return _response.data

    async def get_latest_mission_cot_events(
        self, name: str, *, path: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        name : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_latest_mission_cot_events(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_latest_mission_cot_events(
            name, path=path, request_options=request_options
        )
        return _response.data

    async def get_mission_contacts(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RemoteSubscription]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RemoteSubscription]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_contacts(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_contacts(name, request_options=request_options)
        return _response.data

    async def get_children(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetMission:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_children(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_children(name, request_options=request_options)
        return _response.data

    async def get_mission_changes(
        self,
        name: str,
        *,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        squashed: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMissionChange:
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
        ApiResponseSetMissionChange
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_changes(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_changes(
            name, secago=secago, start=start, end=end, squashed=squashed, request_options=request_options
        )
        return _response.data

    async def get_mission_archive1(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_archive1(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_archive1(name, request_options=request_options)
        return _response.data

    async def get_read_only_access_token(
        self,
        mission_name: str,
        *,
        password: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        mission_name : str

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_read_only_access_token(
                mission_name="missionName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_read_only_access_token(
            mission_name, password=password, request_options=request_options
        )
        return _response.data

    async def get_mission_subscriptions(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_subscriptions(
                mission_name="missionName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_subscriptions(mission_name, request_options=request_options)
        return _response.data

    async def get_mission_subscription_roles(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionSubscription:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMissionSubscription
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_subscription_roles(
                mission_name="missionName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_subscription_roles(mission_name, request_options=request_options)
        return _response.data

    async def get_log_entry(
        self,
        mission_name: str,
        *,
        secago: typing.Optional[int] = None,
        start: typing.Optional[dt.datetime] = None,
        end: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseListLogEntry:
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
        ApiResponseListLogEntry
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_log_entry(
                mission_name="missionName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_log_entry(
            mission_name, secago=secago, start=start, end=end, request_options=request_options
        )
        return _response.data

    async def get_mission_layer(
        self, mission_name: str, layer_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMissionLayer:
        """
        Parameters
        ----------
        mission_name : str

        layer_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionLayer
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_layer(
                mission_name="missionName",
                layer_uid="layerUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_layer(mission_name, layer_uid, request_options=request_options)
        return _response.data

    async def get_mission_invitations(
        self, mission_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionInvitation:
        """
        Parameters
        ----------
        mission_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMissionInvitation
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_invitations(
                mission_name="missionName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_invitations(mission_name, request_options=request_options)
        return _response.data

    async def get_one_log_entry(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListLogEntry:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListLogEntry
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_one_log_entry(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_one_log_entry(id, request_options=request_options)
        return _response.data

    async def delete_log_entry(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.delete_log_entry(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_log_entry(id, request_options=request_options)
        return _response.data

    async def get_all_mission_invitations_with_passwords(
        self, *, client_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetMissionInvitation:
        """
        Parameters
        ----------
        client_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetMissionInvitation
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_all_mission_invitations_with_passwords(
                client_uid="clientUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_mission_invitations_with_passwords(
            client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def get_mission_subscriptions_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_subscriptions_by_guid(
                mission_guid="missionGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_subscriptions_by_guid(
            mission_guid, request_options=request_options
        )
        return _response.data

    async def get_mission_subscription_roles_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionSubscription:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMissionSubscription
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_subscription_roles_by_guid(
                mission_guid="missionGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_subscription_roles_by_guid(
            mission_guid, request_options=request_options
        )
        return _response.data

    async def get_mission_layer_by_guid(
        self, mission_guid: str, layer_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMissionLayer:
        """
        Parameters
        ----------
        mission_guid : str

        layer_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMissionLayer
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_layer_by_guid(
                mission_guid="missionGuid",
                layer_uid="layerUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_layer_by_guid(
            mission_guid, layer_uid, request_options=request_options
        )
        return _response.data

    async def get_kml_by_guid(
        self,
        mission_guid: str,
        *,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        mission_guid : str

        download : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_kml_by_guid(
                mission_guid="missionGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_kml_by_guid(
            mission_guid, download=download, request_options=request_options
        )
        return _response.data

    async def get_mission_invitations_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListMissionInvitation:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListMissionInvitation
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_invitations_by_guid(
                mission_guid="missionGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_invitations_by_guid(
            mission_guid, request_options=request_options
        )
        return _response.data

    async def get_latest_mission_cot_events_by_guid(
        self,
        mission_guid: str,
        *,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        mission_guid : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_latest_mission_cot_events_by_guid(
                mission_guid="missionGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_latest_mission_cot_events_by_guid(
            mission_guid, path=path, request_options=request_options
        )
        return _response.data

    async def get_mission_contacts_by_guid(
        self, mission_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RemoteSubscription]:
        """
        Parameters
        ----------
        mission_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RemoteSubscription]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_contacts_by_guid(
                mission_guid="missionGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_contacts_by_guid(mission_guid, request_options=request_options)
        return _response.data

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
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_mission_by_guid(
                guid="guid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_mission_by_guid(
            guid,
            password=password,
            changes=changes,
            logs=logs,
            secago=secago,
            start=start,
            end=end,
            request_options=request_options,
        )
        return _response.data

    async def get_children_by_guid(
        self, guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetMission:
        """
        Parameters
        ----------
        guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_children_by_guid(
                guid="guid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_children_by_guid(guid, request_options=request_options)
        return _response.data

    async def get_all_mission_subscriptions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListEntryStringString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListEntryStringString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_all_mission_subscriptions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_mission_subscriptions(request_options=request_options)
        return _response.data

    async def get_all_mission_subscriptions_with_guid(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListEntryEntryStringStringString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListEntryEntryStringStringString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_all_mission_subscriptions_with_guid()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_mission_subscriptions_with_guid(request_options=request_options)
        return _response.data

    async def get_all_log_entries(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListLogEntry:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListLogEntry
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_all_log_entries()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_log_entries(request_options=request_options)
        return _response.data

    async def get_all_mission_invitations(
        self, *, client_uid: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetString:
        """
        Parameters
        ----------
        client_uid : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.get_all_mission_invitations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_mission_invitations(
            client_uid=client_uid, request_options=request_options
        )
        return _response.data

    async def count_all_missions(
        self,
        *,
        password_protected: typing.Optional[bool] = None,
        default_role: typing.Optional[bool] = None,
        tool: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseInteger:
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
        ApiResponseInteger
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.count_all_missions()


        asyncio.run(main())
        """
        _response = await self._raw_client.count_all_missions(
            password_protected=password_protected, default_role=default_role, tool=tool, request_options=request_options
        )
        return _response.data

    async def delete_external_mission_data(
        self,
        name: str,
        id: str,
        *,
        notes: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.delete_external_mission_data(
                name="name",
                id="id",
                notes="notes",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_external_mission_data(
            name, id, notes=notes, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def remove_keyword(
        self,
        name: str,
        keyword: str,
        *,
        creator_uid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetMission:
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
        ApiResponseSetMission
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.remove_keyword(
                name="name",
                keyword="keyword",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_keyword(
            name, keyword, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def delete_map_layer(
        self, mission_name: str, uid: str, *, creator_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.delete_map_layer(
                mission_name="missionName",
                uid="uid",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_map_layer(
            mission_name, uid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def remove_feed(
        self, mission_name: str, uid: str, *, creator_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.remove_feed(
                mission_name="missionName",
                uid="uid",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_feed(
            mission_name, uid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def delete_map_layer_by_guid(
        self, mission_guid: str, uid: str, *, creator_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.delete_map_layer_by_guid(
                mission_guid="missionGuid",
                uid="uid",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_map_layer_by_guid(
            mission_guid, uid, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def clear_parent(self, child_name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        child_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.clear_parent(
                child_name="childName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_parent(child_name, request_options=request_options)
        return _response.data

    async def delete_external_mission_data_by_guid(
        self,
        guid: str,
        id: str,
        *,
        notes: str,
        creator_uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.delete_external_mission_data_by_guid(
                guid="guid",
                id="id",
                notes="notes",
                creator_uid="creatorUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_external_mission_data_by_guid(
            guid, id, notes=notes, creator_uid=creator_uid, request_options=request_options
        )
        return _response.data

    async def clear_parent_by_guid(
        self, child_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        child_guid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.mission_api.clear_parent_by_guid(
                child_guid="childGuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_parent_by_guid(child_guid, request_options=request_options)
        return _response.data
