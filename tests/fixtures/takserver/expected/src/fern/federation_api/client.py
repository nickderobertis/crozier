

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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
from .raw_client import AsyncRawFederationApiClient, RawFederationApiClient
from .types.remove_federate_ca_group_request_direction import RemoveFederateCaGroupRequestDirection
from .types.remove_federate_group_request_direction import RemoveFederateGroupRequestDirection


OMIT = typing.cast(typing.Any, ...)


class FederationApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFederationApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFederationApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFederationApiClient
        """
        return self._raw_client

    def get_outgoing_connections(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSortedSetOutgoingConnectionSummary:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSortedSetOutgoingConnectionSummary
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.get_outgoing_connections()
        """
        _response = self._raw_client.get_outgoing_connections(request_options=request_options)
        return _response.data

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
    ) -> ApiResponseFederationOutgoing:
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
        ApiResponseFederationOutgoing
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.create_outgoing_connection()
        """
        _response = self._raw_client.create_outgoing_connection(
            display_name=display_name,
            address=address,
            port=port,
            enabled=enabled,
            protocol_version=protocol_version,
            reconnect_interval=reconnect_interval,
            filter=filter,
            max_frame_size=max_frame_size,
            fallback=fallback,
            max_retries=max_retries,
            unlimited_retries=unlimited_retries,
            connection_token=connection_token,
            request_options=request_options,
        )
        return _response.data

    def update_outgoing_connection(
        self, *, request: typing.Dict[str, FederationOutgoing], request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseFederationOutgoing:
        """
        Parameters
        ----------
        request : typing.Dict[str, FederationOutgoing]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseFederationOutgoing
            OK

        Examples
        --------
        from fern import FederationOutgoing, FernApi

        client = FernApi()
        client.federation_api.update_outgoing_connection(
            request={"key": FederationOutgoing()},
        )
        """
        _response = self._raw_client.update_outgoing_connection(request=request, request_options=request_options)
        return _response.data

    def update_federate_missions(
        self,
        federate_id: str,
        *,
        mission_federate_default: typing.Optional[bool] = OMIT,
        missions: typing.Optional[typing.Sequence[Mission]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseFederateMissionPerConnectionSettings:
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
        ApiResponseFederateMissionPerConnectionSettings
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.update_federate_missions(
            federate_id="federateId",
        )
        """
        _response = self._raw_client.update_federate_missions(
            federate_id,
            mission_federate_default=mission_federate_default,
            missions=missions,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseFederate:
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
        ApiResponseFederate
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.update_federate_details()
        """
        _response = self._raw_client.update_federate_details(
            inbound_group_mapping=inbound_group_mapping,
            inbound_group=inbound_group,
            outbound_group=outbound_group,
            mission_federate_default=mission_federate_default,
            mission=mission,
            outbound_group_hop_limit=outbound_group_hop_limit,
            id=id,
            name=name,
            notes=notes,
            share_alerts=share_alerts,
            archive=archive,
            federated_group_mapping=federated_group_mapping,
            automatic_group_mapping=automatic_group_mapping,
            max_hops=max_hops,
            use_group_hop_limiting=use_group_hop_limiting,
            fallback_when_no_group_mappings=fallback_when_no_group_mappings,
            request_options=request_options,
        )
        return _response.data

    def get_connection_status(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseConnectionStatus:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseConnectionStatus
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.get_connection_status(
            name="name",
        )
        """
        _response = self._raw_client.get_connection_status(name, request_options=request_options)
        return _response.data

    def change_connection_status(
        self, name: str, *, new_status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        name : str

        new_status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.change_connection_status(
            name="name",
            new_status=True,
        )
        """
        _response = self._raw_client.change_connection_status(
            name, new_status=new_status, request_options=request_options
        )
        return _response.data

    def get_federate_groups_map(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMapStringString:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapStringString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.get_federate_groups_map(
            federate_id="federateId",
        )
        """
        _response = self._raw_client.get_federate_groups_map(federate_id, request_options=request_options)
        return _response.data

    def add_federate_group_map(
        self,
        federate_id: str,
        *,
        remote_group: str,
        local_group: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.add_federate_group_map(
            federate_id="federateId",
            remote_group="remoteGroup",
            local_group="localGroup",
        )
        """
        _response = self._raw_client.add_federate_group_map(
            federate_id, remote_group=remote_group, local_group=local_group, request_options=request_options
        )
        return _response.data

    def remove_federate_group_map(
        self,
        federate_id: str,
        *,
        remote_group: str,
        local_group: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.remove_federate_group_map(
            federate_id="federateId",
            remote_group="remoteGroup",
            local_group="localGroup",
        )
        """
        _response = self._raw_client.remove_federate_group_map(
            federate_id, remote_group=remote_group, local_group=local_group, request_options=request_options
        )
        return _response.data

    def add_federate_group(
        self,
        *,
        group: typing.Optional[str] = OMIT,
        direction: typing.Optional[FederateGroupAssociationDirection] = OMIT,
        federate_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.add_federate_group()
        """
        _response = self._raw_client.add_federate_group(
            group=group, direction=direction, federate_id=federate_id, request_options=request_options
        )
        return _response.data

    def save_federate_group_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.save_federate_group_configuration()
        """
        _response = self._raw_client.save_federate_group_configuration(request_options=request_options)
        return _response.data

    def get_federate_certificates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListCertificateSummary:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListCertificateSummary
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.get_federate_certificates()
        """
        _response = self._raw_client.get_federate_certificates(request_options=request_options)
        return _response.data

    def save_federate_certificate_ca(
        self, *, file: bytes, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        file : bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.save_federate_certificate_ca(
            file="file",
        )
        """
        _response = self._raw_client.save_federate_certificate_ca(file=file, request_options=request_options)
        return _response.data

    def set_federate_ca_hops(
        self,
        *,
        ca_id: typing.Optional[str] = OMIT,
        max_hops: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        ca_id : typing.Optional[str]

        max_hops : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.set_federate_ca_hops()
        """
        _response = self._raw_client.set_federate_ca_hops(
            ca_id=ca_id, max_hops=max_hops, request_options=request_options
        )
        return _response.data

    def add_federate_ca_group(
        self,
        *,
        ca_id: typing.Optional[str] = OMIT,
        group: typing.Optional[str] = OMIT,
        direction: typing.Optional[FederateCaGroupAssociationDirection] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.add_federate_ca_group()
        """
        _response = self._raw_client.add_federate_ca_group(
            ca_id=ca_id, group=group, direction=direction, request_options=request_options
        )
        return _response.data

    def get_federate_outbound_groups_hop_limits(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListOutboundGroupHopLimit:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListOutboundGroupHopLimit
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.get_federate_outbound_groups_hop_limits(
            federate_id="federateId",
        )
        """
        _response = self._raw_client.get_federate_outbound_groups_hop_limits(
            federate_id, request_options=request_options
        )
        return _response.data

    def add_federate_outbound_groups_hop_limit(
        self,
        federate_id: str,
        *,
        request: typing.Dict[str, typing.Dict[str, typing.Any]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        federate_id : str

        request : typing.Dict[str, typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.add_federate_outbound_groups_hop_limit(
            federate_id="federateId",
            request={"key": {"key": "value"}},
        )
        """
        _response = self._raw_client.add_federate_outbound_groups_hop_limit(
            federate_id, request=request, request_options=request_options
        )
        return _response.data

    def remove_federate_outbound_groups_hop_limit(
        self, federate_id: str, *, group: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        federate_id : str

        group : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.remove_federate_outbound_groups_hop_limit(
            federate_id="federateId",
            group="group",
        )
        """
        _response = self._raw_client.remove_federate_outbound_groups_hop_limit(
            federate_id, group=group, request_options=request_options
        )
        return _response.data

    def get_outgoing_connection(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseFederationOutgoing:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseFederationOutgoing
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.get_outgoing_connection(
            name="name",
        )
        """
        _response = self._raw_client.get_outgoing_connection(name, request_options=request_options)
        return _response.data

    def delete_outgoing_connection(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.delete_outgoing_connection(
            name="name",
        )
        """
        _response = self._raw_client.delete_outgoing_connection(name, request_options=request_options)
        return _response.data

    def get_num(self, *, request_options: typing.Optional[RequestOptions] = None) -> int:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        int
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.get_num()
        """
        _response = self._raw_client.get_num(request_options=request_options)
        return _response.data

    def get_federates(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseSortedSetFederate:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSortedSetFederate
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.get_federates()
        """
        _response = self._raw_client.get_federates(request_options=request_options)
        return _response.data

    def get_federate_remote_groups(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        federate_id : str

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
        client.federation_api.get_federate_remote_groups(
            federate_id="federateId",
        )
        """
        _response = self._raw_client.get_federate_remote_groups(federate_id, request_options=request_options)
        return _response.data

    def get_federate_groups(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListFederateGroupAssociation:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListFederateGroupAssociation
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.get_federate_groups(
            federate_id="federateId",
        )
        """
        _response = self._raw_client.get_federate_groups(federate_id, request_options=request_options)
        return _response.data

    def remove_federate_group(
        self,
        federate_id: str,
        *,
        group: str,
        direction: RemoveFederateGroupRequestDirection,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        from fern.federation_api import RemoveFederateGroupRequestDirection

        from fern import FernApi

        client = FernApi()
        client.federation_api.remove_federate_group(
            federate_id="federateId",
            group="group",
            direction=RemoveFederateGroupRequestDirection.INBOUND,
        )
        """
        _response = self._raw_client.remove_federate_group(
            federate_id, group=group, direction=direction, request_options=request_options
        )
        return _response.data

    def get_federate_details(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseFederate:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseFederate
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.get_federate_details(
            id="id",
        )
        """
        _response = self._raw_client.get_federate_details(id, request_options=request_options)
        return _response.data

    def get_federate_contacts(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSortedSetRemoteContact:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSortedSetRemoteContact
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.get_federate_contacts(
            federate_id="federateId",
        )
        """
        _response = self._raw_client.get_federate_contacts(federate_id, request_options=request_options)
        return _response.data

    def get_federate_ca_groups(
        self, ca_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListFederateCaGroupAssociation:
        """
        Parameters
        ----------
        ca_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListFederateCaGroupAssociation
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.get_federate_ca_groups(
            ca_id="caId",
        )
        """
        _response = self._raw_client.get_federate_ca_groups(ca_id, request_options=request_options)
        return _response.data

    def remove_federate_ca_group(
        self,
        ca_id: str,
        *,
        group: str,
        direction: RemoveFederateCaGroupRequestDirection,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        from fern.federation_api import RemoveFederateCaGroupRequestDirection

        from fern import FernApi

        client = FernApi()
        client.federation_api.remove_federate_ca_group(
            ca_id="caId",
            group="group",
            direction=RemoveFederateCaGroupRequestDirection.INBOUND,
        )
        """
        _response = self._raw_client.remove_federate_ca_group(
            ca_id, group=group, direction=direction, request_options=request_options
        )
        return _response.data

    def clear_disruption_data(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.clear_disruption_data()
        """
        _response = self._raw_client.clear_disruption_data(request_options=request_options)
        return _response.data

    def get_active_connections(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListConnectionInfoSummary:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListConnectionInfoSummary
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.get_active_connections()
        """
        _response = self._raw_client.get_active_connections(request_options=request_options)
        return _response.data

    def delete_federate(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.delete_federate(
            federate_id="federateId",
        )
        """
        _response = self._raw_client.delete_federate(federate_id, request_options=request_options)
        return _response.data

    def delete_federate_certificate_ca(
        self, fingerprint: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        fingerprint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.federation_api.delete_federate_certificate_ca(
            fingerprint="fingerprint",
        )
        """
        _response = self._raw_client.delete_federate_certificate_ca(fingerprint, request_options=request_options)
        return _response.data


class AsyncFederationApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFederationApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFederationApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFederationApiClient
        """
        return self._raw_client

    async def get_outgoing_connections(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSortedSetOutgoingConnectionSummary:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSortedSetOutgoingConnectionSummary
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.get_outgoing_connections()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_outgoing_connections(request_options=request_options)
        return _response.data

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
    ) -> ApiResponseFederationOutgoing:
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
        ApiResponseFederationOutgoing
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.create_outgoing_connection()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_outgoing_connection(
            display_name=display_name,
            address=address,
            port=port,
            enabled=enabled,
            protocol_version=protocol_version,
            reconnect_interval=reconnect_interval,
            filter=filter,
            max_frame_size=max_frame_size,
            fallback=fallback,
            max_retries=max_retries,
            unlimited_retries=unlimited_retries,
            connection_token=connection_token,
            request_options=request_options,
        )
        return _response.data

    async def update_outgoing_connection(
        self, *, request: typing.Dict[str, FederationOutgoing], request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseFederationOutgoing:
        """
        Parameters
        ----------
        request : typing.Dict[str, FederationOutgoing]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseFederationOutgoing
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, FederationOutgoing

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.update_outgoing_connection(
                request={"key": FederationOutgoing()},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_outgoing_connection(request=request, request_options=request_options)
        return _response.data

    async def update_federate_missions(
        self,
        federate_id: str,
        *,
        mission_federate_default: typing.Optional[bool] = OMIT,
        missions: typing.Optional[typing.Sequence[Mission]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseFederateMissionPerConnectionSettings:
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
        ApiResponseFederateMissionPerConnectionSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.update_federate_missions(
                federate_id="federateId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_federate_missions(
            federate_id,
            mission_federate_default=mission_federate_default,
            missions=missions,
            request_options=request_options,
        )
        return _response.data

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
    ) -> ApiResponseFederate:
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
        ApiResponseFederate
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.update_federate_details()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_federate_details(
            inbound_group_mapping=inbound_group_mapping,
            inbound_group=inbound_group,
            outbound_group=outbound_group,
            mission_federate_default=mission_federate_default,
            mission=mission,
            outbound_group_hop_limit=outbound_group_hop_limit,
            id=id,
            name=name,
            notes=notes,
            share_alerts=share_alerts,
            archive=archive,
            federated_group_mapping=federated_group_mapping,
            automatic_group_mapping=automatic_group_mapping,
            max_hops=max_hops,
            use_group_hop_limiting=use_group_hop_limiting,
            fallback_when_no_group_mappings=fallback_when_no_group_mappings,
            request_options=request_options,
        )
        return _response.data

    async def get_connection_status(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseConnectionStatus:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseConnectionStatus
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.get_connection_status(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_connection_status(name, request_options=request_options)
        return _response.data

    async def change_connection_status(
        self, name: str, *, new_status: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        name : str

        new_status : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.change_connection_status(
                name="name",
                new_status=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_connection_status(
            name, new_status=new_status, request_options=request_options
        )
        return _response.data

    async def get_federate_groups_map(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMapStringString:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapStringString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.get_federate_groups_map(
                federate_id="federateId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_federate_groups_map(federate_id, request_options=request_options)
        return _response.data

    async def add_federate_group_map(
        self,
        federate_id: str,
        *,
        remote_group: str,
        local_group: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.add_federate_group_map(
                federate_id="federateId",
                remote_group="remoteGroup",
                local_group="localGroup",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_federate_group_map(
            federate_id, remote_group=remote_group, local_group=local_group, request_options=request_options
        )
        return _response.data

    async def remove_federate_group_map(
        self,
        federate_id: str,
        *,
        remote_group: str,
        local_group: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.remove_federate_group_map(
                federate_id="federateId",
                remote_group="remoteGroup",
                local_group="localGroup",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_federate_group_map(
            federate_id, remote_group=remote_group, local_group=local_group, request_options=request_options
        )
        return _response.data

    async def add_federate_group(
        self,
        *,
        group: typing.Optional[str] = OMIT,
        direction: typing.Optional[FederateGroupAssociationDirection] = OMIT,
        federate_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.add_federate_group()


        asyncio.run(main())
        """
        _response = await self._raw_client.add_federate_group(
            group=group, direction=direction, federate_id=federate_id, request_options=request_options
        )
        return _response.data

    async def save_federate_group_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.save_federate_group_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.save_federate_group_configuration(request_options=request_options)
        return _response.data

    async def get_federate_certificates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListCertificateSummary:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListCertificateSummary
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.get_federate_certificates()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_federate_certificates(request_options=request_options)
        return _response.data

    async def save_federate_certificate_ca(
        self, *, file: bytes, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        file : bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.save_federate_certificate_ca(
                file="file",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.save_federate_certificate_ca(file=file, request_options=request_options)
        return _response.data

    async def set_federate_ca_hops(
        self,
        *,
        ca_id: typing.Optional[str] = OMIT,
        max_hops: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        ca_id : typing.Optional[str]

        max_hops : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.set_federate_ca_hops()


        asyncio.run(main())
        """
        _response = await self._raw_client.set_federate_ca_hops(
            ca_id=ca_id, max_hops=max_hops, request_options=request_options
        )
        return _response.data

    async def add_federate_ca_group(
        self,
        *,
        ca_id: typing.Optional[str] = OMIT,
        group: typing.Optional[str] = OMIT,
        direction: typing.Optional[FederateCaGroupAssociationDirection] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.add_federate_ca_group()


        asyncio.run(main())
        """
        _response = await self._raw_client.add_federate_ca_group(
            ca_id=ca_id, group=group, direction=direction, request_options=request_options
        )
        return _response.data

    async def get_federate_outbound_groups_hop_limits(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListOutboundGroupHopLimit:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListOutboundGroupHopLimit
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.get_federate_outbound_groups_hop_limits(
                federate_id="federateId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_federate_outbound_groups_hop_limits(
            federate_id, request_options=request_options
        )
        return _response.data

    async def add_federate_outbound_groups_hop_limit(
        self,
        federate_id: str,
        *,
        request: typing.Dict[str, typing.Dict[str, typing.Any]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        federate_id : str

        request : typing.Dict[str, typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.add_federate_outbound_groups_hop_limit(
                federate_id="federateId",
                request={"key": {"key": "value"}},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_federate_outbound_groups_hop_limit(
            federate_id, request=request, request_options=request_options
        )
        return _response.data

    async def remove_federate_outbound_groups_hop_limit(
        self, federate_id: str, *, group: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        federate_id : str

        group : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.remove_federate_outbound_groups_hop_limit(
                federate_id="federateId",
                group="group",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_federate_outbound_groups_hop_limit(
            federate_id, group=group, request_options=request_options
        )
        return _response.data

    async def get_outgoing_connection(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseFederationOutgoing:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseFederationOutgoing
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.get_outgoing_connection(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_outgoing_connection(name, request_options=request_options)
        return _response.data

    async def delete_outgoing_connection(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.delete_outgoing_connection(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_outgoing_connection(name, request_options=request_options)
        return _response.data

    async def get_num(self, *, request_options: typing.Optional[RequestOptions] = None) -> int:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        int
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.get_num()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_num(request_options=request_options)
        return _response.data

    async def get_federates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSortedSetFederate:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSortedSetFederate
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.get_federates()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_federates(request_options=request_options)
        return _response.data

    async def get_federate_remote_groups(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListString:
        """
        Parameters
        ----------
        federate_id : str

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
            await client.federation_api.get_federate_remote_groups(
                federate_id="federateId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_federate_remote_groups(federate_id, request_options=request_options)
        return _response.data

    async def get_federate_groups(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListFederateGroupAssociation:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListFederateGroupAssociation
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.get_federate_groups(
                federate_id="federateId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_federate_groups(federate_id, request_options=request_options)
        return _response.data

    async def remove_federate_group(
        self,
        federate_id: str,
        *,
        group: str,
        direction: RemoveFederateGroupRequestDirection,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern.federation_api import RemoveFederateGroupRequestDirection

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.remove_federate_group(
                federate_id="federateId",
                group="group",
                direction=RemoveFederateGroupRequestDirection.INBOUND,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_federate_group(
            federate_id, group=group, direction=direction, request_options=request_options
        )
        return _response.data

    async def get_federate_details(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseFederate:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseFederate
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.get_federate_details(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_federate_details(id, request_options=request_options)
        return _response.data

    async def get_federate_contacts(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSortedSetRemoteContact:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSortedSetRemoteContact
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.get_federate_contacts(
                federate_id="federateId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_federate_contacts(federate_id, request_options=request_options)
        return _response.data

    async def get_federate_ca_groups(
        self, ca_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListFederateCaGroupAssociation:
        """
        Parameters
        ----------
        ca_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListFederateCaGroupAssociation
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.get_federate_ca_groups(
                ca_id="caId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_federate_ca_groups(ca_id, request_options=request_options)
        return _response.data

    async def remove_federate_ca_group(
        self,
        ca_id: str,
        *,
        group: str,
        direction: RemoveFederateCaGroupRequestDirection,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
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
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern.federation_api import RemoveFederateCaGroupRequestDirection

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.remove_federate_ca_group(
                ca_id="caId",
                group="group",
                direction=RemoveFederateCaGroupRequestDirection.INBOUND,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_federate_ca_group(
            ca_id, group=group, direction=direction, request_options=request_options
        )
        return _response.data

    async def clear_disruption_data(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.federation_api.clear_disruption_data()


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_disruption_data(request_options=request_options)
        return _response.data

    async def get_active_connections(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListConnectionInfoSummary:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListConnectionInfoSummary
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.get_active_connections()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_active_connections(request_options=request_options)
        return _response.data

    async def delete_federate(
        self, federate_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBoolean:
        """
        Parameters
        ----------
        federate_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBoolean
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.delete_federate(
                federate_id="federateId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_federate(federate_id, request_options=request_options)
        return _response.data

    async def delete_federate_certificate_ca(
        self, fingerprint: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        fingerprint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.federation_api.delete_federate_certificate_ca(
                fingerprint="fingerprint",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_federate_certificate_ca(fingerprint, request_options=request_options)
        return _response.data
