

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.release_workflow_current import ReleaseWorkflowCurrent
from .raw_client import AsyncRawDescriptionsClient, RawDescriptionsClient
from .types.reset_workflow_description_override_request_descriptions import (
    ResetWorkflowDescriptionOverrideRequestDescriptions,
)
from .types.save_workflow_description_override_request_override import SaveWorkflowDescriptionOverrideRequestOverride


OMIT = typing.cast(typing.Any, ...)


class DescriptionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDescriptionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDescriptionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDescriptionsClient
        """
        return self._raw_client

    def reset_workflow_description_override(
        self,
        workflow_id: str,
        description_id: str,
        group_key_path_param: str,
        *,
        if_match: str,
        idempotency_key: str,
        descriptions: ResetWorkflowDescriptionOverrideRequestDescriptions,
        group_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Resets one route-bound description group to its generated value.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        description_id : str
            Route-bound description-set identifier.

        group_key_path_param : str
            Route-bound description group key.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        descriptions : ResetWorkflowDescriptionOverrideRequestDescriptions

        group_key : typing.Optional[str]
            Server supplied from the {groupKey} path parameter; compatibility values are accepted but ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after resetting the description override.

        Examples
        --------
        from fern.descriptions import (
            ResetWorkflowDescriptionOverrideRequestDescriptions,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.descriptions.reset_workflow_description_override(
            workflow_id="workflow-example",
            description_id="description-example",
            group_key_path_param="overview",
            if_match='"1"',
            idempotency_key="example-command-001",
            descriptions=ResetWorkflowDescriptionOverrideRequestDescriptions(
                revision=1,
            ),
        )
        """
        _response = self._raw_client.reset_workflow_description_override(
            workflow_id,
            description_id,
            group_key_path_param,
            if_match=if_match,
            idempotency_key=idempotency_key,
            descriptions=descriptions,
            group_key=group_key,
            request_options=request_options,
        )
        return _response.data

    def save_workflow_description_override(
        self,
        workflow_id: str,
        description_id: str,
        group_key: str,
        *,
        if_match: str,
        idempotency_key: str,
        override: SaveWorkflowDescriptionOverrideRequestOverride,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Saves one route-bound description group override.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        description_id : str
            Route-bound description-set identifier.

        group_key : str
            Route-bound description group key.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        override : SaveWorkflowDescriptionOverrideRequestOverride

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after saving the description override.

        Examples
        --------
        from fern.descriptions import (
            SaveWorkflowDescriptionOverrideRequestOverride,
            SaveWorkflowDescriptionOverrideRequestOverrideDescriptions,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.descriptions.save_workflow_description_override(
            workflow_id="workflow-example",
            description_id="description-example",
            group_key="overview",
            if_match='"1"',
            idempotency_key="example-command-001",
            override=SaveWorkflowDescriptionOverrideRequestOverride(
                descriptions=SaveWorkflowDescriptionOverrideRequestOverrideDescriptions(
                    revision=1,
                ),
                source="source",
            ),
        )
        """
        _response = self._raw_client.save_workflow_description_override(
            workflow_id,
            description_id,
            group_key,
            if_match=if_match,
            idempotency_key=idempotency_key,
            override=override,
            request_options=request_options,
        )
        return _response.data


class AsyncDescriptionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDescriptionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDescriptionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDescriptionsClient
        """
        return self._raw_client

    async def reset_workflow_description_override(
        self,
        workflow_id: str,
        description_id: str,
        group_key_path_param: str,
        *,
        if_match: str,
        idempotency_key: str,
        descriptions: ResetWorkflowDescriptionOverrideRequestDescriptions,
        group_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Resets one route-bound description group to its generated value.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        description_id : str
            Route-bound description-set identifier.

        group_key_path_param : str
            Route-bound description group key.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        descriptions : ResetWorkflowDescriptionOverrideRequestDescriptions

        group_key : typing.Optional[str]
            Server supplied from the {groupKey} path parameter; compatibility values are accepted but ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after resetting the description override.

        Examples
        --------
        import asyncio

        from fern.descriptions import (
            ResetWorkflowDescriptionOverrideRequestDescriptions,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.descriptions.reset_workflow_description_override(
                workflow_id="workflow-example",
                description_id="description-example",
                group_key_path_param="overview",
                if_match='"1"',
                idempotency_key="example-command-001",
                descriptions=ResetWorkflowDescriptionOverrideRequestDescriptions(
                    revision=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reset_workflow_description_override(
            workflow_id,
            description_id,
            group_key_path_param,
            if_match=if_match,
            idempotency_key=idempotency_key,
            descriptions=descriptions,
            group_key=group_key,
            request_options=request_options,
        )
        return _response.data

    async def save_workflow_description_override(
        self,
        workflow_id: str,
        description_id: str,
        group_key: str,
        *,
        if_match: str,
        idempotency_key: str,
        override: SaveWorkflowDescriptionOverrideRequestOverride,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReleaseWorkflowCurrent:
        """
        Saves one route-bound description group override.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        description_id : str
            Route-bound description-set identifier.

        group_key : str
            Route-bound description group key.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        override : SaveWorkflowDescriptionOverrideRequestOverride

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCurrent
            Workflow state after saving the description override.

        Examples
        --------
        import asyncio

        from fern.descriptions import (
            SaveWorkflowDescriptionOverrideRequestOverride,
            SaveWorkflowDescriptionOverrideRequestOverrideDescriptions,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.descriptions.save_workflow_description_override(
                workflow_id="workflow-example",
                description_id="description-example",
                group_key="overview",
                if_match='"1"',
                idempotency_key="example-command-001",
                override=SaveWorkflowDescriptionOverrideRequestOverride(
                    descriptions=SaveWorkflowDescriptionOverrideRequestOverrideDescriptions(
                        revision=1,
                    ),
                    source="source",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.save_workflow_description_override(
            workflow_id,
            description_id,
            group_key,
            if_match=if_match,
            idempotency_key=idempotency_key,
            override=override,
            request_options=request_options,
        )
        return _response.data
