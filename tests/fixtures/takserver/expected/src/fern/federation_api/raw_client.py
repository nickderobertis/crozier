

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
from ..types.api_response_boolean import ApiResponseBoolean
from ..types.api_response_connection_status import ApiResponseConnectionStatus
from ..types.api_response_federate import ApiResponseFederate
from ..types.api_response_federate_mission_per_connection_settings import (
    ApiResponseFederateMissionPerConnectionSettings,
)
from ..types.api_response_federation_outgoing import ApiResponseFederationOutgoing
from ..types.api_response_list_certificate_summary import ApiResponseListCertificateSummary
from ..types.api_response_list_connection_info_summary import ApiResponseListConnectionInfoSummary
from ..types.api_response_list_federate_ca_group_association import ApiResponseListFederateCaGroupAssociation
from ..types.api_response_list_federate_group_association import ApiResponseListFederateGroupAssociation
from ..types.api_response_list_outbound_group_hop_limit import ApiResponseListOutboundGroupHopLimit
from ..types.api_response_list_string import ApiResponseListString
from ..types.api_response_map_string_string import ApiResponseMapStringString
from ..types.api_response_sorted_set_federate import ApiResponseSortedSetFederate
from ..types.api_response_sorted_set_outgoing_connection_summary import ApiResponseSortedSetOutgoingConnectionSummary
from ..types.api_response_sorted_set_remote_contact import ApiResponseSortedSetRemoteContact
from ..types.api_response_string import ApiResponseString
from ..types.federate_ca_group_association_direction import FederateCaGroupAssociationDirection
from ..types.federate_group_association_direction import FederateGroupAssociationDirection
from ..types.federation_outgoing import FederationOutgoing
from ..types.mission import Mission
from ..types.outbound_group_hop_limit import OutboundGroupHopLimit
from .types.remove_federate_ca_group_request_direction import RemoveFederateCaGroupRequestDirection
from .types.remove_federate_group_request_direction import RemoveFederateGroupRequestDirection
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFederationApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_outgoing_connections(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseSortedSetOutgoingConnectionSummary]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSortedSetOutgoingConnectionSummary]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/outgoingconnections",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSortedSetOutgoingConnectionSummary,
                    parse_obj_as(
                        type_=ApiResponseSortedSetOutgoingConnectionSummary,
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

    def create_outgoing_connection(
        self,
        *,
        display_name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        protocol_version: typing.Optional[int] = OMIT,
        reconnect_interval: typing.Optional[int] = OMIT,
        filter: typing.Optional[str] = OMIT,
        max_frame_size: typing.Optional[int] = OMIT,
        fallback: typing.Optional[str] = OMIT,
        max_retries: typing.Optional[int] = OMIT,
        unlimited_retries: typing.Optional[bool] = OMIT,
        connection_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseFederationOutgoing]:
        """
        Parameters
        ----------
        display_name : typing.Optional[str]

        address : typing.Optional[str]

        port : typing.Optional[int]

        enabled : typing.Optional[bool]

        protocol_version : typing.Optional[int]

        reconnect_interval : typing.Optional[int]

        filter : typing.Optional[str]

        max_frame_size : typing.Optional[int]

        fallback : typing.Optional[str]

        max_retries : typing.Optional[int]

        unlimited_retries : typing.Optional[bool]

        connection_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseFederationOutgoing]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/outgoingconnections",
            method="POST",
            json={
                "displayName": display_name,
                "address": address,
                "port": port,
                "enabled": enabled,
                "protocolVersion": protocol_version,
                "reconnectInterval": reconnect_interval,
                "filter": filter,
                "maxFrameSize": max_frame_size,
                "fallback": fallback,
                "maxRetries": max_retries,
                "unlimitedRetries": unlimited_retries,
                "connectionToken": connection_token,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseFederationOutgoing,
                    parse_obj_as(
                        type_=ApiResponseFederationOutgoing,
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

    def update_outgoing_connection(
        self, *, request: typing.Dict[str, FederationOutgoing], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseFederationOutgoing]:
        """
        Parameters
        ----------
        request : typing.Dict[str, FederationOutgoing]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseFederationOutgoing]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/outgoingconnections",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Dict[str, FederationOutgoing], direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseFederationOutgoing,
                    parse_obj_as(
                        type_=ApiResponseFederationOutgoing,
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

    def update_federate_missions(
        self,
        federate_id: str,
        *,
        mission_federate_default: typing.Optional[bool] = OMIT,
        missions: typing.Optional[typing.Sequence[Mission]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseFederateMissionPerConnectionSettings]:
        """
        Parameters
        ----------
        federate_id : str

        mission_federate_default : typing.Optional[bool]

        missions : typing.Optional[typing.Sequence[Mission]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseFederateMissionPerConnectionSettings]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federatemissions/{encode_path_param(federate_id)}",
            method="PUT",
            json={
                "missionFederateDefault": mission_federate_default,
                "missions": convert_and_respect_annotation_metadata(
                    object_=missions, annotation=typing.Sequence[Mission], direction="write"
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
                _data = typing.cast(
                    ApiResponseFederateMissionPerConnectionSettings,
                    parse_obj_as(
                        type_=ApiResponseFederateMissionPerConnectionSettings,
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

    def update_federate_details(
        self,
        *,
        inbound_group_mapping: typing.Optional[typing.Sequence[str]] = OMIT,
        inbound_group: typing.Optional[typing.Sequence[str]] = OMIT,
        outbound_group: typing.Optional[typing.Sequence[str]] = OMIT,
        mission_federate_default: typing.Optional[bool] = OMIT,
        mission: typing.Optional[typing.Sequence[Mission]] = OMIT,
        outbound_group_hop_limit: typing.Optional[typing.Sequence[OutboundGroupHopLimit]] = OMIT,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        share_alerts: typing.Optional[bool] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        federated_group_mapping: typing.Optional[bool] = OMIT,
        automatic_group_mapping: typing.Optional[bool] = OMIT,
        max_hops: typing.Optional[int] = OMIT,
        use_group_hop_limiting: typing.Optional[bool] = OMIT,
        fallback_when_no_group_mappings: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseFederate]:
        """
        Parameters
        ----------
        inbound_group_mapping : typing.Optional[typing.Sequence[str]]

        inbound_group : typing.Optional[typing.Sequence[str]]

        outbound_group : typing.Optional[typing.Sequence[str]]

        mission_federate_default : typing.Optional[bool]

        mission : typing.Optional[typing.Sequence[Mission]]

        outbound_group_hop_limit : typing.Optional[typing.Sequence[OutboundGroupHopLimit]]

        id : typing.Optional[str]

        name : typing.Optional[str]

        notes : typing.Optional[str]

        share_alerts : typing.Optional[bool]

        archive : typing.Optional[bool]

        federated_group_mapping : typing.Optional[bool]

        automatic_group_mapping : typing.Optional[bool]

        max_hops : typing.Optional[int]

        use_group_hop_limiting : typing.Optional[bool]

        fallback_when_no_group_mappings : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseFederate]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/federatedetails",
            method="PUT",
            json={
                "inboundGroupMapping": inbound_group_mapping,
                "inboundGroup": inbound_group,
                "outboundGroup": outbound_group,
                "missionFederateDefault": mission_federate_default,
                "mission": convert_and_respect_annotation_metadata(
                    object_=mission, annotation=typing.Sequence[Mission], direction="write"
                ),
                "outboundGroupHopLimit": convert_and_respect_annotation_metadata(
                    object_=outbound_group_hop_limit,
                    annotation=typing.Sequence[OutboundGroupHopLimit],
                    direction="write",
                ),
                "id": id,
                "name": name,
                "notes": notes,
                "shareAlerts": share_alerts,
                "archive": archive,
                "federatedGroupMapping": federated_group_mapping,
                "automaticGroupMapping": automatic_group_mapping,
                "maxHops": max_hops,
                "useGroupHopLimiting": use_group_hop_limiting,
                "fallbackWhenNoGroupMappings": fallback_when_no_group_mappings,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseFederate,
                    parse_obj_as(
                        type_=ApiResponseFederate,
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

    def get_connection_status(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseConnectionStatus]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseConnectionStatus]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/outgoingconnectionstatus/{encode_path_param(name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseConnectionStatus,
                    parse_obj_as(
                        type_=ApiResponseConnectionStatus,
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

    def change_connection_status(
        self, name: str, *, new_status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        name : str

        new_status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseBoolean]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/outgoingconnectionstatus/{encode_path_param(name)}",
            method="POST",
            params={
                "newStatus": new_status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    def get_federate_groups_map(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseMapStringString]:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMapStringString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federategroupsmap/{encode_path_param(federate_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMapStringString,
                    parse_obj_as(
                        type_=ApiResponseMapStringString,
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

    def add_federate_group_map(
        self,
        federate_id: str,
        *,
        remote_group: str,
        local_group: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        federate_id : str

        remote_group : str

        local_group : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federategroupsmap/{encode_path_param(federate_id)}",
            method="POST",
            params={
                "remoteGroup": remote_group,
                "localGroup": local_group,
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

    def remove_federate_group_map(
        self,
        federate_id: str,
        *,
        remote_group: str,
        local_group: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        federate_id : str

        remote_group : str

        local_group : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federategroupsmap/{encode_path_param(federate_id)}",
            method="DELETE",
            params={
                "remoteGroup": remote_group,
                "localGroup": local_group,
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

    def add_federate_group(
        self,
        *,
        group: typing.Optional[str] = OMIT,
        direction: typing.Optional[FederateGroupAssociationDirection] = OMIT,
        federate_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        group : typing.Optional[str]

        direction : typing.Optional[FederateGroupAssociationDirection]

        federate_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/federategroups",
            method="POST",
            json={
                "group": group,
                "direction": direction,
                "federateId": federate_id,
            },
            request_options=request_options,
            omit=OMIT,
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

    def save_federate_group_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/federategroupconfig",
            method="POST",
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

    def get_federate_certificates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListCertificateSummary]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListCertificateSummary]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/federatecertificates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListCertificateSummary,
                    parse_obj_as(
                        type_=ApiResponseListCertificateSummary,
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

    def save_federate_certificate_ca(
        self, *, file: bytes, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        file : bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/federatecertificates",
            method="POST",
            json={
                "file": file,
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

    def set_federate_ca_hops(
        self,
        *,
        ca_id: typing.Optional[str] = OMIT,
        max_hops: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        ca_id : typing.Optional[str]

        max_hops : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/federatecahops",
            method="POST",
            json={
                "caId": ca_id,
                "maxHops": max_hops,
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

    def add_federate_ca_group(
        self,
        *,
        ca_id: typing.Optional[str] = OMIT,
        group: typing.Optional[str] = OMIT,
        direction: typing.Optional[FederateCaGroupAssociationDirection] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        ca_id : typing.Optional[str]

        group : typing.Optional[str]

        direction : typing.Optional[FederateCaGroupAssociationDirection]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/federatecagroups",
            method="POST",
            json={
                "caId": ca_id,
                "group": group,
                "direction": direction,
            },
            request_options=request_options,
            omit=OMIT,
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

    def get_federate_outbound_groups_hop_limits(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListOutboundGroupHopLimit]:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListOutboundGroupHopLimit]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federate-outbound-groups-hop-limit/{encode_path_param(federate_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListOutboundGroupHopLimit,
                    parse_obj_as(
                        type_=ApiResponseListOutboundGroupHopLimit,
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

    def add_federate_outbound_groups_hop_limit(
        self,
        federate_id: str,
        *,
        request: typing.Dict[str, typing.Dict[str, typing.Any]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        federate_id : str

        request : typing.Dict[str, typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federate-outbound-groups-hop-limit/{encode_path_param(federate_id)}",
            method="POST",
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

    def remove_federate_outbound_groups_hop_limit(
        self, federate_id: str, *, group: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        federate_id : str

        group : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federate-outbound-groups-hop-limit/{encode_path_param(federate_id)}",
            method="DELETE",
            params={
                "group": group,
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

    def get_outgoing_connection(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseFederationOutgoing]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseFederationOutgoing]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/outgoingconnections/{encode_path_param(name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseFederationOutgoing,
                    parse_obj_as(
                        type_=ApiResponseFederationOutgoing,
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

    def delete_outgoing_connection(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseBoolean]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/outgoingconnections/{encode_path_param(name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    def get_num(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[int]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[int]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/fednum",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    int,
                    parse_obj_as(
                        type_=int,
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

    def get_federates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseSortedSetFederate]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSortedSetFederate]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/federates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSortedSetFederate,
                    parse_obj_as(
                        type_=ApiResponseSortedSetFederate,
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

    def get_federate_remote_groups(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federateremotegroups/{encode_path_param(federate_id)}",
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

    def get_federate_groups(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListFederateGroupAssociation]:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListFederateGroupAssociation]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federategroups/{encode_path_param(federate_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListFederateGroupAssociation,
                    parse_obj_as(
                        type_=ApiResponseListFederateGroupAssociation,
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

    def remove_federate_group(
        self,
        federate_id: str,
        *,
        group: str,
        direction: RemoveFederateGroupRequestDirection,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        federate_id : str

        group : str

        direction : RemoveFederateGroupRequestDirection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federategroups/{encode_path_param(federate_id)}",
            method="DELETE",
            params={
                "group": group,
                "direction": direction,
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

    def get_federate_details(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseFederate]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseFederate]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federatedetails/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseFederate,
                    parse_obj_as(
                        type_=ApiResponseFederate,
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

    def get_federate_contacts(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseSortedSetRemoteContact]:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseSortedSetRemoteContact]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federatecontacts/{encode_path_param(federate_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSortedSetRemoteContact,
                    parse_obj_as(
                        type_=ApiResponseSortedSetRemoteContact,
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

    def get_federate_ca_groups(
        self, ca_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListFederateCaGroupAssociation]:
        """
        Parameters
        ----------
        ca_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListFederateCaGroupAssociation]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federatecagroups/{encode_path_param(ca_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListFederateCaGroupAssociation,
                    parse_obj_as(
                        type_=ApiResponseListFederateCaGroupAssociation,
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

    def remove_federate_ca_group(
        self,
        ca_id: str,
        *,
        group: str,
        direction: RemoveFederateCaGroupRequestDirection,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        ca_id : str

        group : str

        direction : RemoveFederateCaGroupRequestDirection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federatecagroups/{encode_path_param(ca_id)}",
            method="DELETE",
            params={
                "group": group,
                "direction": direction,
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

    def clear_disruption_data(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/clearFederationEvents",
            method="GET",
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

    def get_active_connections(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseListConnectionInfoSummary]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseListConnectionInfoSummary]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/activeconnections",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListConnectionInfoSummary,
                    parse_obj_as(
                        type_=ApiResponseListConnectionInfoSummary,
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

    def delete_federate(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseBoolean]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federatedetails/{encode_path_param(federate_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    def delete_federate_certificate_ca(
        self, fingerprint: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        fingerprint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/federatecertificates/{encode_path_param(fingerprint)}",
            method="DELETE",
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


class AsyncRawFederationApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_outgoing_connections(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseSortedSetOutgoingConnectionSummary]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSortedSetOutgoingConnectionSummary]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/outgoingconnections",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSortedSetOutgoingConnectionSummary,
                    parse_obj_as(
                        type_=ApiResponseSortedSetOutgoingConnectionSummary,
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

    async def create_outgoing_connection(
        self,
        *,
        display_name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        port: typing.Optional[int] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        protocol_version: typing.Optional[int] = OMIT,
        reconnect_interval: typing.Optional[int] = OMIT,
        filter: typing.Optional[str] = OMIT,
        max_frame_size: typing.Optional[int] = OMIT,
        fallback: typing.Optional[str] = OMIT,
        max_retries: typing.Optional[int] = OMIT,
        unlimited_retries: typing.Optional[bool] = OMIT,
        connection_token: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseFederationOutgoing]:
        """
        Parameters
        ----------
        display_name : typing.Optional[str]

        address : typing.Optional[str]

        port : typing.Optional[int]

        enabled : typing.Optional[bool]

        protocol_version : typing.Optional[int]

        reconnect_interval : typing.Optional[int]

        filter : typing.Optional[str]

        max_frame_size : typing.Optional[int]

        fallback : typing.Optional[str]

        max_retries : typing.Optional[int]

        unlimited_retries : typing.Optional[bool]

        connection_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseFederationOutgoing]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/outgoingconnections",
            method="POST",
            json={
                "displayName": display_name,
                "address": address,
                "port": port,
                "enabled": enabled,
                "protocolVersion": protocol_version,
                "reconnectInterval": reconnect_interval,
                "filter": filter,
                "maxFrameSize": max_frame_size,
                "fallback": fallback,
                "maxRetries": max_retries,
                "unlimitedRetries": unlimited_retries,
                "connectionToken": connection_token,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseFederationOutgoing,
                    parse_obj_as(
                        type_=ApiResponseFederationOutgoing,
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

    async def update_outgoing_connection(
        self, *, request: typing.Dict[str, FederationOutgoing], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseFederationOutgoing]:
        """
        Parameters
        ----------
        request : typing.Dict[str, FederationOutgoing]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseFederationOutgoing]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/outgoingconnections",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Dict[str, FederationOutgoing], direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseFederationOutgoing,
                    parse_obj_as(
                        type_=ApiResponseFederationOutgoing,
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

    async def update_federate_missions(
        self,
        federate_id: str,
        *,
        mission_federate_default: typing.Optional[bool] = OMIT,
        missions: typing.Optional[typing.Sequence[Mission]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseFederateMissionPerConnectionSettings]:
        """
        Parameters
        ----------
        federate_id : str

        mission_federate_default : typing.Optional[bool]

        missions : typing.Optional[typing.Sequence[Mission]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseFederateMissionPerConnectionSettings]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federatemissions/{encode_path_param(federate_id)}",
            method="PUT",
            json={
                "missionFederateDefault": mission_federate_default,
                "missions": convert_and_respect_annotation_metadata(
                    object_=missions, annotation=typing.Sequence[Mission], direction="write"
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
                _data = typing.cast(
                    ApiResponseFederateMissionPerConnectionSettings,
                    parse_obj_as(
                        type_=ApiResponseFederateMissionPerConnectionSettings,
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

    async def update_federate_details(
        self,
        *,
        inbound_group_mapping: typing.Optional[typing.Sequence[str]] = OMIT,
        inbound_group: typing.Optional[typing.Sequence[str]] = OMIT,
        outbound_group: typing.Optional[typing.Sequence[str]] = OMIT,
        mission_federate_default: typing.Optional[bool] = OMIT,
        mission: typing.Optional[typing.Sequence[Mission]] = OMIT,
        outbound_group_hop_limit: typing.Optional[typing.Sequence[OutboundGroupHopLimit]] = OMIT,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        share_alerts: typing.Optional[bool] = OMIT,
        archive: typing.Optional[bool] = OMIT,
        federated_group_mapping: typing.Optional[bool] = OMIT,
        automatic_group_mapping: typing.Optional[bool] = OMIT,
        max_hops: typing.Optional[int] = OMIT,
        use_group_hop_limiting: typing.Optional[bool] = OMIT,
        fallback_when_no_group_mappings: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseFederate]:
        """
        Parameters
        ----------
        inbound_group_mapping : typing.Optional[typing.Sequence[str]]

        inbound_group : typing.Optional[typing.Sequence[str]]

        outbound_group : typing.Optional[typing.Sequence[str]]

        mission_federate_default : typing.Optional[bool]

        mission : typing.Optional[typing.Sequence[Mission]]

        outbound_group_hop_limit : typing.Optional[typing.Sequence[OutboundGroupHopLimit]]

        id : typing.Optional[str]

        name : typing.Optional[str]

        notes : typing.Optional[str]

        share_alerts : typing.Optional[bool]

        archive : typing.Optional[bool]

        federated_group_mapping : typing.Optional[bool]

        automatic_group_mapping : typing.Optional[bool]

        max_hops : typing.Optional[int]

        use_group_hop_limiting : typing.Optional[bool]

        fallback_when_no_group_mappings : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseFederate]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/federatedetails",
            method="PUT",
            json={
                "inboundGroupMapping": inbound_group_mapping,
                "inboundGroup": inbound_group,
                "outboundGroup": outbound_group,
                "missionFederateDefault": mission_federate_default,
                "mission": convert_and_respect_annotation_metadata(
                    object_=mission, annotation=typing.Sequence[Mission], direction="write"
                ),
                "outboundGroupHopLimit": convert_and_respect_annotation_metadata(
                    object_=outbound_group_hop_limit,
                    annotation=typing.Sequence[OutboundGroupHopLimit],
                    direction="write",
                ),
                "id": id,
                "name": name,
                "notes": notes,
                "shareAlerts": share_alerts,
                "archive": archive,
                "federatedGroupMapping": federated_group_mapping,
                "automaticGroupMapping": automatic_group_mapping,
                "maxHops": max_hops,
                "useGroupHopLimiting": use_group_hop_limiting,
                "fallbackWhenNoGroupMappings": fallback_when_no_group_mappings,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseFederate,
                    parse_obj_as(
                        type_=ApiResponseFederate,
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

    async def get_connection_status(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseConnectionStatus]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseConnectionStatus]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/outgoingconnectionstatus/{encode_path_param(name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseConnectionStatus,
                    parse_obj_as(
                        type_=ApiResponseConnectionStatus,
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

    async def change_connection_status(
        self, name: str, *, new_status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        name : str

        new_status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseBoolean]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/outgoingconnectionstatus/{encode_path_param(name)}",
            method="POST",
            params={
                "newStatus": new_status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    async def get_federate_groups_map(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseMapStringString]:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMapStringString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federategroupsmap/{encode_path_param(federate_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMapStringString,
                    parse_obj_as(
                        type_=ApiResponseMapStringString,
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

    async def add_federate_group_map(
        self,
        federate_id: str,
        *,
        remote_group: str,
        local_group: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        federate_id : str

        remote_group : str

        local_group : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federategroupsmap/{encode_path_param(federate_id)}",
            method="POST",
            params={
                "remoteGroup": remote_group,
                "localGroup": local_group,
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

    async def remove_federate_group_map(
        self,
        federate_id: str,
        *,
        remote_group: str,
        local_group: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        federate_id : str

        remote_group : str

        local_group : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federategroupsmap/{encode_path_param(federate_id)}",
            method="DELETE",
            params={
                "remoteGroup": remote_group,
                "localGroup": local_group,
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

    async def add_federate_group(
        self,
        *,
        group: typing.Optional[str] = OMIT,
        direction: typing.Optional[FederateGroupAssociationDirection] = OMIT,
        federate_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        group : typing.Optional[str]

        direction : typing.Optional[FederateGroupAssociationDirection]

        federate_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/federategroups",
            method="POST",
            json={
                "group": group,
                "direction": direction,
                "federateId": federate_id,
            },
            request_options=request_options,
            omit=OMIT,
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

    async def save_federate_group_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/federategroupconfig",
            method="POST",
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

    async def get_federate_certificates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListCertificateSummary]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListCertificateSummary]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/federatecertificates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListCertificateSummary,
                    parse_obj_as(
                        type_=ApiResponseListCertificateSummary,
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

    async def save_federate_certificate_ca(
        self, *, file: bytes, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        file : bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/federatecertificates",
            method="POST",
            json={
                "file": file,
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

    async def set_federate_ca_hops(
        self,
        *,
        ca_id: typing.Optional[str] = OMIT,
        max_hops: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        ca_id : typing.Optional[str]

        max_hops : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/federatecahops",
            method="POST",
            json={
                "caId": ca_id,
                "maxHops": max_hops,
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

    async def add_federate_ca_group(
        self,
        *,
        ca_id: typing.Optional[str] = OMIT,
        group: typing.Optional[str] = OMIT,
        direction: typing.Optional[FederateCaGroupAssociationDirection] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        ca_id : typing.Optional[str]

        group : typing.Optional[str]

        direction : typing.Optional[FederateCaGroupAssociationDirection]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/federatecagroups",
            method="POST",
            json={
                "caId": ca_id,
                "group": group,
                "direction": direction,
            },
            request_options=request_options,
            omit=OMIT,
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

    async def get_federate_outbound_groups_hop_limits(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListOutboundGroupHopLimit]:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListOutboundGroupHopLimit]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federate-outbound-groups-hop-limit/{encode_path_param(federate_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListOutboundGroupHopLimit,
                    parse_obj_as(
                        type_=ApiResponseListOutboundGroupHopLimit,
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

    async def add_federate_outbound_groups_hop_limit(
        self,
        federate_id: str,
        *,
        request: typing.Dict[str, typing.Dict[str, typing.Any]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        federate_id : str

        request : typing.Dict[str, typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federate-outbound-groups-hop-limit/{encode_path_param(federate_id)}",
            method="POST",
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

    async def remove_federate_outbound_groups_hop_limit(
        self, federate_id: str, *, group: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        federate_id : str

        group : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federate-outbound-groups-hop-limit/{encode_path_param(federate_id)}",
            method="DELETE",
            params={
                "group": group,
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

    async def get_outgoing_connection(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseFederationOutgoing]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseFederationOutgoing]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/outgoingconnections/{encode_path_param(name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseFederationOutgoing,
                    parse_obj_as(
                        type_=ApiResponseFederationOutgoing,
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

    async def delete_outgoing_connection(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseBoolean]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/outgoingconnections/{encode_path_param(name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    async def get_num(self, *, request_options: typing.Optional[RequestOptions] = None) -> AsyncHttpResponse[int]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[int]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/fednum",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    int,
                    parse_obj_as(
                        type_=int,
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

    async def get_federates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseSortedSetFederate]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSortedSetFederate]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/federates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSortedSetFederate,
                    parse_obj_as(
                        type_=ApiResponseSortedSetFederate,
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

    async def get_federate_remote_groups(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListString]:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federateremotegroups/{encode_path_param(federate_id)}",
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

    async def get_federate_groups(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListFederateGroupAssociation]:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListFederateGroupAssociation]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federategroups/{encode_path_param(federate_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListFederateGroupAssociation,
                    parse_obj_as(
                        type_=ApiResponseListFederateGroupAssociation,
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

    async def remove_federate_group(
        self,
        federate_id: str,
        *,
        group: str,
        direction: RemoveFederateGroupRequestDirection,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        federate_id : str

        group : str

        direction : RemoveFederateGroupRequestDirection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federategroups/{encode_path_param(federate_id)}",
            method="DELETE",
            params={
                "group": group,
                "direction": direction,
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

    async def get_federate_details(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseFederate]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseFederate]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federatedetails/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseFederate,
                    parse_obj_as(
                        type_=ApiResponseFederate,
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

    async def get_federate_contacts(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseSortedSetRemoteContact]:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseSortedSetRemoteContact]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federatecontacts/{encode_path_param(federate_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseSortedSetRemoteContact,
                    parse_obj_as(
                        type_=ApiResponseSortedSetRemoteContact,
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

    async def get_federate_ca_groups(
        self, ca_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListFederateCaGroupAssociation]:
        """
        Parameters
        ----------
        ca_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListFederateCaGroupAssociation]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federatecagroups/{encode_path_param(ca_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListFederateCaGroupAssociation,
                    parse_obj_as(
                        type_=ApiResponseListFederateCaGroupAssociation,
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

    async def remove_federate_ca_group(
        self,
        ca_id: str,
        *,
        group: str,
        direction: RemoveFederateCaGroupRequestDirection,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        ca_id : str

        group : str

        direction : RemoveFederateCaGroupRequestDirection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federatecagroups/{encode_path_param(ca_id)}",
            method="DELETE",
            params={
                "group": group,
                "direction": direction,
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

    async def clear_disruption_data(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/clearFederationEvents",
            method="GET",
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

    async def get_active_connections(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseListConnectionInfoSummary]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseListConnectionInfoSummary]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/activeconnections",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseListConnectionInfoSummary,
                    parse_obj_as(
                        type_=ApiResponseListConnectionInfoSummary,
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

    async def delete_federate(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseBoolean]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federatedetails/{encode_path_param(federate_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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

    async def delete_federate_certificate_ca(
        self, fingerprint: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        fingerprint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/federatecertificates/{encode_path_param(fingerprint)}",
            method="DELETE",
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
