

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.network_connection_response import NetworkConnectionResponse
from ..types.network_connection_routing_policy import NetworkConnectionRoutingPolicy
from ..types.network_id_response import NetworkIdResponse
from ..types.network_id_routing_policy import NetworkIdRoutingPolicy
from .raw_client import AsyncRawNetworkConnectionsClient, RawNetworkConnectionsClient
from .types.delete_network_connections_connection_id_response import DeleteNetworkConnectionsConnectionIdResponse
from .types.delete_network_ids_network_id_response import DeleteNetworkIdsNetworkIdResponse
from .types.get_network_connections_connection_id_is_third_party_routing_asset_type_request_asset_type import (
    GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType,
)
from .types.get_network_connections_connection_id_is_third_party_routing_asset_type_response import (
    GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeResponse,
)
from .types.patch_network_connections_connection_id_set_routing_policy_response import (
    PatchNetworkConnectionsConnectionIdSetRoutingPolicyResponse,
)
from .types.patch_network_ids_network_id_set_discoverability_response import (
    PatchNetworkIdsNetworkIdSetDiscoverabilityResponse,
)
from .types.patch_network_ids_network_id_set_name_response import PatchNetworkIdsNetworkIdSetNameResponse
from .types.patch_network_ids_network_id_set_routing_policy_response import (
    PatchNetworkIdsNetworkIdSetRoutingPolicyResponse,
)


OMIT = typing.cast(typing.Any, ...)


class NetworkConnectionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNetworkConnectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNetworkConnectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNetworkConnectionsClient
        """
        return self._raw_client

    def list_network_connections(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[NetworkConnectionResponse]:
        """
        Returns all network connections.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[NetworkConnectionResponse]
            A list of network connections

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.network_connections.list_network_connections()
        """
        _response = self._raw_client.list_network_connections(request_options=request_options)
        return _response.data

    def creates_a_new_network_connection(
        self,
        *,
        local_network_id: str,
        remote_network_id: str,
        routing_policy: typing.Optional[NetworkConnectionRoutingPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NetworkConnectionResponse:
        """
        Initiates a new network connection.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        local_network_id : str
            The network ID of the profile trying to create the connection.

        remote_network_id : str
            The network ID the profile is attempting to connect to.

        routing_policy : typing.Optional[NetworkConnectionRoutingPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NetworkConnectionResponse
            A Network Connection object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.network_connections.creates_a_new_network_connection(
            local_network_id="localNetworkId",
            remote_network_id="remoteNetworkId",
        )
        """
        _response = self._raw_client.creates_a_new_network_connection(
            local_network_id=local_network_id,
            remote_network_id=remote_network_id,
            routing_policy=routing_policy,
            request_options=request_options,
        )
        return _response.data

    def update_network_connection_routing_policy(
        self,
        connection_id: str,
        *,
        routing_policy: NetworkConnectionRoutingPolicy,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchNetworkConnectionsConnectionIdSetRoutingPolicyResponse:
        """
        Updates an existing network connection's routing policy.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        connection_id : str
            The ID of the network connection

        routing_policy : NetworkConnectionRoutingPolicy

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchNetworkConnectionsConnectionIdSetRoutingPolicyResponse
            Network ID

        Examples
        --------
        from fern import FernApi, NetworkConnectionRoutingPolicy

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.network_connections.update_network_connection_routing_policy(
            connection_id="connectionId",
            routing_policy=NetworkConnectionRoutingPolicy(),
        )
        """
        _response = self._raw_client.update_network_connection_routing_policy(
            connection_id, routing_policy=routing_policy, request_options=request_options
        )
        return _response.data

    def retrieve_third_party_network_routing_validation_by_asset_type(
        self,
        connection_id: str,
        asset_type: GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeResponse:
        """
        The Fireblocks Network allows for flexibility around incoming deposits. A receiver can receive network deposits to locations other than Fireblocks. This endpoint validates whether future transactions are routed to the displayed recipient or to a 3rd party.

        Parameters
        ----------
        connection_id : str
            The ID of the network connection

        asset_type : GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType
            The destination asset type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeResponse
            result for the validation

        Examples
        --------
        from fern.network_connections import (
            GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType,
        )

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.network_connections.retrieve_third_party_network_routing_validation_by_asset_type(
            connection_id="connectionId",
            asset_type=GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType.CRYPTO,
        )
        """
        _response = self._raw_client.retrieve_third_party_network_routing_validation_by_asset_type(
            connection_id, asset_type, request_options=request_options
        )
        return _response.data

    def get_a_network_connection(
        self, connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NetworkConnectionResponse:
        """
        Gets a network connection by ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        connection_id : str
            The ID of the connection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NetworkConnectionResponse
            A network connection

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.network_connections.get_a_network_connection(
            connection_id="connectionId",
        )
        """
        _response = self._raw_client.get_a_network_connection(connection_id, request_options=request_options)
        return _response.data

    def deletes_a_network_connection_by_id(
        self, connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteNetworkConnectionsConnectionIdResponse:
        """
        Deletes an existing network connection specified by its connection ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        connection_id : str
            The ID of the network connection to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteNetworkConnectionsConnectionIdResponse
            Network ID

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.network_connections.deletes_a_network_connection_by_id(
            connection_id="connectionId",
        )
        """
        _response = self._raw_client.deletes_a_network_connection_by_id(connection_id, request_options=request_options)
        return _response.data

    def returns_all_network_i_ds_both_local_i_ds_and_discoverable_remote_i_ds(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[NetworkIdResponse]:
        """
        Retrieves a list of all local and discoverable remote network IDs.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[NetworkIdResponse]
            A list of network IDs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.network_connections.returns_all_network_i_ds_both_local_i_ds_and_discoverable_remote_i_ds()
        """
        _response = self._raw_client.returns_all_network_i_ds_both_local_i_ds_and_discoverable_remote_i_ds(
            request_options=request_options
        )
        return _response.data

    def creates_a_new_network_id(
        self,
        *,
        name: str,
        routing_policy: typing.Optional[NetworkIdRoutingPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NetworkIdResponse:
        """
        Creates a new Network ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        name : str

        routing_policy : typing.Optional[NetworkIdRoutingPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NetworkIdResponse
            Returns the new network ID in your workspace

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.network_connections.creates_a_new_network_id(
            name="name",
        )
        """
        _response = self._raw_client.creates_a_new_network_id(
            name=name, routing_policy=routing_policy, request_options=request_options
        )
        return _response.data

    def returns_specific_network_id(
        self, network_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NetworkIdResponse:
        """
        Retrieves a network by its ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        network_id : str
            The ID of the network

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NetworkIdResponse
            Network ID

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.network_connections.returns_specific_network_id(
            network_id="networkId",
        )
        """
        _response = self._raw_client.returns_specific_network_id(network_id, request_options=request_options)
        return _response.data

    def deletes_specific_network_id(
        self, network_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteNetworkIdsNetworkIdResponse:
        """
        Deletes a network by its ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        network_id : str
            The ID of the network

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteNetworkIdsNetworkIdResponse
            Network ID

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.network_connections.deletes_specific_network_id(
            network_id="networkId",
        )
        """
        _response = self._raw_client.deletes_specific_network_id(network_id, request_options=request_options)
        return _response.data

    def update_network_id_routing_policy(
        self,
        network_id: str,
        *,
        routing_policy: NetworkIdRoutingPolicy,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchNetworkIdsNetworkIdSetRoutingPolicyResponse:
        """
        Updates the routing policy of a specified network ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        network_id : str
            The ID of the network

        routing_policy : NetworkIdRoutingPolicy

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchNetworkIdsNetworkIdSetRoutingPolicyResponse
            Network ID

        Examples
        --------
        from fern import FernApi, NetworkIdRoutingPolicy

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.network_connections.update_network_id_routing_policy(
            network_id="networkId",
            routing_policy=NetworkIdRoutingPolicy(),
        )
        """
        _response = self._raw_client.update_network_id_routing_policy(
            network_id, routing_policy=routing_policy, request_options=request_options
        )
        return _response.data

    def update_network_i_ds_discoverability(
        self, network_id: str, *, is_discoverable: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> PatchNetworkIdsNetworkIdSetDiscoverabilityResponse:
        """
        Update whether or not the network ID is discoverable by others.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        network_id : str
            The ID of the network

        is_discoverable : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchNetworkIdsNetworkIdSetDiscoverabilityResponse
            Network ID

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.network_connections.update_network_i_ds_discoverability(
            network_id="networkId",
            is_discoverable=True,
        )
        """
        _response = self._raw_client.update_network_i_ds_discoverability(
            network_id, is_discoverable=is_discoverable, request_options=request_options
        )
        return _response.data

    def update_network_i_ds_name(
        self, network_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PatchNetworkIdsNetworkIdSetNameResponse:
        """
        Updates name of a specified network ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        network_id : str
            The ID of the network

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchNetworkIdsNetworkIdSetNameResponse
            Network ID

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.network_connections.update_network_i_ds_name(
            network_id="networkId",
            name="name",
        )
        """
        _response = self._raw_client.update_network_i_ds_name(network_id, name=name, request_options=request_options)
        return _response.data


class AsyncNetworkConnectionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNetworkConnectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNetworkConnectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNetworkConnectionsClient
        """
        return self._raw_client

    async def list_network_connections(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[NetworkConnectionResponse]:
        """
        Returns all network connections.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[NetworkConnectionResponse]
            A list of network connections

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.network_connections.list_network_connections()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_network_connections(request_options=request_options)
        return _response.data

    async def creates_a_new_network_connection(
        self,
        *,
        local_network_id: str,
        remote_network_id: str,
        routing_policy: typing.Optional[NetworkConnectionRoutingPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NetworkConnectionResponse:
        """
        Initiates a new network connection.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        local_network_id : str
            The network ID of the profile trying to create the connection.

        remote_network_id : str
            The network ID the profile is attempting to connect to.

        routing_policy : typing.Optional[NetworkConnectionRoutingPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NetworkConnectionResponse
            A Network Connection object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.network_connections.creates_a_new_network_connection(
                local_network_id="localNetworkId",
                remote_network_id="remoteNetworkId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.creates_a_new_network_connection(
            local_network_id=local_network_id,
            remote_network_id=remote_network_id,
            routing_policy=routing_policy,
            request_options=request_options,
        )
        return _response.data

    async def update_network_connection_routing_policy(
        self,
        connection_id: str,
        *,
        routing_policy: NetworkConnectionRoutingPolicy,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchNetworkConnectionsConnectionIdSetRoutingPolicyResponse:
        """
        Updates an existing network connection's routing policy.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        connection_id : str
            The ID of the network connection

        routing_policy : NetworkConnectionRoutingPolicy

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchNetworkConnectionsConnectionIdSetRoutingPolicyResponse
            Network ID

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NetworkConnectionRoutingPolicy

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.network_connections.update_network_connection_routing_policy(
                connection_id="connectionId",
                routing_policy=NetworkConnectionRoutingPolicy(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_network_connection_routing_policy(
            connection_id, routing_policy=routing_policy, request_options=request_options
        )
        return _response.data

    async def retrieve_third_party_network_routing_validation_by_asset_type(
        self,
        connection_id: str,
        asset_type: GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeResponse:
        """
        The Fireblocks Network allows for flexibility around incoming deposits. A receiver can receive network deposits to locations other than Fireblocks. This endpoint validates whether future transactions are routed to the displayed recipient or to a 3rd party.

        Parameters
        ----------
        connection_id : str
            The ID of the network connection

        asset_type : GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType
            The destination asset type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeResponse
            result for the validation

        Examples
        --------
        import asyncio

        from fern.network_connections import (
            GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.network_connections.retrieve_third_party_network_routing_validation_by_asset_type(
                connection_id="connectionId",
                asset_type=GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType.CRYPTO,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_third_party_network_routing_validation_by_asset_type(
            connection_id, asset_type, request_options=request_options
        )
        return _response.data

    async def get_a_network_connection(
        self, connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NetworkConnectionResponse:
        """
        Gets a network connection by ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        connection_id : str
            The ID of the connection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NetworkConnectionResponse
            A network connection

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.network_connections.get_a_network_connection(
                connection_id="connectionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_network_connection(connection_id, request_options=request_options)
        return _response.data

    async def deletes_a_network_connection_by_id(
        self, connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteNetworkConnectionsConnectionIdResponse:
        """
        Deletes an existing network connection specified by its connection ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        connection_id : str
            The ID of the network connection to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteNetworkConnectionsConnectionIdResponse
            Network ID

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.network_connections.deletes_a_network_connection_by_id(
                connection_id="connectionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deletes_a_network_connection_by_id(
            connection_id, request_options=request_options
        )
        return _response.data

    async def returns_all_network_i_ds_both_local_i_ds_and_discoverable_remote_i_ds(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[NetworkIdResponse]:
        """
        Retrieves a list of all local and discoverable remote network IDs.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[NetworkIdResponse]
            A list of network IDs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.network_connections.returns_all_network_i_ds_both_local_i_ds_and_discoverable_remote_i_ds()


        asyncio.run(main())
        """
        _response = await self._raw_client.returns_all_network_i_ds_both_local_i_ds_and_discoverable_remote_i_ds(
            request_options=request_options
        )
        return _response.data

    async def creates_a_new_network_id(
        self,
        *,
        name: str,
        routing_policy: typing.Optional[NetworkIdRoutingPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NetworkIdResponse:
        """
        Creates a new Network ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        name : str

        routing_policy : typing.Optional[NetworkIdRoutingPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NetworkIdResponse
            Returns the new network ID in your workspace

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.network_connections.creates_a_new_network_id(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.creates_a_new_network_id(
            name=name, routing_policy=routing_policy, request_options=request_options
        )
        return _response.data

    async def returns_specific_network_id(
        self, network_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NetworkIdResponse:
        """
        Retrieves a network by its ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        network_id : str
            The ID of the network

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NetworkIdResponse
            Network ID

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.network_connections.returns_specific_network_id(
                network_id="networkId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.returns_specific_network_id(network_id, request_options=request_options)
        return _response.data

    async def deletes_specific_network_id(
        self, network_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteNetworkIdsNetworkIdResponse:
        """
        Deletes a network by its ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        network_id : str
            The ID of the network

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteNetworkIdsNetworkIdResponse
            Network ID

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.network_connections.deletes_specific_network_id(
                network_id="networkId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deletes_specific_network_id(network_id, request_options=request_options)
        return _response.data

    async def update_network_id_routing_policy(
        self,
        network_id: str,
        *,
        routing_policy: NetworkIdRoutingPolicy,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchNetworkIdsNetworkIdSetRoutingPolicyResponse:
        """
        Updates the routing policy of a specified network ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        network_id : str
            The ID of the network

        routing_policy : NetworkIdRoutingPolicy

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchNetworkIdsNetworkIdSetRoutingPolicyResponse
            Network ID

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NetworkIdRoutingPolicy

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.network_connections.update_network_id_routing_policy(
                network_id="networkId",
                routing_policy=NetworkIdRoutingPolicy(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_network_id_routing_policy(
            network_id, routing_policy=routing_policy, request_options=request_options
        )
        return _response.data

    async def update_network_i_ds_discoverability(
        self, network_id: str, *, is_discoverable: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> PatchNetworkIdsNetworkIdSetDiscoverabilityResponse:
        """
        Update whether or not the network ID is discoverable by others.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        network_id : str
            The ID of the network

        is_discoverable : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchNetworkIdsNetworkIdSetDiscoverabilityResponse
            Network ID

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.network_connections.update_network_i_ds_discoverability(
                network_id="networkId",
                is_discoverable=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_network_i_ds_discoverability(
            network_id, is_discoverable=is_discoverable, request_options=request_options
        )
        return _response.data

    async def update_network_i_ds_name(
        self, network_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PatchNetworkIdsNetworkIdSetNameResponse:
        """
        Updates name of a specified network ID.

        **Note:** This API call is subject to Flexible Routing Schemes.

        Your routing policy defines how your transactions are routed.
        You can choose 1 of the 3 different schemes mentioned below for each asset type:
          - **None**; Defines the profile routing to no destination for that asset type. Incoming transactions to asset types routed to `None` will fail.
          - **Custom**; Route to an account that you choose. If you remove the account, incoming transactions will fail until you choose another one.
          - **Default**; Use the routing specified by the network profile the connection is connected to. This scheme is also referred to as "Profile Routing"

        Default Workspace Presets:
          - Network Profile Crypto → **Custom**
          - Network Profile FIAT → **None**
          - Network Connection Crypto → **Default**
          - Network Connection FIAT → **Default**

            - **Note**: By default, Custom routing scheme uses (`dstId` = `0`, `dstType` = `VAULT`).

        Parameters
        ----------
        network_id : str
            The ID of the network

        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchNetworkIdsNetworkIdSetNameResponse
            Network ID

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.network_connections.update_network_i_ds_name(
                network_id="networkId",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_network_i_ds_name(
            network_id, name=name, request_options=request_options
        )
        return _response.data
