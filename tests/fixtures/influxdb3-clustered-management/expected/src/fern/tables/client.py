

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cluster_database_name import ClusterDatabaseName
from ..types.cluster_database_partition_template import ClusterDatabasePartitionTemplate
from ..types.cluster_database_table_name import ClusterDatabaseTableName
from .raw_client import AsyncRawTablesClient, RawTablesClient
from .types.create_cluster_database_table_response import CreateClusterDatabaseTableResponse
from .types.rename_cluster_database_table_response import RenameClusterDatabaseTableResponse
from .types.undelete_cluster_database_table_response import UndeleteClusterDatabaseTableResponse


OMIT = typing.cast(typing.Any, ...)


class TablesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTablesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTablesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTablesClient
        """
        return self._raw_client

    def create_cluster_database_table(
        self,
        database_name: ClusterDatabaseName,
        *,
        name: ClusterDatabaseTableName,
        partition_template: typing.Optional[ClusterDatabasePartitionTemplate] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateClusterDatabaseTableResponse:
        """
        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database to create the database table for

        name : ClusterDatabaseTableName

        partition_template : typing.Optional[ClusterDatabasePartitionTemplate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateClusterDatabaseTableResponse
            The cluster database table was successfully created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tables.create_cluster_database_table(
            database_name="DatabaseOne",
            name="TableOne",
        )
        """
        _response = self._raw_client.create_cluster_database_table(
            database_name, name=name, partition_template=partition_template, request_options=request_options
        )
        return _response.data

    def delete_cluster_database_table(
        self,
        database_name: ClusterDatabaseName,
        table_name: ClusterDatabaseTableName,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database that the database table belongs to

        table_name : ClusterDatabaseTableName
            The name of the database table to delete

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
        client.tables.delete_cluster_database_table(
            database_name="DatabaseOne",
            table_name="TableOne",
        )
        """
        _response = self._raw_client.delete_cluster_database_table(
            database_name, table_name, request_options=request_options
        )
        return _response.data

    def rename_cluster_database_table(
        self,
        database_name: ClusterDatabaseName,
        table_name: ClusterDatabaseTableName,
        *,
        name: ClusterDatabaseTableName,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenameClusterDatabaseTableResponse:
        """
        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database that the database table belongs to

        table_name : ClusterDatabaseTableName
            The name of the database table to rename

        name : ClusterDatabaseTableName

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenameClusterDatabaseTableResponse
            The cluster database table was successfully renamed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tables.rename_cluster_database_table(
            database_name="DatabaseOne",
            table_name="TableOne",
            name="RenamedTableName",
        )
        """
        _response = self._raw_client.rename_cluster_database_table(
            database_name, table_name, name=name, request_options=request_options
        )
        return _response.data

    def undelete_cluster_database_table(
        self,
        database_name: ClusterDatabaseName,
        table_id: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UndeleteClusterDatabaseTableResponse:
        """
        Restores a previously deleted database table.

        This operation can only be performed on tables that have been soft-deleted and are still within the recovery window.

        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database that the table belongs to

        table_id : int
            The ID of the table to undelete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UndeleteClusterDatabaseTableResponse
            The cluster database table was successfully undeleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tables.undelete_cluster_database_table(
            database_name="DatabaseOne",
            table_id=1000000,
        )
        """
        _response = self._raw_client.undelete_cluster_database_table(
            database_name, table_id, request_options=request_options
        )
        return _response.data


class AsyncTablesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTablesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTablesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTablesClient
        """
        return self._raw_client

    async def create_cluster_database_table(
        self,
        database_name: ClusterDatabaseName,
        *,
        name: ClusterDatabaseTableName,
        partition_template: typing.Optional[ClusterDatabasePartitionTemplate] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateClusterDatabaseTableResponse:
        """
        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database to create the database table for

        name : ClusterDatabaseTableName

        partition_template : typing.Optional[ClusterDatabasePartitionTemplate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateClusterDatabaseTableResponse
            The cluster database table was successfully created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tables.create_cluster_database_table(
                database_name="DatabaseOne",
                name="TableOne",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_cluster_database_table(
            database_name, name=name, partition_template=partition_template, request_options=request_options
        )
        return _response.data

    async def delete_cluster_database_table(
        self,
        database_name: ClusterDatabaseName,
        table_name: ClusterDatabaseTableName,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database that the database table belongs to

        table_name : ClusterDatabaseTableName
            The name of the database table to delete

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
            await client.tables.delete_cluster_database_table(
                database_name="DatabaseOne",
                table_name="TableOne",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cluster_database_table(
            database_name, table_name, request_options=request_options
        )
        return _response.data

    async def rename_cluster_database_table(
        self,
        database_name: ClusterDatabaseName,
        table_name: ClusterDatabaseTableName,
        *,
        name: ClusterDatabaseTableName,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenameClusterDatabaseTableResponse:
        """
        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database that the database table belongs to

        table_name : ClusterDatabaseTableName
            The name of the database table to rename

        name : ClusterDatabaseTableName

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenameClusterDatabaseTableResponse
            The cluster database table was successfully renamed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tables.rename_cluster_database_table(
                database_name="DatabaseOne",
                table_name="TableOne",
                name="RenamedTableName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rename_cluster_database_table(
            database_name, table_name, name=name, request_options=request_options
        )
        return _response.data

    async def undelete_cluster_database_table(
        self,
        database_name: ClusterDatabaseName,
        table_id: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UndeleteClusterDatabaseTableResponse:
        """
        Restores a previously deleted database table.

        This operation can only be performed on tables that have been soft-deleted and are still within the recovery window.

        Parameters
        ----------
        database_name : ClusterDatabaseName
            The name of the database that the table belongs to

        table_id : int
            The ID of the table to undelete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UndeleteClusterDatabaseTableResponse
            The cluster database table was successfully undeleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tables.undelete_cluster_database_table(
                database_name="DatabaseOne",
                table_id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.undelete_cluster_database_table(
            database_name, table_id, request_options=request_options
        )
        return _response.data
