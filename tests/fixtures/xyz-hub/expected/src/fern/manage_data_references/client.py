

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.data_reference import DataReference
from .raw_client import AsyncRawManageDataReferencesClient, RawManageDataReferencesClient


OMIT = typing.cast(typing.Any, ...)


class ManageDataReferencesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManageDataReferencesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManageDataReferencesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManageDataReferencesClient
        """
        return self._raw_client

    def query_data_references(
        self,
        *,
        entity_id: str,
        only_stale: typing.Optional[bool] = None,
        start_version: typing.Optional[int] = None,
        end_version: typing.Optional[int] = None,
        source_system: typing.Optional[str] = None,
        target_system: typing.Optional[str] = None,
        content_type: typing.Optional[str] = None,
        object_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DataReference]:
        """
        Queries for Data References

        Parameters
        ----------
        entity_id : str

        only_stale : typing.Optional[bool]
            If set to true, only stale Data References are returned. Default is false.

        start_version : typing.Optional[int]

        end_version : typing.Optional[int]

        source_system : typing.Optional[str]

        target_system : typing.Optional[str]

        content_type : typing.Optional[str]

        object_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DataReference]
            Data Reference list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_data_references.query_data_references(
            entity_id="hrn:here:data::olp-here:CATALOG_ID:LAYER_ID",
            start_version=123,
            end_version=456,
            source_system="IML",
            target_system="S3",
            content_type="application/geo+json-seq",
            object_type="features",
        )
        """
        _response = self._raw_client.query_data_references(
            entity_id=entity_id,
            only_stale=only_stale,
            start_version=start_version,
            end_version=end_version,
            source_system=source_system,
            target_system=target_system,
            content_type=content_type,
            object_type=object_type,
            request_options=request_options,
        )
        return _response.data

    def create_data_reference(
        self,
        *,
        entity_id: str,
        is_patch: bool,
        end_version: int,
        object_type: str,
        content_type: str,
        location: str,
        source_system: str,
        target_system: str,
        id: typing.Optional[str] = OMIT,
        start_version: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataReference:
        """
        Creates a Data Reference

        Parameters
        ----------
        entity_id : str
            HERE entity identifier (HRN format)

        is_patch : bool
            Indicates whether this reference represents a patch dataset

        end_version : int
            Ending version of data

        object_type : str
            Type of stored objects

        content_type : str
            MIME type of stored content

        location : str
            Storage location URI

        source_system : str
            Source system name

        target_system : str
            Target system name

        id : typing.Optional[str]
            Unique identifier. If not provided, it will be generated automatically.

        start_version : typing.Optional[int]
            Starting version of data (optional)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataReference
            A Data Reference

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_data_references.create_data_reference(
            entity_id="hrn:here:data::olp-here:CATALOG_ID:LAYER_ID",
            is_patch=True,
            end_version=134,
            object_type="features",
            content_type="application/geo+json-seq",
            location="s3://bucket/prefix/to/files",
            source_system="IML",
            target_system="S3",
        )
        """
        _response = self._raw_client.create_data_reference(
            entity_id=entity_id,
            is_patch=is_patch,
            end_version=end_version,
            object_type=object_type,
            content_type=content_type,
            location=location,
            source_system=source_system,
            target_system=target_system,
            id=id,
            start_version=start_version,
            request_options=request_options,
        )
        return _response.data

    def get_data_reference(
        self, reference_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DataReference:
        """
        Gets a single Data Reference

        Parameters
        ----------
        reference_id : str
            The unique identifier of the Data Reference.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataReference
            A Data Reference

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.manage_data_references.get_data_reference(
            reference_id="referenceId",
        )
        """
        _response = self._raw_client.get_data_reference(reference_id, request_options=request_options)
        return _response.data

    def delete_data_reference(
        self, reference_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a single Data Reference

        Parameters
        ----------
        reference_id : str
            The unique identifier of the Data Reference.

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
        client.manage_data_references.delete_data_reference(
            reference_id="referenceId",
        )
        """
        _response = self._raw_client.delete_data_reference(reference_id, request_options=request_options)
        return _response.data


class AsyncManageDataReferencesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManageDataReferencesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManageDataReferencesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManageDataReferencesClient
        """
        return self._raw_client

    async def query_data_references(
        self,
        *,
        entity_id: str,
        only_stale: typing.Optional[bool] = None,
        start_version: typing.Optional[int] = None,
        end_version: typing.Optional[int] = None,
        source_system: typing.Optional[str] = None,
        target_system: typing.Optional[str] = None,
        content_type: typing.Optional[str] = None,
        object_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DataReference]:
        """
        Queries for Data References

        Parameters
        ----------
        entity_id : str

        only_stale : typing.Optional[bool]
            If set to true, only stale Data References are returned. Default is false.

        start_version : typing.Optional[int]

        end_version : typing.Optional[int]

        source_system : typing.Optional[str]

        target_system : typing.Optional[str]

        content_type : typing.Optional[str]

        object_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DataReference]
            Data Reference list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_data_references.query_data_references(
                entity_id="hrn:here:data::olp-here:CATALOG_ID:LAYER_ID",
                start_version=123,
                end_version=456,
                source_system="IML",
                target_system="S3",
                content_type="application/geo+json-seq",
                object_type="features",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_data_references(
            entity_id=entity_id,
            only_stale=only_stale,
            start_version=start_version,
            end_version=end_version,
            source_system=source_system,
            target_system=target_system,
            content_type=content_type,
            object_type=object_type,
            request_options=request_options,
        )
        return _response.data

    async def create_data_reference(
        self,
        *,
        entity_id: str,
        is_patch: bool,
        end_version: int,
        object_type: str,
        content_type: str,
        location: str,
        source_system: str,
        target_system: str,
        id: typing.Optional[str] = OMIT,
        start_version: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataReference:
        """
        Creates a Data Reference

        Parameters
        ----------
        entity_id : str
            HERE entity identifier (HRN format)

        is_patch : bool
            Indicates whether this reference represents a patch dataset

        end_version : int
            Ending version of data

        object_type : str
            Type of stored objects

        content_type : str
            MIME type of stored content

        location : str
            Storage location URI

        source_system : str
            Source system name

        target_system : str
            Target system name

        id : typing.Optional[str]
            Unique identifier. If not provided, it will be generated automatically.

        start_version : typing.Optional[int]
            Starting version of data (optional)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataReference
            A Data Reference

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_data_references.create_data_reference(
                entity_id="hrn:here:data::olp-here:CATALOG_ID:LAYER_ID",
                is_patch=True,
                end_version=134,
                object_type="features",
                content_type="application/geo+json-seq",
                location="s3://bucket/prefix/to/files",
                source_system="IML",
                target_system="S3",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_data_reference(
            entity_id=entity_id,
            is_patch=is_patch,
            end_version=end_version,
            object_type=object_type,
            content_type=content_type,
            location=location,
            source_system=source_system,
            target_system=target_system,
            id=id,
            start_version=start_version,
            request_options=request_options,
        )
        return _response.data

    async def get_data_reference(
        self, reference_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DataReference:
        """
        Gets a single Data Reference

        Parameters
        ----------
        reference_id : str
            The unique identifier of the Data Reference.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataReference
            A Data Reference

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.manage_data_references.get_data_reference(
                reference_id="referenceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_data_reference(reference_id, request_options=request_options)
        return _response.data

    async def delete_data_reference(
        self, reference_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a single Data Reference

        Parameters
        ----------
        reference_id : str
            The unique identifier of the Data Reference.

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
            await client.manage_data_references.delete_data_reference(
                reference_id="referenceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_data_reference(reference_id, request_options=request_options)
        return _response.data
