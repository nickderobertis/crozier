

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.discovery_policy import DiscoveryPolicy
from .raw_client import AsyncRawDiscoveryPolicyClient, RawDiscoveryPolicyClient
from .types.delete_topologies_by_id_discovery_policy_exclusions_response import (
    DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse,
)
from .types.patch_topologies_by_id_discovery_policy_request_attachments_item import (
    PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem,
)
from .types.patch_topologies_by_id_discovery_policy_request_scope import PatchTopologiesByIdDiscoveryPolicyRequestScope
from .types.patch_topologies_by_id_discovery_policy_response import PatchTopologiesByIdDiscoveryPolicyResponse
from .types.post_topologies_by_id_discovery_policy_exclusions_response import (
    PostTopologiesByIdDiscoveryPolicyExclusionsResponse,
)


OMIT = typing.cast(typing.Any, ...)


class DiscoveryPolicyClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDiscoveryPolicyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDiscoveryPolicyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDiscoveryPolicyClient
        """
        return self._raw_client

    def get_topologies_by_id_discovery_policy(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DiscoveryPolicy:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiscoveryPolicy
            Discovery policy

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.discovery_policy.get_topologies_by_id_discovery_policy(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_discovery_policy(id, request_options=request_options)
        return _response.data

    def patch_topologies_by_id_discovery_policy(
        self,
        id_path_param: str,
        *,
        scope: PatchTopologiesByIdDiscoveryPolicyRequestScope,
        id: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem]] = OMIT,
        label: typing.Optional[str] = OMIT,
        suppressed_attachments: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchTopologiesByIdDiscoveryPolicyResponse:
        """
        Parameters
        ----------
        id_path_param : str

        scope : PatchTopologiesByIdDiscoveryPolicyRequestScope

        id : typing.Optional[str]

        attachments : typing.Optional[typing.Sequence[PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem]]

        label : typing.Optional[str]

        suppressed_attachments : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchTopologiesByIdDiscoveryPolicyResponse
            Effective policy after update

        Examples
        --------
        from fern.discovery_policy import PatchTopologiesByIdDiscoveryPolicyRequestScope

        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.discovery_policy.patch_topologies_by_id_discovery_policy(
            id_path_param="id",
            scope=PatchTopologiesByIdDiscoveryPolicyRequestScope.TOPOLOGY,
        )
        """
        _response = self._raw_client.patch_topologies_by_id_discovery_policy(
            id_path_param,
            scope=scope,
            id=id,
            attachments=attachments,
            label=label,
            suppressed_attachments=suppressed_attachments,
            request_options=request_options,
        )
        return _response.data

    def post_topologies_by_id_discovery_policy_exclusions(
        self,
        id: str,
        *,
        mgmt_ip: typing.Optional[str] = OMIT,
        chassis_id: typing.Optional[str] = OMIT,
        sys_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostTopologiesByIdDiscoveryPolicyExclusionsResponse:
        """
        Parameters
        ----------
        id : str

        mgmt_ip : typing.Optional[str]

        chassis_id : typing.Optional[str]

        sys_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostTopologiesByIdDiscoveryPolicyExclusionsResponse
            Current exclusions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.discovery_policy.post_topologies_by_id_discovery_policy_exclusions(
            id="id",
        )
        """
        _response = self._raw_client.post_topologies_by_id_discovery_policy_exclusions(
            id, mgmt_ip=mgmt_ip, chassis_id=chassis_id, sys_name=sys_name, request_options=request_options
        )
        return _response.data

    def delete_topologies_by_id_discovery_policy_exclusions(
        self,
        id: str,
        *,
        mgmt_ip: typing.Optional[str] = OMIT,
        chassis_id: typing.Optional[str] = OMIT,
        sys_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse:
        """
        Parameters
        ----------
        id : str

        mgmt_ip : typing.Optional[str]

        chassis_id : typing.Optional[str]

        sys_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse
            Current exclusions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.discovery_policy.delete_topologies_by_id_discovery_policy_exclusions(
            id="id",
        )
        """
        _response = self._raw_client.delete_topologies_by_id_discovery_policy_exclusions(
            id, mgmt_ip=mgmt_ip, chassis_id=chassis_id, sys_name=sys_name, request_options=request_options
        )
        return _response.data


class AsyncDiscoveryPolicyClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDiscoveryPolicyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDiscoveryPolicyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDiscoveryPolicyClient
        """
        return self._raw_client

    async def get_topologies_by_id_discovery_policy(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DiscoveryPolicy:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiscoveryPolicy
            Discovery policy

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.discovery_policy.get_topologies_by_id_discovery_policy(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_discovery_policy(id, request_options=request_options)
        return _response.data

    async def patch_topologies_by_id_discovery_policy(
        self,
        id_path_param: str,
        *,
        scope: PatchTopologiesByIdDiscoveryPolicyRequestScope,
        id: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem]] = OMIT,
        label: typing.Optional[str] = OMIT,
        suppressed_attachments: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchTopologiesByIdDiscoveryPolicyResponse:
        """
        Parameters
        ----------
        id_path_param : str

        scope : PatchTopologiesByIdDiscoveryPolicyRequestScope

        id : typing.Optional[str]

        attachments : typing.Optional[typing.Sequence[PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem]]

        label : typing.Optional[str]

        suppressed_attachments : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchTopologiesByIdDiscoveryPolicyResponse
            Effective policy after update

        Examples
        --------
        import asyncio

        from fern.discovery_policy import PatchTopologiesByIdDiscoveryPolicyRequestScope

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.discovery_policy.patch_topologies_by_id_discovery_policy(
                id_path_param="id",
                scope=PatchTopologiesByIdDiscoveryPolicyRequestScope.TOPOLOGY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_topologies_by_id_discovery_policy(
            id_path_param,
            scope=scope,
            id=id,
            attachments=attachments,
            label=label,
            suppressed_attachments=suppressed_attachments,
            request_options=request_options,
        )
        return _response.data

    async def post_topologies_by_id_discovery_policy_exclusions(
        self,
        id: str,
        *,
        mgmt_ip: typing.Optional[str] = OMIT,
        chassis_id: typing.Optional[str] = OMIT,
        sys_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostTopologiesByIdDiscoveryPolicyExclusionsResponse:
        """
        Parameters
        ----------
        id : str

        mgmt_ip : typing.Optional[str]

        chassis_id : typing.Optional[str]

        sys_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostTopologiesByIdDiscoveryPolicyExclusionsResponse
            Current exclusions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.discovery_policy.post_topologies_by_id_discovery_policy_exclusions(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies_by_id_discovery_policy_exclusions(
            id, mgmt_ip=mgmt_ip, chassis_id=chassis_id, sys_name=sys_name, request_options=request_options
        )
        return _response.data

    async def delete_topologies_by_id_discovery_policy_exclusions(
        self,
        id: str,
        *,
        mgmt_ip: typing.Optional[str] = OMIT,
        chassis_id: typing.Optional[str] = OMIT,
        sys_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse:
        """
        Parameters
        ----------
        id : str

        mgmt_ip : typing.Optional[str]

        chassis_id : typing.Optional[str]

        sys_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse
            Current exclusions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.discovery_policy.delete_topologies_by_id_discovery_policy_exclusions(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_topologies_by_id_discovery_policy_exclusions(
            id, mgmt_ip=mgmt_ip, chassis_id=chassis_id, sys_name=sys_name, request_options=request_options
        )
        return _response.data
