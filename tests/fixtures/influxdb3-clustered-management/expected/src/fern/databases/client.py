

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cluster_database_id import ClusterDatabaseId
from ..types.cluster_database_max_columns_per_table import ClusterDatabaseMaxColumnsPerTable
from ..types.cluster_database_max_tables import ClusterDatabaseMaxTables
from ..types.cluster_database_name import ClusterDatabaseName
from ..types.cluster_database_partition_template import ClusterDatabasePartitionTemplate
from ..types.cluster_database_retention_period import ClusterDatabaseRetentionPeriod
from .raw_client import AsyncRawDatabasesClient, RawDatabasesClient
from .types.create_cluster_database_response import CreateClusterDatabaseResponse
from .types.get_cluster_databases_response_item import GetClusterDatabasesResponseItem
from .types.rename_cluster_database_response import RenameClusterDatabaseResponse
from .types.undelete_cluster_database_response import UndeleteClusterDatabaseResponse
from .types.update_cluster_database_response import UpdateClusterDatabaseResponse


OMIT = typing.cast(typing.Any, ...)


class DatabasesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDatabasesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDatabasesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDatabasesClient
        """
        return self._raw_client

    def get_cluster_databases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetClusterDatabasesResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetClusterDatabasesResponseItem]
            The cluster databases were successfully retrieved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.databases.get_cluster_databases()
        """
        _response = self._raw_client.get_cluster_databases(request_options=request_options)
        return _response.data

    def create_cluster_database(
        self,
        *,
        name: ClusterDatabaseName,
        max_tables: typing.Optional[ClusterDatabaseMaxTables] = OMIT,
        max_columns_per_table: typing.Optional[ClusterDatabaseMaxColumnsPerTable] = OMIT,
        retention_period: typing.Optional[ClusterDatabaseRetentionPeriod] = OMIT,
        partition_template: typing.Optional[ClusterDatabasePartitionTemplate] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateClusterDatabaseResponse:
        """
        Parameters
        ----------
        name : ClusterDatabaseName

        max_tables : typing.Optional[ClusterDatabaseMaxTables]

        max_columns_per_table : typing.Optional[ClusterDatabaseMaxColumnsPerTable]

        retention_period : typing.Optional[ClusterDatabaseRetentionPeriod]

        partition_template : typing.Optional[ClusterDatabasePartitionTemplate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateClusterDatabaseResponse
            The cluster database was successfully created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.databases.create_cluster_database(
            name="DatabaseOne",
        )
        """
        _response = self._raw_client.create_cluster_database(
            name=name,
            max_tables=max_tables,
            max_columns_per_table=max_columns_per_table,
            retention_period=retention_period,
            partition_template=partition_template,
            request_options=request_options,
        )
        return _response.data

    def delete_cluster_database(
        self, database_name: ClusterDatabaseName, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database to delete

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
        client.databases.delete_cluster_database(
            database_name="DatabaseOne",
        )
        """
        _response = self._raw_client.delete_cluster_database(database_name, request_options=request_options)
        return _response.data

    def update_cluster_database(
        self,
        database_name: ClusterDatabaseName,
        *,
        max_tables: typing.Optional[ClusterDatabaseMaxTables] = OMIT,
        max_columns_per_table: typing.Optional[ClusterDatabaseMaxColumnsPerTable] = OMIT,
        retention_period: typing.Optional[ClusterDatabaseRetentionPeriod] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateClusterDatabaseResponse:
        """
        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database to update

        max_tables : typing.Optional[ClusterDatabaseMaxTables]

        max_columns_per_table : typing.Optional[ClusterDatabaseMaxColumnsPerTable]

        retention_period : typing.Optional[ClusterDatabaseRetentionPeriod]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateClusterDatabaseResponse
            The cluster database was successfully updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.databases.update_cluster_database(
            database_name="DatabaseOne",
            max_tables=300,
            max_columns_per_table=150,
            retention_period=600000000000,
        )
        """
        _response = self._raw_client.update_cluster_database(
            database_name,
            max_tables=max_tables,
            max_columns_per_table=max_columns_per_table,
            retention_period=retention_period,
            request_options=request_options,
        )
        return _response.data

    def undelete_cluster_database(
        self, database_id: ClusterDatabaseId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UndeleteClusterDatabaseResponse:
        """
        Restores a previously deleted database.

        This operation can only be performed on databases that have been soft-deleted and are still within the recovery window.

        Parameters
        ----------
        database_id : ClusterDatabaseId
            The ID of the database to undelete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UndeleteClusterDatabaseResponse
            The cluster database was successfully undeleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.databases.undelete_cluster_database(
            database_id=1000000,
        )
        """
        _response = self._raw_client.undelete_cluster_database(database_id, request_options=request_options)
        return _response.data

    def rename_cluster_database(
        self,
        database_name: ClusterDatabaseName,
        *,
        name: ClusterDatabaseName,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenameClusterDatabaseResponse:
        """
        Renames an existing database.

        This operation can only be performed on databases that are currently active.

        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database to rename

        name : ClusterDatabaseName

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenameClusterDatabaseResponse
            The cluster database was successfully renamed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.databases.rename_cluster_database(
            database_name="DatabaseOne",
            name="RenamedDatabaseName",
        )
        """
        _response = self._raw_client.rename_cluster_database(database_name, name=name, request_options=request_options)
        return _response.data


class AsyncDatabasesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDatabasesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDatabasesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDatabasesClient
        """
        return self._raw_client

    async def get_cluster_databases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetClusterDatabasesResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetClusterDatabasesResponseItem]
            The cluster databases were successfully retrieved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.databases.get_cluster_databases()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cluster_databases(request_options=request_options)
        return _response.data

    async def create_cluster_database(
        self,
        *,
        name: ClusterDatabaseName,
        max_tables: typing.Optional[ClusterDatabaseMaxTables] = OMIT,
        max_columns_per_table: typing.Optional[ClusterDatabaseMaxColumnsPerTable] = OMIT,
        retention_period: typing.Optional[ClusterDatabaseRetentionPeriod] = OMIT,
        partition_template: typing.Optional[ClusterDatabasePartitionTemplate] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateClusterDatabaseResponse:
        """
        Parameters
        ----------
        name : ClusterDatabaseName

        max_tables : typing.Optional[ClusterDatabaseMaxTables]

        max_columns_per_table : typing.Optional[ClusterDatabaseMaxColumnsPerTable]

        retention_period : typing.Optional[ClusterDatabaseRetentionPeriod]

        partition_template : typing.Optional[ClusterDatabasePartitionTemplate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateClusterDatabaseResponse
            The cluster database was successfully created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.databases.create_cluster_database(
                name="DatabaseOne",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_cluster_database(
            name=name,
            max_tables=max_tables,
            max_columns_per_table=max_columns_per_table,
            retention_period=retention_period,
            partition_template=partition_template,
            request_options=request_options,
        )
        return _response.data

    async def delete_cluster_database(
        self, database_name: ClusterDatabaseName, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database to delete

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
            await client.databases.delete_cluster_database(
                database_name="DatabaseOne",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cluster_database(database_name, request_options=request_options)
        return _response.data

    async def update_cluster_database(
        self,
        database_name: ClusterDatabaseName,
        *,
        max_tables: typing.Optional[ClusterDatabaseMaxTables] = OMIT,
        max_columns_per_table: typing.Optional[ClusterDatabaseMaxColumnsPerTable] = OMIT,
        retention_period: typing.Optional[ClusterDatabaseRetentionPeriod] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateClusterDatabaseResponse:
        """
        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database to update

        max_tables : typing.Optional[ClusterDatabaseMaxTables]

        max_columns_per_table : typing.Optional[ClusterDatabaseMaxColumnsPerTable]

        retention_period : typing.Optional[ClusterDatabaseRetentionPeriod]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateClusterDatabaseResponse
            The cluster database was successfully updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.databases.update_cluster_database(
                database_name="DatabaseOne",
                max_tables=300,
                max_columns_per_table=150,
                retention_period=600000000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_cluster_database(
            database_name,
            max_tables=max_tables,
            max_columns_per_table=max_columns_per_table,
            retention_period=retention_period,
            request_options=request_options,
        )
        return _response.data

    async def undelete_cluster_database(
        self, database_id: ClusterDatabaseId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UndeleteClusterDatabaseResponse:
        """
        Restores a previously deleted database.

        This operation can only be performed on databases that have been soft-deleted and are still within the recovery window.

        Parameters
        ----------
        database_id : ClusterDatabaseId
            The ID of the database to undelete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UndeleteClusterDatabaseResponse
            The cluster database was successfully undeleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.databases.undelete_cluster_database(
                database_id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.undelete_cluster_database(database_id, request_options=request_options)
        return _response.data

    async def rename_cluster_database(
        self,
        database_name: ClusterDatabaseName,
        *,
        name: ClusterDatabaseName,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenameClusterDatabaseResponse:
        """
        Renames an existing database.

        This operation can only be performed on databases that are currently active.

        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database to rename

        name : ClusterDatabaseName

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenameClusterDatabaseResponse
            The cluster database was successfully renamed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.databases.rename_cluster_database(
                database_name="DatabaseOne",
                name="RenamedDatabaseName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rename_cluster_database(
            database_name, name=name, request_options=request_options
        )
        return _response.data
