

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_microservices_response import GetMicroservicesResponse
from ..types.microservice_info_response import MicroserviceInfoResponse
from ..types.microservices_config import MicroservicesConfig
from ..types.nats_config_object import NatsConfigObject
from ..types.port_mappings_list_response import PortMappingsListResponse
from ..types.port_mappings_public_response import PortMappingsPublicResponse
from ..types.port_mappings_request import PortMappingsRequest
from ..types.port_mappings_request_protocol import PortMappingsRequestProtocol
from ..types.volume_mapping import VolumeMapping
from ..types.volume_mapping_response import VolumeMappingResponse
from .raw_client import AsyncRawMicroservicesClient, RawMicroservicesClient
from .types.create_microservice_response import CreateMicroserviceResponse
from .types.create_microservice_volume_mapping_response import CreateMicroserviceVolumeMappingResponse
from .types.create_microservice_yaml_response import CreateMicroserviceYamlResponse
from .types.create_system_microservice_volume_mapping_response import CreateSystemMicroserviceVolumeMappingResponse
from .types.get_system_microservices_list_response import GetSystemMicroservicesListResponse
from .types.new_microservice_request_application import NewMicroserviceRequestApplication
from .types.new_microservice_request_images_item import NewMicroserviceRequestImagesItem
from .types.new_microservice_request_service_account import NewMicroserviceRequestServiceAccount


OMIT = typing.cast(typing.Any, ...)


class MicroservicesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMicroservicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMicroservicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMicroservicesClient
        """
        return self._raw_client

    def get_microservices_list(
        self,
        *,
        flow_id: typing.Optional[int] = None,
        application: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetMicroservicesResponse:
        """
        Parameters
        ----------
        flow_id : typing.Optional[int]
            Flow Id

        application : typing.Optional[str]
            Application name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMicroservicesResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.get_microservices_list()
        """
        _response = self._raw_client.get_microservices_list(
            flow_id=flow_id, application=application, request_options=request_options
        )
        return _response.data

    def create_microservice(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        config: typing.Optional[str] = OMIT,
        annotations: typing.Optional[str] = OMIT,
        catalog_item_id: typing.Optional[int] = OMIT,
        images: typing.Optional[typing.Sequence[NewMicroserviceRequestImagesItem]] = OMIT,
        flow_id: typing.Optional[int] = OMIT,
        application: typing.Optional[NewMicroserviceRequestApplication] = OMIT,
        iofog_uuid: typing.Optional[str] = OMIT,
        agent_name: typing.Optional[str] = OMIT,
        host_network_mode: typing.Optional[bool] = OMIT,
        is_privileged: typing.Optional[bool] = OMIT,
        log_size: typing.Optional[float] = OMIT,
        volume_mappings: typing.Optional[typing.Sequence[VolumeMapping]] = OMIT,
        ports: typing.Optional[typing.Sequence[PortMappingsRequest]] = OMIT,
        run_as_user: typing.Optional[str] = OMIT,
        platform: typing.Optional[str] = OMIT,
        runtime: typing.Optional[str] = OMIT,
        cdi_devices: typing.Optional[typing.Sequence[str]] = OMIT,
        cap_add: typing.Optional[typing.Sequence[str]] = OMIT,
        cap_drop: typing.Optional[typing.Sequence[str]] = OMIT,
        cmd: typing.Optional[typing.Sequence[str]] = OMIT,
        nats_config: typing.Optional[NatsConfigObject] = OMIT,
        service_account: typing.Optional[NewMicroserviceRequestServiceAccount] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateMicroserviceResponse:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        config : typing.Optional[str]

        annotations : typing.Optional[str]

        catalog_item_id : typing.Optional[int]

        images : typing.Optional[typing.Sequence[NewMicroserviceRequestImagesItem]]

        flow_id : typing.Optional[int]

        application : typing.Optional[NewMicroserviceRequestApplication]

        iofog_uuid : typing.Optional[str]

        agent_name : typing.Optional[str]

        host_network_mode : typing.Optional[bool]

        is_privileged : typing.Optional[bool]

        log_size : typing.Optional[float]

        volume_mappings : typing.Optional[typing.Sequence[VolumeMapping]]

        ports : typing.Optional[typing.Sequence[PortMappingsRequest]]

        run_as_user : typing.Optional[str]

        platform : typing.Optional[str]

        runtime : typing.Optional[str]

        cdi_devices : typing.Optional[typing.Sequence[str]]

        cap_add : typing.Optional[typing.Sequence[str]]

        cap_drop : typing.Optional[typing.Sequence[str]]

        cmd : typing.Optional[typing.Sequence[str]]

        nats_config : typing.Optional[NatsConfigObject]

        service_account : typing.Optional[NewMicroserviceRequestServiceAccount]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateMicroserviceResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.create_microservice()
        """
        _response = self._raw_client.create_microservice(
            name=name,
            config=config,
            annotations=annotations,
            catalog_item_id=catalog_item_id,
            images=images,
            flow_id=flow_id,
            application=application,
            iofog_uuid=iofog_uuid,
            agent_name=agent_name,
            host_network_mode=host_network_mode,
            is_privileged=is_privileged,
            log_size=log_size,
            volume_mappings=volume_mappings,
            ports=ports,
            run_as_user=run_as_user,
            platform=platform,
            runtime=runtime,
            cdi_devices=cdi_devices,
            cap_add=cap_add,
            cap_drop=cap_drop,
            cmd=cmd,
            nats_config=nats_config,
            service_account=service_account,
            request_options=request_options,
        )
        return _response.data

    def create_microservice_yaml(
        self,
        *,
        microservice: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateMicroserviceYamlResponse:
        """
        Parameters
        ----------
        microservice : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateMicroserviceYamlResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.create_microservice_yaml()
        """
        _response = self._raw_client.create_microservice_yaml(
            microservice=microservice, request_options=request_options
        )
        return _response.data

    def get_microservice_info(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MicroserviceInfoResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MicroserviceInfoResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.get_microservice_info(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_microservice_info(uuid_, request_options=request_options)
        return _response.data

    def delete_microservice(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.delete_microservice(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.delete_microservice(uuid_, request_options=request_options)
        return _response.data

    def update_microservice(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.update_microservice(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.update_microservice(uuid_, request_options=request_options)
        return _response.data

    def get_system_microservices_list(
        self,
        *,
        flow_id: typing.Optional[int] = None,
        application: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSystemMicroservicesListResponse:
        """
        Parameters
        ----------
        flow_id : typing.Optional[int]
            Flow Id

        application : typing.Optional[str]
            Application name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSystemMicroservicesListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.get_system_microservices_list()
        """
        _response = self._raw_client.get_system_microservices_list(
            flow_id=flow_id, application=application, request_options=request_options
        )
        return _response.data

    def get_system_microservice_info(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MicroserviceInfoResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MicroserviceInfoResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.get_system_microservice_info(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_system_microservice_info(uuid_, request_options=request_options)
        return _response.data

    def update_system_microservice(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.update_system_microservice(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.update_system_microservice(uuid_, request_options=request_options)
        return _response.data

    def update_microservice_yaml(
        self,
        uuid_: str,
        *,
        microservice: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        microservice : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.update_microservice_yaml(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.update_microservice_yaml(
            uuid_, microservice=microservice, request_options=request_options
        )
        return _response.data

    def get_microservice_config(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MicroservicesConfig:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MicroservicesConfig
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.get_microservice_config(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_microservice_config(uuid_, request_options=request_options)
        return _response.data

    def delete_microservice_config(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.delete_microservice_config(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.delete_microservice_config(uuid_, request_options=request_options)
        return _response.data

    def update_microservice_config(
        self, uuid_: str, *, request: MicroservicesConfig, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request : MicroservicesConfig

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.update_microservice_config(
            uuid_="uuid",
            request="string",
        )
        """
        _response = self._raw_client.update_microservice_config(uuid_, request=request, request_options=request_options)
        return _response.data

    def get_system_microservice_config(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MicroservicesConfig:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MicroservicesConfig
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.get_system_microservice_config(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_system_microservice_config(uuid_, request_options=request_options)
        return _response.data

    def delete_system_microservice_config(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.delete_system_microservice_config(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.delete_system_microservice_config(uuid_, request_options=request_options)
        return _response.data

    def update_system_microservice_config(
        self, uuid_: str, *, request: MicroservicesConfig, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request : MicroservicesConfig

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.update_system_microservice_config(
            uuid_="uuid",
            request="string",
        )
        """
        _response = self._raw_client.update_system_microservice_config(
            uuid_, request=request, request_options=request_options
        )
        return _response.data

    def get_microservice_port_mapping(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortMappingsListResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortMappingsListResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.get_microservice_port_mapping(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_microservice_port_mapping(uuid_, request_options=request_options)
        return _response.data

    def create_microservice_port_mapping(
        self,
        uuid_: str,
        *,
        internal: float,
        external: float,
        protocol: typing.Optional[PortMappingsRequestProtocol] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortMappingsPublicResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        internal : float

        external : float

        protocol : typing.Optional[PortMappingsRequestProtocol]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortMappingsPublicResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.create_microservice_port_mapping(
            uuid_="uuid",
            internal=1.1,
            external=1.1,
        )
        """
        _response = self._raw_client.create_microservice_port_mapping(
            uuid_, internal=internal, external=external, protocol=protocol, request_options=request_options
        )
        return _response.data

    def create_system_microservice_port_mapping(
        self,
        uuid_: str,
        *,
        internal: float,
        external: float,
        protocol: typing.Optional[PortMappingsRequestProtocol] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortMappingsPublicResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        internal : float

        external : float

        protocol : typing.Optional[PortMappingsRequestProtocol]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortMappingsPublicResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.create_system_microservice_port_mapping(
            uuid_="uuid",
            internal=1.1,
            external=1.1,
        )
        """
        _response = self._raw_client.create_system_microservice_port_mapping(
            uuid_, internal=internal, external=external, protocol=protocol, request_options=request_options
        )
        return _response.data

    def delete_microservice_port_mapping(
        self, uuid_: str, internal_port: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        internal_port : str
            Internal Port

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.delete_microservice_port_mapping(
            uuid_="uuid",
            internal_port="internalPort",
        )
        """
        _response = self._raw_client.delete_microservice_port_mapping(
            uuid_, internal_port, request_options=request_options
        )
        return _response.data

    def delete_system_microservice_port_mapping(
        self, uuid_: str, internal_port: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        internal_port : str
            Internal Port

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.delete_system_microservice_port_mapping(
            uuid_="uuid",
            internal_port="internalPort",
        )
        """
        _response = self._raw_client.delete_system_microservice_port_mapping(
            uuid_, internal_port, request_options=request_options
        )
        return _response.data

    def get_microservice_volume_mapping(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VolumeMappingResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMappingResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.get_microservice_volume_mapping(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.get_microservice_volume_mapping(uuid_, request_options=request_options)
        return _response.data

    def create_microservice_volume_mapping(
        self,
        uuid_: str,
        *,
        host_destination: typing.Optional[str] = OMIT,
        container_destination: typing.Optional[str] = OMIT,
        access_mode: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateMicroserviceVolumeMappingResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        host_destination : typing.Optional[str]

        container_destination : typing.Optional[str]

        access_mode : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateMicroserviceVolumeMappingResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.create_microservice_volume_mapping(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.create_microservice_volume_mapping(
            uuid_,
            host_destination=host_destination,
            container_destination=container_destination,
            access_mode=access_mode,
            request_options=request_options,
        )
        return _response.data

    def create_system_microservice_volume_mapping(
        self,
        uuid_: str,
        *,
        host_destination: typing.Optional[str] = OMIT,
        container_destination: typing.Optional[str] = OMIT,
        access_mode: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateSystemMicroserviceVolumeMappingResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        host_destination : typing.Optional[str]

        container_destination : typing.Optional[str]

        access_mode : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateSystemMicroserviceVolumeMappingResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.create_system_microservice_volume_mapping(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.create_system_microservice_volume_mapping(
            uuid_,
            host_destination=host_destination,
            container_destination=container_destination,
            access_mode=access_mode,
            request_options=request_options,
        )
        return _response.data

    def delete_microservice_volume_mapping(
        self, uuid_: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        id : str
            Volume id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.delete_microservice_volume_mapping(
            uuid_="uuid",
            id="id",
        )
        """
        _response = self._raw_client.delete_microservice_volume_mapping(uuid_, id, request_options=request_options)
        return _response.data

    def delete_system_microservice_volume_mapping(
        self, uuid_: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        id : str
            Volume id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.delete_system_microservice_volume_mapping(
            uuid_="uuid",
            id="id",
        )
        """
        _response = self._raw_client.delete_system_microservice_volume_mapping(
            uuid_, id, request_options=request_options
        )
        return _response.data

    def rebuild_system_microservice(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.rebuild_system_microservice(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.rebuild_system_microservice(uuid_, request_options=request_options)
        return _response.data

    def rebuild_microservice(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.rebuild_microservice(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.rebuild_microservice(uuid_, request_options=request_options)
        return _response.data

    def start_microservice(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.start_microservice(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.start_microservice(uuid_, request_options=request_options)
        return _response.data

    def stop_microservice(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.stop_microservice(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.stop_microservice(uuid_, request_options=request_options)
        return _response.data

    def enable_microservice_exec(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.enable_microservice_exec(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.enable_microservice_exec(uuid_, request_options=request_options)
        return _response.data

    def disable_microservice_exec(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.disable_microservice_exec(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.disable_microservice_exec(uuid_, request_options=request_options)
        return _response.data

    def enable_system_microservice_exec(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.enable_system_microservice_exec(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.enable_system_microservice_exec(uuid_, request_options=request_options)
        return _response.data

    def disable_system_microservice_exec(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.microservices.disable_system_microservice_exec(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.disable_system_microservice_exec(uuid_, request_options=request_options)
        return _response.data


class AsyncMicroservicesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMicroservicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMicroservicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMicroservicesClient
        """
        return self._raw_client

    async def get_microservices_list(
        self,
        *,
        flow_id: typing.Optional[int] = None,
        application: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetMicroservicesResponse:
        """
        Parameters
        ----------
        flow_id : typing.Optional[int]
            Flow Id

        application : typing.Optional[str]
            Application name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMicroservicesResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.get_microservices_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_microservices_list(
            flow_id=flow_id, application=application, request_options=request_options
        )
        return _response.data

    async def create_microservice(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        config: typing.Optional[str] = OMIT,
        annotations: typing.Optional[str] = OMIT,
        catalog_item_id: typing.Optional[int] = OMIT,
        images: typing.Optional[typing.Sequence[NewMicroserviceRequestImagesItem]] = OMIT,
        flow_id: typing.Optional[int] = OMIT,
        application: typing.Optional[NewMicroserviceRequestApplication] = OMIT,
        iofog_uuid: typing.Optional[str] = OMIT,
        agent_name: typing.Optional[str] = OMIT,
        host_network_mode: typing.Optional[bool] = OMIT,
        is_privileged: typing.Optional[bool] = OMIT,
        log_size: typing.Optional[float] = OMIT,
        volume_mappings: typing.Optional[typing.Sequence[VolumeMapping]] = OMIT,
        ports: typing.Optional[typing.Sequence[PortMappingsRequest]] = OMIT,
        run_as_user: typing.Optional[str] = OMIT,
        platform: typing.Optional[str] = OMIT,
        runtime: typing.Optional[str] = OMIT,
        cdi_devices: typing.Optional[typing.Sequence[str]] = OMIT,
        cap_add: typing.Optional[typing.Sequence[str]] = OMIT,
        cap_drop: typing.Optional[typing.Sequence[str]] = OMIT,
        cmd: typing.Optional[typing.Sequence[str]] = OMIT,
        nats_config: typing.Optional[NatsConfigObject] = OMIT,
        service_account: typing.Optional[NewMicroserviceRequestServiceAccount] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateMicroserviceResponse:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        config : typing.Optional[str]

        annotations : typing.Optional[str]

        catalog_item_id : typing.Optional[int]

        images : typing.Optional[typing.Sequence[NewMicroserviceRequestImagesItem]]

        flow_id : typing.Optional[int]

        application : typing.Optional[NewMicroserviceRequestApplication]

        iofog_uuid : typing.Optional[str]

        agent_name : typing.Optional[str]

        host_network_mode : typing.Optional[bool]

        is_privileged : typing.Optional[bool]

        log_size : typing.Optional[float]

        volume_mappings : typing.Optional[typing.Sequence[VolumeMapping]]

        ports : typing.Optional[typing.Sequence[PortMappingsRequest]]

        run_as_user : typing.Optional[str]

        platform : typing.Optional[str]

        runtime : typing.Optional[str]

        cdi_devices : typing.Optional[typing.Sequence[str]]

        cap_add : typing.Optional[typing.Sequence[str]]

        cap_drop : typing.Optional[typing.Sequence[str]]

        cmd : typing.Optional[typing.Sequence[str]]

        nats_config : typing.Optional[NatsConfigObject]

        service_account : typing.Optional[NewMicroserviceRequestServiceAccount]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateMicroserviceResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.create_microservice()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_microservice(
            name=name,
            config=config,
            annotations=annotations,
            catalog_item_id=catalog_item_id,
            images=images,
            flow_id=flow_id,
            application=application,
            iofog_uuid=iofog_uuid,
            agent_name=agent_name,
            host_network_mode=host_network_mode,
            is_privileged=is_privileged,
            log_size=log_size,
            volume_mappings=volume_mappings,
            ports=ports,
            run_as_user=run_as_user,
            platform=platform,
            runtime=runtime,
            cdi_devices=cdi_devices,
            cap_add=cap_add,
            cap_drop=cap_drop,
            cmd=cmd,
            nats_config=nats_config,
            service_account=service_account,
            request_options=request_options,
        )
        return _response.data

    async def create_microservice_yaml(
        self,
        *,
        microservice: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateMicroserviceYamlResponse:
        """
        Parameters
        ----------
        microservice : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateMicroserviceYamlResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.create_microservice_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_microservice_yaml(
            microservice=microservice, request_options=request_options
        )
        return _response.data

    async def get_microservice_info(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MicroserviceInfoResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MicroserviceInfoResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.get_microservice_info(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_microservice_info(uuid_, request_options=request_options)
        return _response.data

    async def delete_microservice(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.delete_microservice(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_microservice(uuid_, request_options=request_options)
        return _response.data

    async def update_microservice(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.update_microservice(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_microservice(uuid_, request_options=request_options)
        return _response.data

    async def get_system_microservices_list(
        self,
        *,
        flow_id: typing.Optional[int] = None,
        application: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSystemMicroservicesListResponse:
        """
        Parameters
        ----------
        flow_id : typing.Optional[int]
            Flow Id

        application : typing.Optional[str]
            Application name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSystemMicroservicesListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.get_system_microservices_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_system_microservices_list(
            flow_id=flow_id, application=application, request_options=request_options
        )
        return _response.data

    async def get_system_microservice_info(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MicroserviceInfoResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MicroserviceInfoResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.get_system_microservice_info(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_system_microservice_info(uuid_, request_options=request_options)
        return _response.data

    async def update_system_microservice(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.update_system_microservice(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_system_microservice(uuid_, request_options=request_options)
        return _response.data

    async def update_microservice_yaml(
        self,
        uuid_: str,
        *,
        microservice: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        microservice : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.update_microservice_yaml(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_microservice_yaml(
            uuid_, microservice=microservice, request_options=request_options
        )
        return _response.data

    async def get_microservice_config(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MicroservicesConfig:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MicroservicesConfig
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.get_microservice_config(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_microservice_config(uuid_, request_options=request_options)
        return _response.data

    async def delete_microservice_config(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.delete_microservice_config(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_microservice_config(uuid_, request_options=request_options)
        return _response.data

    async def update_microservice_config(
        self, uuid_: str, *, request: MicroservicesConfig, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request : MicroservicesConfig

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.update_microservice_config(
                uuid_="uuid",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_microservice_config(
            uuid_, request=request, request_options=request_options
        )
        return _response.data

    async def get_system_microservice_config(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MicroservicesConfig:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MicroservicesConfig
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.get_system_microservice_config(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_system_microservice_config(uuid_, request_options=request_options)
        return _response.data

    async def delete_system_microservice_config(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.delete_system_microservice_config(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_system_microservice_config(uuid_, request_options=request_options)
        return _response.data

    async def update_system_microservice_config(
        self, uuid_: str, *, request: MicroservicesConfig, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request : MicroservicesConfig

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.update_system_microservice_config(
                uuid_="uuid",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_system_microservice_config(
            uuid_, request=request, request_options=request_options
        )
        return _response.data

    async def get_microservice_port_mapping(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortMappingsListResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortMappingsListResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.get_microservice_port_mapping(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_microservice_port_mapping(uuid_, request_options=request_options)
        return _response.data

    async def create_microservice_port_mapping(
        self,
        uuid_: str,
        *,
        internal: float,
        external: float,
        protocol: typing.Optional[PortMappingsRequestProtocol] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortMappingsPublicResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        internal : float

        external : float

        protocol : typing.Optional[PortMappingsRequestProtocol]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortMappingsPublicResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.create_microservice_port_mapping(
                uuid_="uuid",
                internal=1.1,
                external=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_microservice_port_mapping(
            uuid_, internal=internal, external=external, protocol=protocol, request_options=request_options
        )
        return _response.data

    async def create_system_microservice_port_mapping(
        self,
        uuid_: str,
        *,
        internal: float,
        external: float,
        protocol: typing.Optional[PortMappingsRequestProtocol] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortMappingsPublicResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        internal : float

        external : float

        protocol : typing.Optional[PortMappingsRequestProtocol]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortMappingsPublicResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.create_system_microservice_port_mapping(
                uuid_="uuid",
                internal=1.1,
                external=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_system_microservice_port_mapping(
            uuid_, internal=internal, external=external, protocol=protocol, request_options=request_options
        )
        return _response.data

    async def delete_microservice_port_mapping(
        self, uuid_: str, internal_port: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        internal_port : str
            Internal Port

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.delete_microservice_port_mapping(
                uuid_="uuid",
                internal_port="internalPort",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_microservice_port_mapping(
            uuid_, internal_port, request_options=request_options
        )
        return _response.data

    async def delete_system_microservice_port_mapping(
        self, uuid_: str, internal_port: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        internal_port : str
            Internal Port

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.delete_system_microservice_port_mapping(
                uuid_="uuid",
                internal_port="internalPort",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_system_microservice_port_mapping(
            uuid_, internal_port, request_options=request_options
        )
        return _response.data

    async def get_microservice_volume_mapping(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VolumeMappingResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMappingResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.get_microservice_volume_mapping(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_microservice_volume_mapping(uuid_, request_options=request_options)
        return _response.data

    async def create_microservice_volume_mapping(
        self,
        uuid_: str,
        *,
        host_destination: typing.Optional[str] = OMIT,
        container_destination: typing.Optional[str] = OMIT,
        access_mode: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateMicroserviceVolumeMappingResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        host_destination : typing.Optional[str]

        container_destination : typing.Optional[str]

        access_mode : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateMicroserviceVolumeMappingResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.create_microservice_volume_mapping(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_microservice_volume_mapping(
            uuid_,
            host_destination=host_destination,
            container_destination=container_destination,
            access_mode=access_mode,
            request_options=request_options,
        )
        return _response.data

    async def create_system_microservice_volume_mapping(
        self,
        uuid_: str,
        *,
        host_destination: typing.Optional[str] = OMIT,
        container_destination: typing.Optional[str] = OMIT,
        access_mode: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateSystemMicroserviceVolumeMappingResponse:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        host_destination : typing.Optional[str]

        container_destination : typing.Optional[str]

        access_mode : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateSystemMicroserviceVolumeMappingResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.create_system_microservice_volume_mapping(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_system_microservice_volume_mapping(
            uuid_,
            host_destination=host_destination,
            container_destination=container_destination,
            access_mode=access_mode,
            request_options=request_options,
        )
        return _response.data

    async def delete_microservice_volume_mapping(
        self, uuid_: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        id : str
            Volume id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.delete_microservice_volume_mapping(
                uuid_="uuid",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_microservice_volume_mapping(
            uuid_, id, request_options=request_options
        )
        return _response.data

    async def delete_system_microservice_volume_mapping(
        self, uuid_: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        id : str
            Volume id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.delete_system_microservice_volume_mapping(
                uuid_="uuid",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_system_microservice_volume_mapping(
            uuid_, id, request_options=request_options
        )
        return _response.data

    async def rebuild_system_microservice(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.rebuild_system_microservice(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rebuild_system_microservice(uuid_, request_options=request_options)
        return _response.data

    async def rebuild_microservice(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.rebuild_microservice(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rebuild_microservice(uuid_, request_options=request_options)
        return _response.data

    async def start_microservice(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.start_microservice(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_microservice(uuid_, request_options=request_options)
        return _response.data

    async def stop_microservice(self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice Uuid

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.stop_microservice(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_microservice(uuid_, request_options=request_options)
        return _response.data

    async def enable_microservice_exec(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.enable_microservice_exec(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_microservice_exec(uuid_, request_options=request_options)
        return _response.data

    async def disable_microservice_exec(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.disable_microservice_exec(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_microservice_exec(uuid_, request_options=request_options)
        return _response.data

    async def enable_system_microservice_exec(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.enable_system_microservice_exec(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_system_microservice_exec(uuid_, request_options=request_options)
        return _response.data

    async def disable_system_microservice_exec(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Microservice UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.microservices.disable_system_microservice_exec(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_system_microservice_exec(uuid_, request_options=request_options)
        return _response.data
