

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.nats_account_response import NatsAccountResponse
from ..types.nats_account_rule_list_response import NatsAccountRuleListResponse
from ..types.nats_account_rule_payload import NatsAccountRulePayload
from ..types.nats_account_rule_payload_exports_item import NatsAccountRulePayloadExportsItem
from ..types.nats_account_rule_payload_imports_item import NatsAccountRulePayloadImportsItem
from ..types.nats_account_rule_payload_response_permissions import NatsAccountRulePayloadResponsePermissions
from ..types.nats_accounts_list_response import NatsAccountsListResponse
from ..types.nats_all_users_list_response import NatsAllUsersListResponse
from ..types.nats_bootstrap_response import NatsBootstrapResponse
from ..types.nats_creds_response import NatsCredsResponse
from ..types.nats_hub_response import NatsHubResponse
from ..types.nats_operator_response import NatsOperatorResponse
from ..types.nats_user_response import NatsUserResponse
from ..types.nats_user_rule_list_response import NatsUserRuleListResponse
from ..types.nats_user_rule_payload import NatsUserRulePayload
from ..types.nats_user_rule_payload_allowed_connection_types_item import NatsUserRulePayloadAllowedConnectionTypesItem
from ..types.nats_user_rule_payload_times_item import NatsUserRulePayloadTimesItem
from ..types.nats_users_list_response import NatsUsersListResponse
from .raw_client import AsyncRawNatsClient, RawNatsClient


OMIT = typing.cast(typing.Any, ...)


class NatsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNatsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNatsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNatsClient
        """
        return self._raw_client

    def get_nats_operator(self, *, request_options: typing.Optional[RequestOptions] = None) -> NatsOperatorResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsOperatorResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.get_nats_operator()
        """
        _response = self._raw_client.get_nats_operator(request_options=request_options)
        return _response.data

    def rotate_nats_operator(self, *, request_options: typing.Optional[RequestOptions] = None) -> NatsOperatorResponse:
        """
        Schedules account/user re-sign and resolver reconciliation in background after operator rotation is accepted.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsOperatorResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.rotate_nats_operator()
        """
        _response = self._raw_client.rotate_nats_operator(request_options=request_options)
        return _response.data

    def get_nats_bootstrap(self, *, request_options: typing.Optional[RequestOptions] = None) -> NatsBootstrapResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsBootstrapResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.get_nats_bootstrap()
        """
        _response = self._raw_client.get_nats_bootstrap(request_options=request_options)
        return _response.data

    def get_nats_hub(self, *, request_options: typing.Optional[RequestOptions] = None) -> NatsHubResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsHubResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.get_nats_hub()
        """
        _response = self._raw_client.get_nats_hub(request_options=request_options)
        return _response.data

    def upsert_nats_hub(
        self,
        *,
        host: str,
        server_port: typing.Optional[int] = OMIT,
        cluster_port: typing.Optional[int] = OMIT,
        leaf_port: typing.Optional[int] = OMIT,
        mqtt_port: typing.Optional[int] = OMIT,
        http_port: typing.Optional[int] = OMIT,
        js_storage_size: typing.Optional[str] = OMIT,
        js_memory_store_size: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NatsHubResponse:
        """
        Parameters
        ----------
        host : str

        server_port : typing.Optional[int]

        cluster_port : typing.Optional[int]

        leaf_port : typing.Optional[int]

        mqtt_port : typing.Optional[int]

        http_port : typing.Optional[int]

        js_storage_size : typing.Optional[str]
            JetStream max file store (e.g. 10g, 1t). Units m, mb, g, gb, t, tb.

        js_memory_store_size : typing.Optional[str]
            JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsHubResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.upsert_nats_hub(
            host="host",
        )
        """
        _response = self._raw_client.upsert_nats_hub(
            host=host,
            server_port=server_port,
            cluster_port=cluster_port,
            leaf_port=leaf_port,
            mqtt_port=mqtt_port,
            http_port=http_port,
            js_storage_size=js_storage_size,
            js_memory_store_size=js_memory_store_size,
            request_options=request_options,
        )
        return _response.data

    def list_all_nats_users(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsAllUsersListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsAllUsersListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.list_all_nats_users()
        """
        _response = self._raw_client.list_all_nats_users(request_options=request_options)
        return _response.data

    def list_nats_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsAccountsListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsAccountsListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.list_nats_accounts()
        """
        _response = self._raw_client.list_nats_accounts(request_options=request_options)
        return _response.data

    def get_nats_account_by_app(
        self, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsAccountResponse:
        """
        Parameters
        ----------
        app_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsAccountResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.get_nats_account_by_app(
            app_name="appName",
        )
        """
        _response = self._raw_client.get_nats_account_by_app(app_name, request_options=request_options)
        return _response.data

    def ensure_nats_account_by_app(
        self,
        app_name: str,
        *,
        nats_rule: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NatsAccountResponse:
        """
        Parameters
        ----------
        app_name : str

        nats_rule : typing.Optional[str]
            Account rule name (defaults to default-account if omitted)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsAccountResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.ensure_nats_account_by_app(
            app_name="appName",
        )
        """
        _response = self._raw_client.ensure_nats_account_by_app(
            app_name, nats_rule=nats_rule, request_options=request_options
        )
        return _response.data

    def list_nats_users_by_app(
        self, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsUsersListResponse:
        """
        Parameters
        ----------
        app_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsUsersListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.list_nats_users_by_app(
            app_name="appName",
        )
        """
        _response = self._raw_client.list_nats_users_by_app(app_name, request_options=request_options)
        return _response.data

    def create_nats_user_by_app(
        self,
        app_name: str,
        *,
        name: str,
        expires_in: typing.Optional[str] = OMIT,
        nats_rule: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NatsUserResponse:
        """
        Parameters
        ----------
        app_name : str

        name : str

        expires_in : typing.Optional[str]

        nats_rule : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsUserResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.create_nats_user_by_app(
            app_name="appName",
            name="name",
        )
        """
        _response = self._raw_client.create_nats_user_by_app(
            app_name, name=name, expires_in=expires_in, nats_rule=nats_rule, request_options=request_options
        )
        return _response.data

    def get_nats_user_creds(
        self, app_name: str, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsCredsResponse:
        """
        Parameters
        ----------
        app_name : str

        user_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsCredsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.get_nats_user_creds(
            app_name="appName",
            user_name="userName",
        )
        """
        _response = self._raw_client.get_nats_user_creds(app_name, user_name, request_options=request_options)
        return _response.data

    def delete_nats_user_by_app(
        self, app_name: str, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        app_name : str

        user_name : str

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
        client.nats.delete_nats_user_by_app(
            app_name="appName",
            user_name="userName",
        )
        """
        _response = self._raw_client.delete_nats_user_by_app(app_name, user_name, request_options=request_options)
        return _response.data

    def create_nats_mqtt_bearer(
        self,
        app_name: str,
        *,
        name: str,
        expires_in: typing.Optional[str] = OMIT,
        nats_rule: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NatsUserResponse:
        """
        Parameters
        ----------
        app_name : str

        name : str

        expires_in : typing.Optional[str]

        nats_rule : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsUserResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.create_nats_mqtt_bearer(
            app_name="appName",
            name="name",
        )
        """
        _response = self._raw_client.create_nats_mqtt_bearer(
            app_name, name=name, expires_in=expires_in, nats_rule=nats_rule, request_options=request_options
        )
        return _response.data

    def delete_nats_mqtt_bearer(
        self, app_name: str, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        app_name : str

        user_name : str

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
        client.nats.delete_nats_mqtt_bearer(
            app_name="appName",
            user_name="userName",
        )
        """
        _response = self._raw_client.delete_nats_mqtt_bearer(app_name, user_name, request_options=request_options)
        return _response.data

    def list_nats_account_rules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsAccountRuleListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsAccountRuleListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.list_nats_account_rules()
        """
        _response = self._raw_client.list_nats_account_rules(request_options=request_options)
        return _response.data

    def create_nats_account_rule(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        info_url: typing.Optional[str] = OMIT,
        max_connections: typing.Optional[int] = OMIT,
        max_leaf_node_connections: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        max_exports: typing.Optional[int] = OMIT,
        max_imports: typing.Optional[int] = OMIT,
        max_msg_payload: typing.Optional[int] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        exports_allow_wildcards: typing.Optional[bool] = OMIT,
        disallow_bearer: typing.Optional[bool] = OMIT,
        response_permissions: typing.Optional[NatsAccountRulePayloadResponsePermissions] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        imports: typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]] = OMIT,
        exports: typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]] = OMIT,
        mem_storage: typing.Optional[int] = OMIT,
        disk_storage: typing.Optional[int] = OMIT,
        streams: typing.Optional[int] = OMIT,
        consumer: typing.Optional[int] = OMIT,
        max_ack_pending: typing.Optional[int] = OMIT,
        mem_max_stream_bytes: typing.Optional[int] = OMIT,
        disk_max_stream_bytes: typing.Optional[int] = OMIT,
        max_bytes_required: typing.Optional[bool] = OMIT,
        tiered_limits: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NatsAccountRulePayload:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        info_url : typing.Optional[str]

        max_connections : typing.Optional[int]

        max_leaf_node_connections : typing.Optional[int]

        max_data : typing.Optional[int]

        max_exports : typing.Optional[int]

        max_imports : typing.Optional[int]

        max_msg_payload : typing.Optional[int]

        max_subscriptions : typing.Optional[int]

        exports_allow_wildcards : typing.Optional[bool]

        disallow_bearer : typing.Optional[bool]

        response_permissions : typing.Optional[NatsAccountRulePayloadResponsePermissions]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        imports : typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]]
            Stream/service imports (NATS account policy)

        exports : typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]]
            Stream/service exports (NATS account policy)

        mem_storage : typing.Optional[int]
            JetStream memory storage limit in bytes

        disk_storage : typing.Optional[int]
            JetStream disk storage limit in bytes

        streams : typing.Optional[int]
            JetStream max streams

        consumer : typing.Optional[int]
            JetStream max consumers

        max_ack_pending : typing.Optional[int]

        mem_max_stream_bytes : typing.Optional[int]

        disk_max_stream_bytes : typing.Optional[int]

        max_bytes_required : typing.Optional[bool]

        tiered_limits : typing.Optional[typing.Dict[str, typing.Any]]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsAccountRulePayload
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.create_nats_account_rule()
        """
        _response = self._raw_client.create_nats_account_rule(
            name=name,
            description=description,
            info_url=info_url,
            max_connections=max_connections,
            max_leaf_node_connections=max_leaf_node_connections,
            max_data=max_data,
            max_exports=max_exports,
            max_imports=max_imports,
            max_msg_payload=max_msg_payload,
            max_subscriptions=max_subscriptions,
            exports_allow_wildcards=exports_allow_wildcards,
            disallow_bearer=disallow_bearer,
            response_permissions=response_permissions,
            resp_max=resp_max,
            resp_ttl=resp_ttl,
            imports=imports,
            exports=exports,
            mem_storage=mem_storage,
            disk_storage=disk_storage,
            streams=streams,
            consumer=consumer,
            max_ack_pending=max_ack_pending,
            mem_max_stream_bytes=mem_max_stream_bytes,
            disk_max_stream_bytes=disk_max_stream_bytes,
            max_bytes_required=max_bytes_required,
            tiered_limits=tiered_limits,
            pub_allow=pub_allow,
            pub_deny=pub_deny,
            sub_allow=sub_allow,
            sub_deny=sub_deny,
            request_options=request_options,
        )
        return _response.data

    def create_nats_account_rule_yaml(
        self,
        *,
        nats_account_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        nats_account_rule : typing.Optional[core.File]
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
        client.nats.create_nats_account_rule_yaml()
        """
        _response = self._raw_client.create_nats_account_rule_yaml(
            nats_account_rule=nats_account_rule, request_options=request_options
        )
        return _response.data

    def delete_nats_account_rule(
        self, rule_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Rebinds applications using this rule to default rule and schedules account JWT reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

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
        client.nats.delete_nats_account_rule(
            rule_name="ruleName",
        )
        """
        _response = self._raw_client.delete_nats_account_rule(rule_name, request_options=request_options)
        return _response.data

    def update_nats_account_rule(
        self,
        rule_name: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        info_url: typing.Optional[str] = OMIT,
        max_connections: typing.Optional[int] = OMIT,
        max_leaf_node_connections: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        max_exports: typing.Optional[int] = OMIT,
        max_imports: typing.Optional[int] = OMIT,
        max_msg_payload: typing.Optional[int] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        exports_allow_wildcards: typing.Optional[bool] = OMIT,
        disallow_bearer: typing.Optional[bool] = OMIT,
        response_permissions: typing.Optional[NatsAccountRulePayloadResponsePermissions] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        imports: typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]] = OMIT,
        exports: typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]] = OMIT,
        mem_storage: typing.Optional[int] = OMIT,
        disk_storage: typing.Optional[int] = OMIT,
        streams: typing.Optional[int] = OMIT,
        consumer: typing.Optional[int] = OMIT,
        max_ack_pending: typing.Optional[int] = OMIT,
        mem_max_stream_bytes: typing.Optional[int] = OMIT,
        disk_max_stream_bytes: typing.Optional[int] = OMIT,
        max_bytes_required: typing.Optional[bool] = OMIT,
        tiered_limits: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Returns updated rule immediately and schedules downstream account JWT reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        info_url : typing.Optional[str]

        max_connections : typing.Optional[int]

        max_leaf_node_connections : typing.Optional[int]

        max_data : typing.Optional[int]

        max_exports : typing.Optional[int]

        max_imports : typing.Optional[int]

        max_msg_payload : typing.Optional[int]

        max_subscriptions : typing.Optional[int]

        exports_allow_wildcards : typing.Optional[bool]

        disallow_bearer : typing.Optional[bool]

        response_permissions : typing.Optional[NatsAccountRulePayloadResponsePermissions]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        imports : typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]]
            Stream/service imports (NATS account policy)

        exports : typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]]
            Stream/service exports (NATS account policy)

        mem_storage : typing.Optional[int]
            JetStream memory storage limit in bytes

        disk_storage : typing.Optional[int]
            JetStream disk storage limit in bytes

        streams : typing.Optional[int]
            JetStream max streams

        consumer : typing.Optional[int]
            JetStream max consumers

        max_ack_pending : typing.Optional[int]

        mem_max_stream_bytes : typing.Optional[int]

        disk_max_stream_bytes : typing.Optional[int]

        max_bytes_required : typing.Optional[bool]

        tiered_limits : typing.Optional[typing.Dict[str, typing.Any]]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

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
        client.nats.update_nats_account_rule(
            rule_name="ruleName",
        )
        """
        _response = self._raw_client.update_nats_account_rule(
            rule_name,
            name=name,
            description=description,
            info_url=info_url,
            max_connections=max_connections,
            max_leaf_node_connections=max_leaf_node_connections,
            max_data=max_data,
            max_exports=max_exports,
            max_imports=max_imports,
            max_msg_payload=max_msg_payload,
            max_subscriptions=max_subscriptions,
            exports_allow_wildcards=exports_allow_wildcards,
            disallow_bearer=disallow_bearer,
            response_permissions=response_permissions,
            resp_max=resp_max,
            resp_ttl=resp_ttl,
            imports=imports,
            exports=exports,
            mem_storage=mem_storage,
            disk_storage=disk_storage,
            streams=streams,
            consumer=consumer,
            max_ack_pending=max_ack_pending,
            mem_max_stream_bytes=mem_max_stream_bytes,
            disk_max_stream_bytes=disk_max_stream_bytes,
            max_bytes_required=max_bytes_required,
            tiered_limits=tiered_limits,
            pub_allow=pub_allow,
            pub_deny=pub_deny,
            sub_allow=sub_allow,
            sub_deny=sub_deny,
            request_options=request_options,
        )
        return _response.data

    def update_nats_account_rule_yaml(
        self,
        rule_name: str,
        *,
        nats_account_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Returns updated rule immediately and schedules downstream account JWT reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        nats_account_rule : typing.Optional[core.File]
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
        client.nats.update_nats_account_rule_yaml(
            rule_name="ruleName",
        )
        """
        _response = self._raw_client.update_nats_account_rule_yaml(
            rule_name, nats_account_rule=nats_account_rule, request_options=request_options
        )
        return _response.data

    def list_nats_user_rules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsUserRuleListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsUserRuleListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.list_nats_user_rules()
        """
        _response = self._raw_client.list_nats_user_rules(request_options=request_options)
        return _response.data

    def create_nats_user_rule(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        max_payload: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        bearer_token: typing.Optional[bool] = OMIT,
        proxy_required: typing.Optional[bool] = OMIT,
        allowed_connection_types: typing.Optional[
            typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]
        ] = OMIT,
        src: typing.Optional[typing.Sequence[str]] = OMIT,
        times: typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]] = OMIT,
        times_location: typing.Optional[str] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NatsUserRulePayload:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        max_subscriptions : typing.Optional[int]

        max_payload : typing.Optional[int]

        max_data : typing.Optional[int]

        bearer_token : typing.Optional[bool]

        proxy_required : typing.Optional[bool]

        allowed_connection_types : typing.Optional[typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]]

        src : typing.Optional[typing.Sequence[str]]
            Allowed client connection source IP/CIDR

        times : typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]]
            Allowed time windows for connections

        times_location : typing.Optional[str]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        tags : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsUserRulePayload
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.nats.create_nats_user_rule()
        """
        _response = self._raw_client.create_nats_user_rule(
            name=name,
            description=description,
            max_subscriptions=max_subscriptions,
            max_payload=max_payload,
            max_data=max_data,
            bearer_token=bearer_token,
            proxy_required=proxy_required,
            allowed_connection_types=allowed_connection_types,
            src=src,
            times=times,
            times_location=times_location,
            resp_max=resp_max,
            resp_ttl=resp_ttl,
            pub_allow=pub_allow,
            pub_deny=pub_deny,
            sub_allow=sub_allow,
            sub_deny=sub_deny,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    def create_nats_user_rule_yaml(
        self,
        *,
        nats_user_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        nats_user_rule : typing.Optional[core.File]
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
        client.nats.create_nats_user_rule_yaml()
        """
        _response = self._raw_client.create_nats_user_rule_yaml(
            nats_user_rule=nats_user_rule, request_options=request_options
        )
        return _response.data

    def delete_nats_user_rule(self, rule_name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Rebinds microservices using this rule to default rule and schedules user JWT+creds reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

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
        client.nats.delete_nats_user_rule(
            rule_name="ruleName",
        )
        """
        _response = self._raw_client.delete_nats_user_rule(rule_name, request_options=request_options)
        return _response.data

    def update_nats_user_rule(
        self,
        rule_name: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        max_payload: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        bearer_token: typing.Optional[bool] = OMIT,
        proxy_required: typing.Optional[bool] = OMIT,
        allowed_connection_types: typing.Optional[
            typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]
        ] = OMIT,
        src: typing.Optional[typing.Sequence[str]] = OMIT,
        times: typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]] = OMIT,
        times_location: typing.Optional[str] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Returns updated rule immediately and schedules bound user JWT+creds reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        max_subscriptions : typing.Optional[int]

        max_payload : typing.Optional[int]

        max_data : typing.Optional[int]

        bearer_token : typing.Optional[bool]

        proxy_required : typing.Optional[bool]

        allowed_connection_types : typing.Optional[typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]]

        src : typing.Optional[typing.Sequence[str]]
            Allowed client connection source IP/CIDR

        times : typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]]
            Allowed time windows for connections

        times_location : typing.Optional[str]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        tags : typing.Optional[typing.Sequence[str]]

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
        client.nats.update_nats_user_rule(
            rule_name="ruleName",
        )
        """
        _response = self._raw_client.update_nats_user_rule(
            rule_name,
            name=name,
            description=description,
            max_subscriptions=max_subscriptions,
            max_payload=max_payload,
            max_data=max_data,
            bearer_token=bearer_token,
            proxy_required=proxy_required,
            allowed_connection_types=allowed_connection_types,
            src=src,
            times=times,
            times_location=times_location,
            resp_max=resp_max,
            resp_ttl=resp_ttl,
            pub_allow=pub_allow,
            pub_deny=pub_deny,
            sub_allow=sub_allow,
            sub_deny=sub_deny,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    def update_nats_user_rule_yaml(
        self,
        rule_name: str,
        *,
        nats_user_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Returns updated rule immediately and schedules bound user JWT+creds reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        nats_user_rule : typing.Optional[core.File]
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
        client.nats.update_nats_user_rule_yaml(
            rule_name="ruleName",
        )
        """
        _response = self._raw_client.update_nats_user_rule_yaml(
            rule_name, nats_user_rule=nats_user_rule, request_options=request_options
        )
        return _response.data


class AsyncNatsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNatsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNatsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNatsClient
        """
        return self._raw_client

    async def get_nats_operator(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsOperatorResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsOperatorResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.get_nats_operator()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_nats_operator(request_options=request_options)
        return _response.data

    async def rotate_nats_operator(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsOperatorResponse:
        """
        Schedules account/user re-sign and resolver reconciliation in background after operator rotation is accepted.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsOperatorResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.rotate_nats_operator()


        asyncio.run(main())
        """
        _response = await self._raw_client.rotate_nats_operator(request_options=request_options)
        return _response.data

    async def get_nats_bootstrap(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsBootstrapResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsBootstrapResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.get_nats_bootstrap()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_nats_bootstrap(request_options=request_options)
        return _response.data

    async def get_nats_hub(self, *, request_options: typing.Optional[RequestOptions] = None) -> NatsHubResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsHubResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.get_nats_hub()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_nats_hub(request_options=request_options)
        return _response.data

    async def upsert_nats_hub(
        self,
        *,
        host: str,
        server_port: typing.Optional[int] = OMIT,
        cluster_port: typing.Optional[int] = OMIT,
        leaf_port: typing.Optional[int] = OMIT,
        mqtt_port: typing.Optional[int] = OMIT,
        http_port: typing.Optional[int] = OMIT,
        js_storage_size: typing.Optional[str] = OMIT,
        js_memory_store_size: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NatsHubResponse:
        """
        Parameters
        ----------
        host : str

        server_port : typing.Optional[int]

        cluster_port : typing.Optional[int]

        leaf_port : typing.Optional[int]

        mqtt_port : typing.Optional[int]

        http_port : typing.Optional[int]

        js_storage_size : typing.Optional[str]
            JetStream max file store (e.g. 10g, 1t). Units m, mb, g, gb, t, tb.

        js_memory_store_size : typing.Optional[str]
            JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsHubResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.upsert_nats_hub(
                host="host",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upsert_nats_hub(
            host=host,
            server_port=server_port,
            cluster_port=cluster_port,
            leaf_port=leaf_port,
            mqtt_port=mqtt_port,
            http_port=http_port,
            js_storage_size=js_storage_size,
            js_memory_store_size=js_memory_store_size,
            request_options=request_options,
        )
        return _response.data

    async def list_all_nats_users(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsAllUsersListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsAllUsersListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.list_all_nats_users()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_nats_users(request_options=request_options)
        return _response.data

    async def list_nats_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsAccountsListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsAccountsListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.list_nats_accounts()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_nats_accounts(request_options=request_options)
        return _response.data

    async def get_nats_account_by_app(
        self, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsAccountResponse:
        """
        Parameters
        ----------
        app_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsAccountResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.get_nats_account_by_app(
                app_name="appName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_nats_account_by_app(app_name, request_options=request_options)
        return _response.data

    async def ensure_nats_account_by_app(
        self,
        app_name: str,
        *,
        nats_rule: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NatsAccountResponse:
        """
        Parameters
        ----------
        app_name : str

        nats_rule : typing.Optional[str]
            Account rule name (defaults to default-account if omitted)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsAccountResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.ensure_nats_account_by_app(
                app_name="appName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ensure_nats_account_by_app(
            app_name, nats_rule=nats_rule, request_options=request_options
        )
        return _response.data

    async def list_nats_users_by_app(
        self, app_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsUsersListResponse:
        """
        Parameters
        ----------
        app_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsUsersListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.list_nats_users_by_app(
                app_name="appName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_nats_users_by_app(app_name, request_options=request_options)
        return _response.data

    async def create_nats_user_by_app(
        self,
        app_name: str,
        *,
        name: str,
        expires_in: typing.Optional[str] = OMIT,
        nats_rule: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NatsUserResponse:
        """
        Parameters
        ----------
        app_name : str

        name : str

        expires_in : typing.Optional[str]

        nats_rule : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsUserResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.create_nats_user_by_app(
                app_name="appName",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_nats_user_by_app(
            app_name, name=name, expires_in=expires_in, nats_rule=nats_rule, request_options=request_options
        )
        return _response.data

    async def get_nats_user_creds(
        self, app_name: str, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsCredsResponse:
        """
        Parameters
        ----------
        app_name : str

        user_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsCredsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.get_nats_user_creds(
                app_name="appName",
                user_name="userName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_nats_user_creds(app_name, user_name, request_options=request_options)
        return _response.data

    async def delete_nats_user_by_app(
        self, app_name: str, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        app_name : str

        user_name : str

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
            await client.nats.delete_nats_user_by_app(
                app_name="appName",
                user_name="userName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_nats_user_by_app(app_name, user_name, request_options=request_options)
        return _response.data

    async def create_nats_mqtt_bearer(
        self,
        app_name: str,
        *,
        name: str,
        expires_in: typing.Optional[str] = OMIT,
        nats_rule: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NatsUserResponse:
        """
        Parameters
        ----------
        app_name : str

        name : str

        expires_in : typing.Optional[str]

        nats_rule : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsUserResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.create_nats_mqtt_bearer(
                app_name="appName",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_nats_mqtt_bearer(
            app_name, name=name, expires_in=expires_in, nats_rule=nats_rule, request_options=request_options
        )
        return _response.data

    async def delete_nats_mqtt_bearer(
        self, app_name: str, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        app_name : str

        user_name : str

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
            await client.nats.delete_nats_mqtt_bearer(
                app_name="appName",
                user_name="userName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_nats_mqtt_bearer(app_name, user_name, request_options=request_options)
        return _response.data

    async def list_nats_account_rules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsAccountRuleListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsAccountRuleListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.list_nats_account_rules()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_nats_account_rules(request_options=request_options)
        return _response.data

    async def create_nats_account_rule(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        info_url: typing.Optional[str] = OMIT,
        max_connections: typing.Optional[int] = OMIT,
        max_leaf_node_connections: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        max_exports: typing.Optional[int] = OMIT,
        max_imports: typing.Optional[int] = OMIT,
        max_msg_payload: typing.Optional[int] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        exports_allow_wildcards: typing.Optional[bool] = OMIT,
        disallow_bearer: typing.Optional[bool] = OMIT,
        response_permissions: typing.Optional[NatsAccountRulePayloadResponsePermissions] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        imports: typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]] = OMIT,
        exports: typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]] = OMIT,
        mem_storage: typing.Optional[int] = OMIT,
        disk_storage: typing.Optional[int] = OMIT,
        streams: typing.Optional[int] = OMIT,
        consumer: typing.Optional[int] = OMIT,
        max_ack_pending: typing.Optional[int] = OMIT,
        mem_max_stream_bytes: typing.Optional[int] = OMIT,
        disk_max_stream_bytes: typing.Optional[int] = OMIT,
        max_bytes_required: typing.Optional[bool] = OMIT,
        tiered_limits: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NatsAccountRulePayload:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        info_url : typing.Optional[str]

        max_connections : typing.Optional[int]

        max_leaf_node_connections : typing.Optional[int]

        max_data : typing.Optional[int]

        max_exports : typing.Optional[int]

        max_imports : typing.Optional[int]

        max_msg_payload : typing.Optional[int]

        max_subscriptions : typing.Optional[int]

        exports_allow_wildcards : typing.Optional[bool]

        disallow_bearer : typing.Optional[bool]

        response_permissions : typing.Optional[NatsAccountRulePayloadResponsePermissions]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        imports : typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]]
            Stream/service imports (NATS account policy)

        exports : typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]]
            Stream/service exports (NATS account policy)

        mem_storage : typing.Optional[int]
            JetStream memory storage limit in bytes

        disk_storage : typing.Optional[int]
            JetStream disk storage limit in bytes

        streams : typing.Optional[int]
            JetStream max streams

        consumer : typing.Optional[int]
            JetStream max consumers

        max_ack_pending : typing.Optional[int]

        mem_max_stream_bytes : typing.Optional[int]

        disk_max_stream_bytes : typing.Optional[int]

        max_bytes_required : typing.Optional[bool]

        tiered_limits : typing.Optional[typing.Dict[str, typing.Any]]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsAccountRulePayload
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.create_nats_account_rule()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_nats_account_rule(
            name=name,
            description=description,
            info_url=info_url,
            max_connections=max_connections,
            max_leaf_node_connections=max_leaf_node_connections,
            max_data=max_data,
            max_exports=max_exports,
            max_imports=max_imports,
            max_msg_payload=max_msg_payload,
            max_subscriptions=max_subscriptions,
            exports_allow_wildcards=exports_allow_wildcards,
            disallow_bearer=disallow_bearer,
            response_permissions=response_permissions,
            resp_max=resp_max,
            resp_ttl=resp_ttl,
            imports=imports,
            exports=exports,
            mem_storage=mem_storage,
            disk_storage=disk_storage,
            streams=streams,
            consumer=consumer,
            max_ack_pending=max_ack_pending,
            mem_max_stream_bytes=mem_max_stream_bytes,
            disk_max_stream_bytes=disk_max_stream_bytes,
            max_bytes_required=max_bytes_required,
            tiered_limits=tiered_limits,
            pub_allow=pub_allow,
            pub_deny=pub_deny,
            sub_allow=sub_allow,
            sub_deny=sub_deny,
            request_options=request_options,
        )
        return _response.data

    async def create_nats_account_rule_yaml(
        self,
        *,
        nats_account_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        nats_account_rule : typing.Optional[core.File]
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
            await client.nats.create_nats_account_rule_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_nats_account_rule_yaml(
            nats_account_rule=nats_account_rule, request_options=request_options
        )
        return _response.data

    async def delete_nats_account_rule(
        self, rule_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Rebinds applications using this rule to default rule and schedules account JWT reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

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
            await client.nats.delete_nats_account_rule(
                rule_name="ruleName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_nats_account_rule(rule_name, request_options=request_options)
        return _response.data

    async def update_nats_account_rule(
        self,
        rule_name: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        info_url: typing.Optional[str] = OMIT,
        max_connections: typing.Optional[int] = OMIT,
        max_leaf_node_connections: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        max_exports: typing.Optional[int] = OMIT,
        max_imports: typing.Optional[int] = OMIT,
        max_msg_payload: typing.Optional[int] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        exports_allow_wildcards: typing.Optional[bool] = OMIT,
        disallow_bearer: typing.Optional[bool] = OMIT,
        response_permissions: typing.Optional[NatsAccountRulePayloadResponsePermissions] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        imports: typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]] = OMIT,
        exports: typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]] = OMIT,
        mem_storage: typing.Optional[int] = OMIT,
        disk_storage: typing.Optional[int] = OMIT,
        streams: typing.Optional[int] = OMIT,
        consumer: typing.Optional[int] = OMIT,
        max_ack_pending: typing.Optional[int] = OMIT,
        mem_max_stream_bytes: typing.Optional[int] = OMIT,
        disk_max_stream_bytes: typing.Optional[int] = OMIT,
        max_bytes_required: typing.Optional[bool] = OMIT,
        tiered_limits: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Returns updated rule immediately and schedules downstream account JWT reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        info_url : typing.Optional[str]

        max_connections : typing.Optional[int]

        max_leaf_node_connections : typing.Optional[int]

        max_data : typing.Optional[int]

        max_exports : typing.Optional[int]

        max_imports : typing.Optional[int]

        max_msg_payload : typing.Optional[int]

        max_subscriptions : typing.Optional[int]

        exports_allow_wildcards : typing.Optional[bool]

        disallow_bearer : typing.Optional[bool]

        response_permissions : typing.Optional[NatsAccountRulePayloadResponsePermissions]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        imports : typing.Optional[typing.Sequence[NatsAccountRulePayloadImportsItem]]
            Stream/service imports (NATS account policy)

        exports : typing.Optional[typing.Sequence[NatsAccountRulePayloadExportsItem]]
            Stream/service exports (NATS account policy)

        mem_storage : typing.Optional[int]
            JetStream memory storage limit in bytes

        disk_storage : typing.Optional[int]
            JetStream disk storage limit in bytes

        streams : typing.Optional[int]
            JetStream max streams

        consumer : typing.Optional[int]
            JetStream max consumers

        max_ack_pending : typing.Optional[int]

        mem_max_stream_bytes : typing.Optional[int]

        disk_max_stream_bytes : typing.Optional[int]

        max_bytes_required : typing.Optional[bool]

        tiered_limits : typing.Optional[typing.Dict[str, typing.Any]]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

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
            await client.nats.update_nats_account_rule(
                rule_name="ruleName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_nats_account_rule(
            rule_name,
            name=name,
            description=description,
            info_url=info_url,
            max_connections=max_connections,
            max_leaf_node_connections=max_leaf_node_connections,
            max_data=max_data,
            max_exports=max_exports,
            max_imports=max_imports,
            max_msg_payload=max_msg_payload,
            max_subscriptions=max_subscriptions,
            exports_allow_wildcards=exports_allow_wildcards,
            disallow_bearer=disallow_bearer,
            response_permissions=response_permissions,
            resp_max=resp_max,
            resp_ttl=resp_ttl,
            imports=imports,
            exports=exports,
            mem_storage=mem_storage,
            disk_storage=disk_storage,
            streams=streams,
            consumer=consumer,
            max_ack_pending=max_ack_pending,
            mem_max_stream_bytes=mem_max_stream_bytes,
            disk_max_stream_bytes=disk_max_stream_bytes,
            max_bytes_required=max_bytes_required,
            tiered_limits=tiered_limits,
            pub_allow=pub_allow,
            pub_deny=pub_deny,
            sub_allow=sub_allow,
            sub_deny=sub_deny,
            request_options=request_options,
        )
        return _response.data

    async def update_nats_account_rule_yaml(
        self,
        rule_name: str,
        *,
        nats_account_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Returns updated rule immediately and schedules downstream account JWT reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        nats_account_rule : typing.Optional[core.File]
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
            await client.nats.update_nats_account_rule_yaml(
                rule_name="ruleName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_nats_account_rule_yaml(
            rule_name, nats_account_rule=nats_account_rule, request_options=request_options
        )
        return _response.data

    async def list_nats_user_rules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NatsUserRuleListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsUserRuleListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.list_nats_user_rules()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_nats_user_rules(request_options=request_options)
        return _response.data

    async def create_nats_user_rule(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        max_payload: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        bearer_token: typing.Optional[bool] = OMIT,
        proxy_required: typing.Optional[bool] = OMIT,
        allowed_connection_types: typing.Optional[
            typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]
        ] = OMIT,
        src: typing.Optional[typing.Sequence[str]] = OMIT,
        times: typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]] = OMIT,
        times_location: typing.Optional[str] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NatsUserRulePayload:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        max_subscriptions : typing.Optional[int]

        max_payload : typing.Optional[int]

        max_data : typing.Optional[int]

        bearer_token : typing.Optional[bool]

        proxy_required : typing.Optional[bool]

        allowed_connection_types : typing.Optional[typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]]

        src : typing.Optional[typing.Sequence[str]]
            Allowed client connection source IP/CIDR

        times : typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]]
            Allowed time windows for connections

        times_location : typing.Optional[str]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        tags : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NatsUserRulePayload
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.nats.create_nats_user_rule()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_nats_user_rule(
            name=name,
            description=description,
            max_subscriptions=max_subscriptions,
            max_payload=max_payload,
            max_data=max_data,
            bearer_token=bearer_token,
            proxy_required=proxy_required,
            allowed_connection_types=allowed_connection_types,
            src=src,
            times=times,
            times_location=times_location,
            resp_max=resp_max,
            resp_ttl=resp_ttl,
            pub_allow=pub_allow,
            pub_deny=pub_deny,
            sub_allow=sub_allow,
            sub_deny=sub_deny,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    async def create_nats_user_rule_yaml(
        self,
        *,
        nats_user_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        nats_user_rule : typing.Optional[core.File]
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
            await client.nats.create_nats_user_rule_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_nats_user_rule_yaml(
            nats_user_rule=nats_user_rule, request_options=request_options
        )
        return _response.data

    async def delete_nats_user_rule(
        self, rule_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Rebinds microservices using this rule to default rule and schedules user JWT+creds reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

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
            await client.nats.delete_nats_user_rule(
                rule_name="ruleName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_nats_user_rule(rule_name, request_options=request_options)
        return _response.data

    async def update_nats_user_rule(
        self,
        rule_name: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        max_subscriptions: typing.Optional[int] = OMIT,
        max_payload: typing.Optional[int] = OMIT,
        max_data: typing.Optional[int] = OMIT,
        bearer_token: typing.Optional[bool] = OMIT,
        proxy_required: typing.Optional[bool] = OMIT,
        allowed_connection_types: typing.Optional[
            typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]
        ] = OMIT,
        src: typing.Optional[typing.Sequence[str]] = OMIT,
        times: typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]] = OMIT,
        times_location: typing.Optional[str] = OMIT,
        resp_max: typing.Optional[int] = OMIT,
        resp_ttl: typing.Optional[int] = OMIT,
        pub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        pub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_allow: typing.Optional[typing.Sequence[str]] = OMIT,
        sub_deny: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Returns updated rule immediately and schedules bound user JWT+creds reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        max_subscriptions : typing.Optional[int]

        max_payload : typing.Optional[int]

        max_data : typing.Optional[int]

        bearer_token : typing.Optional[bool]

        proxy_required : typing.Optional[bool]

        allowed_connection_types : typing.Optional[typing.Sequence[NatsUserRulePayloadAllowedConnectionTypesItem]]

        src : typing.Optional[typing.Sequence[str]]
            Allowed client connection source IP/CIDR

        times : typing.Optional[typing.Sequence[NatsUserRulePayloadTimesItem]]
            Allowed time windows for connections

        times_location : typing.Optional[str]

        resp_max : typing.Optional[int]

        resp_ttl : typing.Optional[int]

        pub_allow : typing.Optional[typing.Sequence[str]]

        pub_deny : typing.Optional[typing.Sequence[str]]

        sub_allow : typing.Optional[typing.Sequence[str]]

        sub_deny : typing.Optional[typing.Sequence[str]]

        tags : typing.Optional[typing.Sequence[str]]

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
            await client.nats.update_nats_user_rule(
                rule_name="ruleName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_nats_user_rule(
            rule_name,
            name=name,
            description=description,
            max_subscriptions=max_subscriptions,
            max_payload=max_payload,
            max_data=max_data,
            bearer_token=bearer_token,
            proxy_required=proxy_required,
            allowed_connection_types=allowed_connection_types,
            src=src,
            times=times,
            times_location=times_location,
            resp_max=resp_max,
            resp_ttl=resp_ttl,
            pub_allow=pub_allow,
            pub_deny=pub_deny,
            sub_allow=sub_allow,
            sub_deny=sub_deny,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    async def update_nats_user_rule_yaml(
        self,
        rule_name: str,
        *,
        nats_user_rule: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Returns updated rule immediately and schedules bound user JWT+creds reissue/reconciliation in background.

        Parameters
        ----------
        rule_name : str

        nats_user_rule : typing.Optional[core.File]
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
            await client.nats.update_nats_user_rule_yaml(
                rule_name="ruleName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_nats_user_rule_yaml(
            rule_name, nats_user_rule=nats_user_rule, request_options=request_options
        )
        return _response.data
