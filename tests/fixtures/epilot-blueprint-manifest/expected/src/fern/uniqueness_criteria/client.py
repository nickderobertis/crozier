

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.uniqueness_criteria import UniquenessCriteria
from ..types.uniqueness_criteria_resource_type import UniquenessCriteriaResourceType
from .raw_client import AsyncRawUniquenessCriteriaClient, RawUniquenessCriteriaClient
from .types.list_uniqueness_criteria_response import ListUniquenessCriteriaResponse


OMIT = typing.cast(typing.Any, ...)


class UniquenessCriteriaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUniquenessCriteriaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUniquenessCriteriaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUniquenessCriteriaClient
        """
        return self._raw_client

    def list_uniqueness_criteria(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListUniquenessCriteriaResponse:
        """
        List all custom uniqueness criteria configured for the caller's organization.
        These overrides are applied during install (V2 and V3) when matching incoming
        resources against existing ones in the destination org, replacing the default
        per-resource-type field set with the caller's chosen fields (AND-combined).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUniquenessCriteriaResponse
            All configured criteria for the org

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uniqueness_criteria.list_uniqueness_criteria()
        """
        _response = self._raw_client.list_uniqueness_criteria(request_options=request_options)
        return _response.data

    def get_uniqueness_criteria(
        self, resource_type: UniquenessCriteriaResourceType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UniquenessCriteria:
        """
        Get the configured uniqueness criteria for a specific resource type, if any.

        Parameters
        ----------
        resource_type : UniquenessCriteriaResourceType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UniquenessCriteria
            Configured criteria for the resource type

        Examples
        --------
        from fern import FernApi, UniquenessCriteriaResourceType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uniqueness_criteria.get_uniqueness_criteria(
            resource_type=UniquenessCriteriaResourceType.EMAILTEMPLATE,
        )
        """
        _response = self._raw_client.get_uniqueness_criteria(resource_type, request_options=request_options)
        return _response.data

    def put_uniqueness_criteria(
        self,
        resource_type: UniquenessCriteriaResourceType,
        *,
        fields: typing.Sequence[str],
        propagated_to: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UniquenessCriteria:
        """
        Set or replace the uniqueness criteria for a resource type. The provided fields
        must be valid attributes on the resource's schema (the UI typically loads the
        schema to populate options). All listed fields are AND-combined during matching.

        Parameters
        ----------
        resource_type : UniquenessCriteriaResourceType

        fields : typing.Sequence[str]

        propagated_to : typing.Optional[typing.Sequence[str]]
            Org IDs this rule was also applied to (the UI's "Also apply to"
            selection). Stored so the selection survives reloads; each target
            org still holds its own criteria row.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UniquenessCriteria
            Stored criteria

        Examples
        --------
        from fern import FernApi, UniquenessCriteriaResourceType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uniqueness_criteria.put_uniqueness_criteria(
            resource_type=UniquenessCriteriaResourceType.EMAILTEMPLATE,
            fields=["fields"],
        )
        """
        _response = self._raw_client.put_uniqueness_criteria(
            resource_type, fields=fields, propagated_to=propagated_to, request_options=request_options
        )
        return _response.data

    def delete_uniqueness_criteria(
        self, resource_type: UniquenessCriteriaResourceType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove the custom criteria for a resource type, reverting to the default fields.

        Parameters
        ----------
        resource_type : UniquenessCriteriaResourceType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, UniquenessCriteriaResourceType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uniqueness_criteria.delete_uniqueness_criteria(
            resource_type=UniquenessCriteriaResourceType.EMAILTEMPLATE,
        )
        """
        _response = self._raw_client.delete_uniqueness_criteria(resource_type, request_options=request_options)
        return _response.data


class AsyncUniquenessCriteriaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUniquenessCriteriaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUniquenessCriteriaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUniquenessCriteriaClient
        """
        return self._raw_client

    async def list_uniqueness_criteria(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListUniquenessCriteriaResponse:
        """
        List all custom uniqueness criteria configured for the caller's organization.
        These overrides are applied during install (V2 and V3) when matching incoming
        resources against existing ones in the destination org, replacing the default
        per-resource-type field set with the caller's chosen fields (AND-combined).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUniquenessCriteriaResponse
            All configured criteria for the org

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uniqueness_criteria.list_uniqueness_criteria()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_uniqueness_criteria(request_options=request_options)
        return _response.data

    async def get_uniqueness_criteria(
        self, resource_type: UniquenessCriteriaResourceType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UniquenessCriteria:
        """
        Get the configured uniqueness criteria for a specific resource type, if any.

        Parameters
        ----------
        resource_type : UniquenessCriteriaResourceType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UniquenessCriteria
            Configured criteria for the resource type

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UniquenessCriteriaResourceType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uniqueness_criteria.get_uniqueness_criteria(
                resource_type=UniquenessCriteriaResourceType.EMAILTEMPLATE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_uniqueness_criteria(resource_type, request_options=request_options)
        return _response.data

    async def put_uniqueness_criteria(
        self,
        resource_type: UniquenessCriteriaResourceType,
        *,
        fields: typing.Sequence[str],
        propagated_to: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UniquenessCriteria:
        """
        Set or replace the uniqueness criteria for a resource type. The provided fields
        must be valid attributes on the resource's schema (the UI typically loads the
        schema to populate options). All listed fields are AND-combined during matching.

        Parameters
        ----------
        resource_type : UniquenessCriteriaResourceType

        fields : typing.Sequence[str]

        propagated_to : typing.Optional[typing.Sequence[str]]
            Org IDs this rule was also applied to (the UI's "Also apply to"
            selection). Stored so the selection survives reloads; each target
            org still holds its own criteria row.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UniquenessCriteria
            Stored criteria

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UniquenessCriteriaResourceType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uniqueness_criteria.put_uniqueness_criteria(
                resource_type=UniquenessCriteriaResourceType.EMAILTEMPLATE,
                fields=["fields"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_uniqueness_criteria(
            resource_type, fields=fields, propagated_to=propagated_to, request_options=request_options
        )
        return _response.data

    async def delete_uniqueness_criteria(
        self, resource_type: UniquenessCriteriaResourceType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Remove the custom criteria for a resource type, reverting to the default fields.

        Parameters
        ----------
        resource_type : UniquenessCriteriaResourceType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UniquenessCriteriaResourceType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uniqueness_criteria.delete_uniqueness_criteria(
                resource_type=UniquenessCriteriaResourceType.EMAILTEMPLATE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_uniqueness_criteria(resource_type, request_options=request_options)
        return _response.data
