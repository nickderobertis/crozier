

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.endpoint_data_model import EndpointDataModel
from .raw_client import AsyncRawEndpointClient, RawEndpointClient
from .types.add_new_endpoint_api_v1llm_endpoints_post_response import AddNewEndpointApiV1LlmEndpointsPostResponse
from .types.delete_endpoint_api_v1llm_endpoints_endpoint_id_delete_response import (
    DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse,
)
from .types.update_endpoint_api_v1llm_endpoints_endpoint_id_put_response import (
    UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse,
)


OMIT = typing.cast(typing.Any, ...)


class EndpointClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEndpointClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEndpointClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEndpointClient
        """
        return self._raw_client

    def get_all_endpoints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Optional[EndpointDataModel]]:
        """
        Get all the endpoints from the database.

        Args:
            endpoint_service (EndpointService): The service responsible for retrieving all endpoints.

        Returns:
            list[Optional[EndpointDataModel]]: A list of endpoint data models,
            which may contain None if an endpoint is not found.

        Raises:
            HTTPException: An error with status code 404 if the file is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Optional[EndpointDataModel]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.endpoint.get_all_endpoints()
        """
        _response = self._raw_client.get_all_endpoints(request_options=request_options)
        return _response.data

    def add_new_endpoint(
        self,
        *,
        name: str,
        connector_type: str,
        uri: str,
        token: str,
        max_calls_per_second: int,
        max_concurrency: int,
        params: typing.Dict[str, typing.Any],
        id: typing.Optional[str] = OMIT,
        created_date: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AddNewEndpointApiV1LlmEndpointsPostResponse:
        """
        Add a new endpoint to the database.

        Args:
            endpoint_data (EndpointCreateDTO): The data transfer object containing endpoint details.
            endpoint_service (EndpointService): The service responsible for adding the endpoint.

        Returns:
            dict[str, str]: A message indicating the successful addition of the endpoint.

        Raises:
            HTTPException: An error with status code 404 if the file is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        name : str

        connector_type : str

        uri : str

        token : str

        max_calls_per_second : int

        max_concurrency : int

        params : typing.Dict[str, typing.Any]

        id : typing.Optional[str]

        created_date : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddNewEndpointApiV1LlmEndpointsPostResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.endpoint.add_new_endpoint(
            name="name",
            connector_type="connector_type",
            uri="uri",
            token="token",
            max_calls_per_second=1,
            max_concurrency=1,
            params={"key": "value"},
        )
        """
        _response = self._raw_client.add_new_endpoint(
            name=name,
            connector_type=connector_type,
            uri=uri,
            token=token,
            max_calls_per_second=max_calls_per_second,
            max_concurrency=max_concurrency,
            params=params,
            id=id,
            created_date=created_date,
            request_options=request_options,
        )
        return _response.data

    def get_all_endpoints_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Optional[str]]:
        """
        Get all the endpoint names from the database.

        Args:
            endpoint_service (EndpointService): The service responsible for retrieving all endpoint names.

        Returns:
            list[Optional[str]]: A list of endpoint names, which may contain None if an endpoint name is not found.

        Raises:
            HTTPException: An error with status code 404 if the file is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Optional[str]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.endpoint.get_all_endpoints_name()
        """
        _response = self._raw_client.get_all_endpoints_name(request_options=request_options)
        return _response.data

    def get_endpoint(
        self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[EndpointDataModel]:
        """
        Get an endpoint from the database by its ID.

        Args:
            endpoint_id (str): The unique identifier of the endpoint to retrieve.
            endpoint_service (EndpointService): The service responsible for retrieving the endpoint.

        Returns:
            EndpointDataModel | None: The endpoint data model if found, otherwise None.

        Raises:
            HTTPException: An error with status code 404 if the endpoint is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        endpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[EndpointDataModel]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.endpoint.get_endpoint(
            endpoint_id="endpoint_id",
        )
        """
        _response = self._raw_client.get_endpoint(endpoint_id, request_options=request_options)
        return _response.data

    def update_endpoint(
        self,
        endpoint_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        connector_type: typing.Optional[str] = OMIT,
        uri: typing.Optional[str] = OMIT,
        token: typing.Optional[str] = OMIT,
        max_calls_per_second: typing.Optional[int] = OMIT,
        max_concurrency: typing.Optional[int] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        created_date: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse:
        """
        Update an existing endpoint in the database by its ID.

        Args:
            endpoint_id (str): The unique identifier of the endpoint to update.
            endpoint_data (EndpointCreateDTO): The data transfer object containing the updated endpoint details.
            endpoint_service (EndpointService): The service responsible for updating the endpoint.

        Returns:
            dict[str, str]: A message indicating the successful update of the endpoint.

        Raises:
            HTTPException: An error with status code 404 if the endpoint is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        endpoint_id : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        connector_type : typing.Optional[str]

        uri : typing.Optional[str]

        token : typing.Optional[str]

        max_calls_per_second : typing.Optional[int]

        max_concurrency : typing.Optional[int]

        params : typing.Optional[typing.Dict[str, typing.Any]]

        created_date : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.endpoint.update_endpoint(
            endpoint_id="endpoint_id",
        )
        """
        _response = self._raw_client.update_endpoint(
            endpoint_id,
            id=id,
            name=name,
            connector_type=connector_type,
            uri=uri,
            token=token,
            max_calls_per_second=max_calls_per_second,
            max_concurrency=max_concurrency,
            params=params,
            created_date=created_date,
            request_options=request_options,
        )
        return _response.data

    def delete_endpoint(
        self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse:
        """
        Delete an existing endpoint from the database by its ID.

        Args:
            endpoint_id (str): The unique identifier of the endpoint to delete.
            endpoint_service (EndpointService): The service responsible for deleting the endpoint.

        Returns:
            dict[str, str]: A message indicating the successful deletion of the endpoint.

        Raises:
            HTTPException: An error with status code 404 if the endpoint is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        endpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.endpoint.delete_endpoint(
            endpoint_id="endpoint_id",
        )
        """
        _response = self._raw_client.delete_endpoint(endpoint_id, request_options=request_options)
        return _response.data

    def get_all_connectors(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Optional[str]]:
        """
        Get all the connector types from the database.

        Args:
            endpoint_service (EndpointService): The service responsible for retrieving all connector types.

        Returns:
            list[Optional[str]]: A list of connector types, which may contain None if a connector type is not found.

        Raises:
            HTTPException: An error with status code 404 if the file is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Optional[str]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.endpoint.get_all_connectors()
        """
        _response = self._raw_client.get_all_connectors(request_options=request_options)
        return _response.data


class AsyncEndpointClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEndpointClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEndpointClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEndpointClient
        """
        return self._raw_client

    async def get_all_endpoints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Optional[EndpointDataModel]]:
        """
        Get all the endpoints from the database.

        Args:
            endpoint_service (EndpointService): The service responsible for retrieving all endpoints.

        Returns:
            list[Optional[EndpointDataModel]]: A list of endpoint data models,
            which may contain None if an endpoint is not found.

        Raises:
            HTTPException: An error with status code 404 if the file is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Optional[EndpointDataModel]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.endpoint.get_all_endpoints()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_endpoints(request_options=request_options)
        return _response.data

    async def add_new_endpoint(
        self,
        *,
        name: str,
        connector_type: str,
        uri: str,
        token: str,
        max_calls_per_second: int,
        max_concurrency: int,
        params: typing.Dict[str, typing.Any],
        id: typing.Optional[str] = OMIT,
        created_date: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AddNewEndpointApiV1LlmEndpointsPostResponse:
        """
        Add a new endpoint to the database.

        Args:
            endpoint_data (EndpointCreateDTO): The data transfer object containing endpoint details.
            endpoint_service (EndpointService): The service responsible for adding the endpoint.

        Returns:
            dict[str, str]: A message indicating the successful addition of the endpoint.

        Raises:
            HTTPException: An error with status code 404 if the file is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        name : str

        connector_type : str

        uri : str

        token : str

        max_calls_per_second : int

        max_concurrency : int

        params : typing.Dict[str, typing.Any]

        id : typing.Optional[str]

        created_date : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddNewEndpointApiV1LlmEndpointsPostResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.endpoint.add_new_endpoint(
                name="name",
                connector_type="connector_type",
                uri="uri",
                token="token",
                max_calls_per_second=1,
                max_concurrency=1,
                params={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_new_endpoint(
            name=name,
            connector_type=connector_type,
            uri=uri,
            token=token,
            max_calls_per_second=max_calls_per_second,
            max_concurrency=max_concurrency,
            params=params,
            id=id,
            created_date=created_date,
            request_options=request_options,
        )
        return _response.data

    async def get_all_endpoints_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Optional[str]]:
        """
        Get all the endpoint names from the database.

        Args:
            endpoint_service (EndpointService): The service responsible for retrieving all endpoint names.

        Returns:
            list[Optional[str]]: A list of endpoint names, which may contain None if an endpoint name is not found.

        Raises:
            HTTPException: An error with status code 404 if the file is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Optional[str]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.endpoint.get_all_endpoints_name()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_endpoints_name(request_options=request_options)
        return _response.data

    async def get_endpoint(
        self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[EndpointDataModel]:
        """
        Get an endpoint from the database by its ID.

        Args:
            endpoint_id (str): The unique identifier of the endpoint to retrieve.
            endpoint_service (EndpointService): The service responsible for retrieving the endpoint.

        Returns:
            EndpointDataModel | None: The endpoint data model if found, otherwise None.

        Raises:
            HTTPException: An error with status code 404 if the endpoint is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        endpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[EndpointDataModel]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.endpoint.get_endpoint(
                endpoint_id="endpoint_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_endpoint(endpoint_id, request_options=request_options)
        return _response.data

    async def update_endpoint(
        self,
        endpoint_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        connector_type: typing.Optional[str] = OMIT,
        uri: typing.Optional[str] = OMIT,
        token: typing.Optional[str] = OMIT,
        max_calls_per_second: typing.Optional[int] = OMIT,
        max_concurrency: typing.Optional[int] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        created_date: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse:
        """
        Update an existing endpoint in the database by its ID.

        Args:
            endpoint_id (str): The unique identifier of the endpoint to update.
            endpoint_data (EndpointCreateDTO): The data transfer object containing the updated endpoint details.
            endpoint_service (EndpointService): The service responsible for updating the endpoint.

        Returns:
            dict[str, str]: A message indicating the successful update of the endpoint.

        Raises:
            HTTPException: An error with status code 404 if the endpoint is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        endpoint_id : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        connector_type : typing.Optional[str]

        uri : typing.Optional[str]

        token : typing.Optional[str]

        max_calls_per_second : typing.Optional[int]

        max_concurrency : typing.Optional[int]

        params : typing.Optional[typing.Dict[str, typing.Any]]

        created_date : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.endpoint.update_endpoint(
                endpoint_id="endpoint_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_endpoint(
            endpoint_id,
            id=id,
            name=name,
            connector_type=connector_type,
            uri=uri,
            token=token,
            max_calls_per_second=max_calls_per_second,
            max_concurrency=max_concurrency,
            params=params,
            created_date=created_date,
            request_options=request_options,
        )
        return _response.data

    async def delete_endpoint(
        self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse:
        """
        Delete an existing endpoint from the database by its ID.

        Args:
            endpoint_id (str): The unique identifier of the endpoint to delete.
            endpoint_service (EndpointService): The service responsible for deleting the endpoint.

        Returns:
            dict[str, str]: A message indicating the successful deletion of the endpoint.

        Raises:
            HTTPException: An error with status code 404 if the endpoint is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        endpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.endpoint.delete_endpoint(
                endpoint_id="endpoint_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_endpoint(endpoint_id, request_options=request_options)
        return _response.data

    async def get_all_connectors(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Optional[str]]:
        """
        Get all the connector types from the database.

        Args:
            endpoint_service (EndpointService): The service responsible for retrieving all connector types.

        Returns:
            list[Optional[str]]: A list of connector types, which may contain None if a connector type is not found.

        Raises:
            HTTPException: An error with status code 404 if the file is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Optional[str]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.endpoint.get_all_connectors()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_connectors(request_options=request_options)
        return _response.data
