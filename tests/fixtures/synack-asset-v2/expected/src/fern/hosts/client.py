

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.array_of_scope_rules import ArrayOfScopeRules
from ..types.asset_uid import AssetUid
from ..types.operation_user_uid import OperationUserUid
from ..types.port import Port
from ..types.port_number import PortNumber
from ..types.port_observed_state import PortObservedState
from ..types.port_protocol import PortProtocol
from ..types.scope import Scope
from ..types.scope_rule import ScopeRule
from ..types.scope_rule_applicability import ScopeRuleApplicability
from ..types.scope_rule_inclusion import ScopeRuleInclusion
from ..types.uid import Uid
from ..types.web_rule import WebRule
from .raw_client import AsyncRawHostsClient, RawHostsClient
from .types.get_scope_rules_request_sort import GetScopeRulesRequestSort
from .types.get_scope_rules_request_sort_dir import GetScopeRulesRequestSortDir


OMIT = typing.cast(typing.Any, ...)


class HostsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHostsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHostsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHostsClient
        """
        return self._raw_client

    def put_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        if_match: str,
        scope: Scope,
        observed_state: PortObservedState,
        number: typing.Optional[PortNumber] = OMIT,
        protocol: typing.Optional[PortProtocol] = OMIT,
        service: typing.Optional[str] = OMIT,
        detected_service: typing.Optional[str] = OMIT,
        detected_product_name: typing.Optional[str] = OMIT,
        detected_product_version: typing.Optional[str] = OMIT,
        detected_product_confidence_level: typing.Optional[int] = OMIT,
        detected_product_cpe: typing.Optional[str] = OMIT,
        service_banner: typing.Optional[str] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[Port]:
        """
        Upsert a port to a host asset. Will return 409 status if the asset is not a single host (i.e. a CIDR).

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        port_number : PortNumber
            Port number.

        port_protocol : PortProtocol
            Port protocol.

        if_match : str
            Used to prevent the lost-update problem. The operation will only
            continue if the ETag of the resource matches the supplied value;
            other was a 412 status will be returned. Provide a returned
            ETag value or * to force the operation.

        scope : Scope

        observed_state : PortObservedState

        number : typing.Optional[PortNumber]

        protocol : typing.Optional[PortProtocol]

        service : typing.Optional[str]
            Name of (expected) service running on port. Will use the [Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) for well-known ports.

        detected_service : typing.Optional[str]
            Name of detected service running on port according to fingerprinting.

        detected_product_name : typing.Optional[str]
            Name of software product running on port according to fingerprinting.

        detected_product_version : typing.Optional[str]
            Version of software product running on port according to fingerprinting.

        detected_product_confidence_level : typing.Optional[int]
            Confidence level of detected product on port according to fingerprinting.

        detected_product_cpe : typing.Optional[str]
            CPE for detected product according to fingerprinting.

        service_banner : typing.Optional[str]
            Port banner according to fingerprinting.

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Port]
            The current state of a host port.

        Examples
        --------
        from fern import FernApi, PortObservedState, PortProtocol, Scope

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hosts.put_host_port(
            asset_uid="assetUid",
            port_number=1,
            port_protocol=PortProtocol.TCP,
            if_match="If-Match",
            scope=Scope.IN,
            observed_state=PortObservedState.OPEN,
        )
        """
        _response = self._raw_client.put_host_port(
            asset_uid,
            port_number,
            port_protocol,
            if_match=if_match,
            scope=scope,
            observed_state=observed_state,
            number=number,
            protocol=protocol,
            service=service,
            detected_service=detected_service,
            detected_product_name=detected_product_name,
            detected_product_version=detected_product_version,
            detected_product_confidence_level=detected_product_confidence_level,
            detected_product_cpe=detected_product_cpe,
            service_banner=service_banner,
            updated_at=updated_at,
            updated_by=updated_by,
            created_at=created_at,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    def delete_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a port from a host asset. Will return 409 status if the asset is not a single host (i.e. a CIDR).

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        port_number : PortNumber
            Port number.

        port_protocol : PortProtocol
            Port protocol.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, PortProtocol

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hosts.delete_host_port(
            asset_uid="assetUid",
            port_number=1,
            port_protocol=PortProtocol.TCP,
        )
        """
        _response = self._raw_client.delete_host_port(
            asset_uid, port_number, port_protocol, request_options=request_options
        )
        return _response.data

    def patch_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        if_match: str,
        scope: typing.Optional[Scope] = OMIT,
        service: typing.Optional[str] = OMIT,
        observed_state: typing.Optional[PortObservedState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Port:
        """
        Update properties of a port belonging a single-IP host asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        port_number : PortNumber
            Port number.

        port_protocol : PortProtocol
            Port protocol.

        if_match : str
            Used to prevent the lost-update problem. The operation will only
            continue if the ETag of the resource matches the supplied value;
            other was a 412 status will be returned. Provide a returned
            ETag value or * to force the operation.

        scope : typing.Optional[Scope]

        service : typing.Optional[str]
            Name of service running on port. Will use the [Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) for well-known ports.

        observed_state : typing.Optional[PortObservedState]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Port
            The current state of a host port.

        Examples
        --------
        from fern import FernApi, PortProtocol

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hosts.patch_host_port(
            asset_uid="assetUid",
            port_number=1,
            port_protocol=PortProtocol.TCP,
            if_match="If-Match",
        )
        """
        _response = self._raw_client.patch_host_port(
            asset_uid,
            port_number,
            port_protocol,
            if_match=if_match,
            scope=scope,
            service=service,
            observed_state=observed_state,
            request_options=request_options,
        )
        return _response.data

    def get_scope_rules(
        self,
        asset_uid: AssetUid,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetScopeRulesRequestSort] = None,
        sort_dir: typing.Optional[GetScopeRulesRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfScopeRules:
        """
        Gets a list of all scope rules for a host or web application asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetScopeRulesRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetScopeRulesRequestSortDir]
            Direction of sort-order for items in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfScopeRules
            Paginated scope rules of a host with CIDRs or web application asset.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hosts.get_scope_rules(
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.get_scope_rules(
            asset_uid, per_page=per_page, page=page, sort=sort, sort_dir=sort_dir, request_options=request_options
        )
        return _response.data

    def post_scope_rule(
        self,
        asset_uid: AssetUid,
        *,
        rule: WebRule,
        scope: ScopeRuleInclusion,
        applies_to: ScopeRuleApplicability,
        uid: typing.Optional[Uid] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScopeRule:
        """
        Adds a scope rule to a web application or host asset. Returns a 409 status code if the asset is not one of these expected types.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        rule : WebRule
            A textual definition of the scope rule. Format will vary by assetType.

        scope : ScopeRuleInclusion

        applies_to : ScopeRuleApplicability

        uid : typing.Optional[Uid]

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScopeRule
            The current state of a scope rule.

        Examples
        --------
        from fern import FernApi, ScopeRuleApplicability, ScopeRuleInclusion

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hosts.post_scope_rule(
            asset_uid="assetUid",
            rule="rule",
            scope=ScopeRuleInclusion.IN,
            applies_to=ScopeRuleApplicability.SCANNERS,
        )
        """
        _response = self._raw_client.post_scope_rule(
            asset_uid,
            rule=rule,
            scope=scope,
            applies_to=applies_to,
            uid=uid,
            updated_at=updated_at,
            updated_by=updated_by,
            created_at=created_at,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    def get_scope_rule(
        self, scope_rule_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScopeRule:
        """
        Retrieve a scope rule.

        Parameters
        ----------
        scope_rule_uid : Uid
            Unique identifier for a scope rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScopeRule
            The current state of a scope rule.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hosts.get_scope_rule(
            scope_rule_uid="scopeRuleUid",
        )
        """
        _response = self._raw_client.get_scope_rule(scope_rule_uid, request_options=request_options)
        return _response.data

    def delete_scope_rule(
        self, scope_rule_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a scope rule from a host or web application asset. Will return a 409 status code if the type is not one of these expected types.

        Parameters
        ----------
        scope_rule_uid : Uid
            Unique identifier for a scope rule.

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
        client.hosts.delete_scope_rule(
            scope_rule_uid="scopeRuleUid",
        )
        """
        _response = self._raw_client.delete_scope_rule(scope_rule_uid, request_options=request_options)
        return _response.data

    def patch_scope_rule(
        self,
        scope_rule_uid: Uid,
        *,
        rule: typing.Optional[str] = OMIT,
        scope: typing.Optional[ScopeRuleInclusion] = OMIT,
        applies_to: typing.Optional[ScopeRuleApplicability] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScopeRule:
        """
        Patch properties of a scope rule for a host asset with CIDRs or web application asset. Will return a 409 status code if the type is not one of these expected types.

        Parameters
        ----------
        scope_rule_uid : Uid
            Unique identifier for a scope rule.

        rule : typing.Optional[str]
            A textual definition of the scope rule. Format will vary by assetType.

        scope : typing.Optional[ScopeRuleInclusion]

        applies_to : typing.Optional[ScopeRuleApplicability]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScopeRule
            The current state of a scope rule.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hosts.patch_scope_rule(
            scope_rule_uid="scopeRuleUid",
        )
        """
        _response = self._raw_client.patch_scope_rule(
            scope_rule_uid, rule=rule, scope=scope, applies_to=applies_to, request_options=request_options
        )
        return _response.data


class AsyncHostsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHostsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHostsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHostsClient
        """
        return self._raw_client

    async def put_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        if_match: str,
        scope: Scope,
        observed_state: PortObservedState,
        number: typing.Optional[PortNumber] = OMIT,
        protocol: typing.Optional[PortProtocol] = OMIT,
        service: typing.Optional[str] = OMIT,
        detected_service: typing.Optional[str] = OMIT,
        detected_product_name: typing.Optional[str] = OMIT,
        detected_product_version: typing.Optional[str] = OMIT,
        detected_product_confidence_level: typing.Optional[int] = OMIT,
        detected_product_cpe: typing.Optional[str] = OMIT,
        service_banner: typing.Optional[str] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[Port]:
        """
        Upsert a port to a host asset. Will return 409 status if the asset is not a single host (i.e. a CIDR).

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        port_number : PortNumber
            Port number.

        port_protocol : PortProtocol
            Port protocol.

        if_match : str
            Used to prevent the lost-update problem. The operation will only
            continue if the ETag of the resource matches the supplied value;
            other was a 412 status will be returned. Provide a returned
            ETag value or * to force the operation.

        scope : Scope

        observed_state : PortObservedState

        number : typing.Optional[PortNumber]

        protocol : typing.Optional[PortProtocol]

        service : typing.Optional[str]
            Name of (expected) service running on port. Will use the [Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) for well-known ports.

        detected_service : typing.Optional[str]
            Name of detected service running on port according to fingerprinting.

        detected_product_name : typing.Optional[str]
            Name of software product running on port according to fingerprinting.

        detected_product_version : typing.Optional[str]
            Version of software product running on port according to fingerprinting.

        detected_product_confidence_level : typing.Optional[int]
            Confidence level of detected product on port according to fingerprinting.

        detected_product_cpe : typing.Optional[str]
            CPE for detected product according to fingerprinting.

        service_banner : typing.Optional[str]
            Port banner according to fingerprinting.

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Port]
            The current state of a host port.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PortObservedState, PortProtocol, Scope

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hosts.put_host_port(
                asset_uid="assetUid",
                port_number=1,
                port_protocol=PortProtocol.TCP,
                if_match="If-Match",
                scope=Scope.IN,
                observed_state=PortObservedState.OPEN,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_host_port(
            asset_uid,
            port_number,
            port_protocol,
            if_match=if_match,
            scope=scope,
            observed_state=observed_state,
            number=number,
            protocol=protocol,
            service=service,
            detected_service=detected_service,
            detected_product_name=detected_product_name,
            detected_product_version=detected_product_version,
            detected_product_confidence_level=detected_product_confidence_level,
            detected_product_cpe=detected_product_cpe,
            service_banner=service_banner,
            updated_at=updated_at,
            updated_by=updated_by,
            created_at=created_at,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    async def delete_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a port from a host asset. Will return 409 status if the asset is not a single host (i.e. a CIDR).

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        port_number : PortNumber
            Port number.

        port_protocol : PortProtocol
            Port protocol.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PortProtocol

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hosts.delete_host_port(
                asset_uid="assetUid",
                port_number=1,
                port_protocol=PortProtocol.TCP,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_host_port(
            asset_uid, port_number, port_protocol, request_options=request_options
        )
        return _response.data

    async def patch_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        if_match: str,
        scope: typing.Optional[Scope] = OMIT,
        service: typing.Optional[str] = OMIT,
        observed_state: typing.Optional[PortObservedState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Port:
        """
        Update properties of a port belonging a single-IP host asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        port_number : PortNumber
            Port number.

        port_protocol : PortProtocol
            Port protocol.

        if_match : str
            Used to prevent the lost-update problem. The operation will only
            continue if the ETag of the resource matches the supplied value;
            other was a 412 status will be returned. Provide a returned
            ETag value or * to force the operation.

        scope : typing.Optional[Scope]

        service : typing.Optional[str]
            Name of service running on port. Will use the [Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) for well-known ports.

        observed_state : typing.Optional[PortObservedState]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Port
            The current state of a host port.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PortProtocol

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hosts.patch_host_port(
                asset_uid="assetUid",
                port_number=1,
                port_protocol=PortProtocol.TCP,
                if_match="If-Match",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_host_port(
            asset_uid,
            port_number,
            port_protocol,
            if_match=if_match,
            scope=scope,
            service=service,
            observed_state=observed_state,
            request_options=request_options,
        )
        return _response.data

    async def get_scope_rules(
        self,
        asset_uid: AssetUid,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetScopeRulesRequestSort] = None,
        sort_dir: typing.Optional[GetScopeRulesRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfScopeRules:
        """
        Gets a list of all scope rules for a host or web application asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetScopeRulesRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetScopeRulesRequestSortDir]
            Direction of sort-order for items in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfScopeRules
            Paginated scope rules of a host with CIDRs or web application asset.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hosts.get_scope_rules(
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_scope_rules(
            asset_uid, per_page=per_page, page=page, sort=sort, sort_dir=sort_dir, request_options=request_options
        )
        return _response.data

    async def post_scope_rule(
        self,
        asset_uid: AssetUid,
        *,
        rule: WebRule,
        scope: ScopeRuleInclusion,
        applies_to: ScopeRuleApplicability,
        uid: typing.Optional[Uid] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScopeRule:
        """
        Adds a scope rule to a web application or host asset. Returns a 409 status code if the asset is not one of these expected types.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        rule : WebRule
            A textual definition of the scope rule. Format will vary by assetType.

        scope : ScopeRuleInclusion

        applies_to : ScopeRuleApplicability

        uid : typing.Optional[Uid]

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScopeRule
            The current state of a scope rule.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ScopeRuleApplicability, ScopeRuleInclusion

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hosts.post_scope_rule(
                asset_uid="assetUid",
                rule="rule",
                scope=ScopeRuleInclusion.IN,
                applies_to=ScopeRuleApplicability.SCANNERS,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_scope_rule(
            asset_uid,
            rule=rule,
            scope=scope,
            applies_to=applies_to,
            uid=uid,
            updated_at=updated_at,
            updated_by=updated_by,
            created_at=created_at,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    async def get_scope_rule(
        self, scope_rule_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ScopeRule:
        """
        Retrieve a scope rule.

        Parameters
        ----------
        scope_rule_uid : Uid
            Unique identifier for a scope rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScopeRule
            The current state of a scope rule.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hosts.get_scope_rule(
                scope_rule_uid="scopeRuleUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_scope_rule(scope_rule_uid, request_options=request_options)
        return _response.data

    async def delete_scope_rule(
        self, scope_rule_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a scope rule from a host or web application asset. Will return a 409 status code if the type is not one of these expected types.

        Parameters
        ----------
        scope_rule_uid : Uid
            Unique identifier for a scope rule.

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
            await client.hosts.delete_scope_rule(
                scope_rule_uid="scopeRuleUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_scope_rule(scope_rule_uid, request_options=request_options)
        return _response.data

    async def patch_scope_rule(
        self,
        scope_rule_uid: Uid,
        *,
        rule: typing.Optional[str] = OMIT,
        scope: typing.Optional[ScopeRuleInclusion] = OMIT,
        applies_to: typing.Optional[ScopeRuleApplicability] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScopeRule:
        """
        Patch properties of a scope rule for a host asset with CIDRs or web application asset. Will return a 409 status code if the type is not one of these expected types.

        Parameters
        ----------
        scope_rule_uid : Uid
            Unique identifier for a scope rule.

        rule : typing.Optional[str]
            A textual definition of the scope rule. Format will vary by assetType.

        scope : typing.Optional[ScopeRuleInclusion]

        applies_to : typing.Optional[ScopeRuleApplicability]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScopeRule
            The current state of a scope rule.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hosts.patch_scope_rule(
                scope_rule_uid="scopeRuleUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_scope_rule(
            scope_rule_uid, rule=rule, scope=scope, applies_to=applies_to, request_options=request_options
        )
        return _response.data
