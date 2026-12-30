

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.custom_field_v2 import CustomFieldV2
from ..types.custom_resource import CustomResource
from ..types.custom_resource_value import CustomResourceValue
from .raw_client import AsyncRawCoreCustomTablesClient, RawCoreCustomTablesClient
from .types.post_v1core_custom_tables_id_fields_request_custom_field import (
    PostV1CoreCustomTablesIdFieldsRequestCustomField,
)
from .types.post_v1core_custom_tables_id_values_employee_id_request_table_values_item import (
    PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem,
)


OMIT = typing.cast(typing.Any, ...)


class CoreCustomTablesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreCustomTablesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreCustomTablesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreCustomTablesClient
        """
        return self._raw_client

    def get_custom_tables(
        self, *, topic_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomResource]:
        """
        This endpoint allows you to retrieve Custom Tables

        Parameters
        ----------
        topic_name : typing.Optional[str]
            Filters by topic_name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomResource]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_custom_tables.get_custom_tables(
            topic_name="employee",
        )
        """
        _response = self._raw_client.get_custom_tables(topic_name=topic_name, request_options=request_options)
        return _response.data

    def creates_a_custom_table(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomResource:
        """
        This endpoint is used to create and store custom table

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomResource
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_custom_tables.creates_a_custom_table(
            name="Kudos",
        )
        """
        _response = self._raw_client.creates_a_custom_table(name=name, request_options=request_options)
        return _response.data

    def get_custom_table(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> CustomResource:
        """
        This endpoint allows you retrieve a Custom Table

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomResource
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_custom_tables.get_custom_table(
            id=1,
        )
        """
        _response = self._raw_client.get_custom_table(id, request_options=request_options)
        return _response.data

    def get_custom_table_fields(
        self, id: int, employee_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomResourceValue]:
        """
        This endpoint allows you retrieve Custom Table Values for an employee

        Parameters
        ----------
        id : int
            (Required)

        employee_id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomResourceValue]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_custom_tables.get_custom_table_fields(
            id=1,
            employee_id=1,
        )
        """
        _response = self._raw_client.get_custom_table_fields(id, employee_id, request_options=request_options)
        return _response.data

    def creates_a_custom_table_field(
        self,
        id_path_param: int,
        *,
        id: int,
        custom_field: typing.Optional[PostV1CoreCustomTablesIdFieldsRequestCustomField] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomFieldV2:
        """
        This endpoint is used to create and store custom fields on custom tables. See custom fields v2 for more information.

        Parameters
        ----------
        id_path_param : int
            Custom Table ID (Required)

        id : int
            The id of the custom table

        custom_field : typing.Optional[PostV1CoreCustomTablesIdFieldsRequestCustomField]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomFieldV2
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_custom_tables.creates_a_custom_table_field(
            id_path_param=1,
            id=86,
        )
        """
        _response = self._raw_client.creates_a_custom_table_field(
            id_path_param, id=id, custom_field=custom_field, request_options=request_options
        )
        return _response.data

    def creates_a_custom_table_value(
        self,
        id_path_param: int,
        employee_id: int,
        *,
        id: int,
        emloyee_id: int,
        table_values: typing.Optional[
            typing.Sequence[PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem]
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomResourceValue:
        """
        This endpoint is used to create and store custom values on custom fields used in custom tables. See custom values for more information.

        Parameters
        ----------
        id_path_param : int
            (Required)

        employee_id : int
            (Required)

        id : int
            The id of the custom table

        emloyee_id : int
            The id of the employee whos custom value we are creating for custom resource

        table_values : typing.Optional[typing.Sequence[PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomResourceValue
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_custom_tables.creates_a_custom_table_value(
            id_path_param=1,
            employee_id=1,
            id=86,
            emloyee_id=10,
        )
        """
        _response = self._raw_client.creates_a_custom_table_value(
            id_path_param,
            employee_id,
            id=id,
            emloyee_id=emloyee_id,
            table_values=table_values,
            request_options=request_options,
        )
        return _response.data


class AsyncCoreCustomTablesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreCustomTablesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreCustomTablesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreCustomTablesClient
        """
        return self._raw_client

    async def get_custom_tables(
        self, *, topic_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomResource]:
        """
        This endpoint allows you to retrieve Custom Tables

        Parameters
        ----------
        topic_name : typing.Optional[str]
            Filters by topic_name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomResource]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_custom_tables.get_custom_tables(
                topic_name="employee",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_custom_tables(topic_name=topic_name, request_options=request_options)
        return _response.data

    async def creates_a_custom_table(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomResource:
        """
        This endpoint is used to create and store custom table

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomResource
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_custom_tables.creates_a_custom_table(
                name="Kudos",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.creates_a_custom_table(name=name, request_options=request_options)
        return _response.data

    async def get_custom_table(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomResource:
        """
        This endpoint allows you retrieve a Custom Table

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomResource
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_custom_tables.get_custom_table(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_custom_table(id, request_options=request_options)
        return _response.data

    async def get_custom_table_fields(
        self, id: int, employee_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomResourceValue]:
        """
        This endpoint allows you retrieve Custom Table Values for an employee

        Parameters
        ----------
        id : int
            (Required)

        employee_id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomResourceValue]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_custom_tables.get_custom_table_fields(
                id=1,
                employee_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_custom_table_fields(id, employee_id, request_options=request_options)
        return _response.data

    async def creates_a_custom_table_field(
        self,
        id_path_param: int,
        *,
        id: int,
        custom_field: typing.Optional[PostV1CoreCustomTablesIdFieldsRequestCustomField] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomFieldV2:
        """
        This endpoint is used to create and store custom fields on custom tables. See custom fields v2 for more information.

        Parameters
        ----------
        id_path_param : int
            Custom Table ID (Required)

        id : int
            The id of the custom table

        custom_field : typing.Optional[PostV1CoreCustomTablesIdFieldsRequestCustomField]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomFieldV2
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_custom_tables.creates_a_custom_table_field(
                id_path_param=1,
                id=86,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.creates_a_custom_table_field(
            id_path_param, id=id, custom_field=custom_field, request_options=request_options
        )
        return _response.data

    async def creates_a_custom_table_value(
        self,
        id_path_param: int,
        employee_id: int,
        *,
        id: int,
        emloyee_id: int,
        table_values: typing.Optional[
            typing.Sequence[PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem]
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomResourceValue:
        """
        This endpoint is used to create and store custom values on custom fields used in custom tables. See custom values for more information.

        Parameters
        ----------
        id_path_param : int
            (Required)

        employee_id : int
            (Required)

        id : int
            The id of the custom table

        emloyee_id : int
            The id of the employee whos custom value we are creating for custom resource

        table_values : typing.Optional[typing.Sequence[PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomResourceValue
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_custom_tables.creates_a_custom_table_value(
                id_path_param=1,
                employee_id=1,
                id=86,
                emloyee_id=10,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.creates_a_custom_table_value(
            id_path_param,
            employee_id,
            id=id,
            emloyee_id=emloyee_id,
            table_values=table_values,
            request_options=request_options,
        )
        return _response.data
