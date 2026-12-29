

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawBenchmarkResultsClient, RawBenchmarkResultsClient
from .types.delete_result_api_v1benchmarks_results_result_id_delete_response import (
    DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse,
)


class BenchmarkResultsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBenchmarkResultsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBenchmarkResultsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBenchmarkResultsClient
        """
        return self._raw_client

    def get_all_results(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Retrieve all benchmark results.

        This endpoint retrieves a list of all benchmark results from the database. Each benchmark result is
        represented as a dictionary containing its associated data.

        Args:
            benchmark_result_service (BenchmarkResultService): The service responsible for fetching benchmark results.

        Returns:
            list[dict]: A list of dictionaries, each representing a single benchmark result.

        Raises:
            HTTPException: Raised if the results file cannot be found (404) or if an unspecified error occurs (500).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.benchmark_results.get_all_results()
        """
        _response = self._raw_client.get_all_results(request_options=request_options)
        return _response.data

    def get_all_results_name(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get all benchmark result names from the database.

        This endpoint retrieves the names of all benchmark results stored in the database.

        Args:
            benchmark_result_service (BenchmarkResultService): The service responsible for fetching
            the names of the benchmark results.

        Returns:
            A list of all benchmark result names.

        Raises:
            HTTPException: An error occurred while trying to find the result names file (404),
                           a validation error occurred (400), or
                           an unspecified error occurred (500).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.benchmark_results.get_all_results_name()
        """
        _response = self._raw_client.get_all_results_name(request_options=request_options)
        return _response.data

    def get_one_results(self, result_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Retrieve a single benchmark result by its ID.

        This endpoint fetches the details of a specific benchmark result identified by the provided result_id.

        Args:
            result_id (str): The unique identifier of the benchmark result to retrieve.
            benchmark_result_service (BenchmarkResultService): The service responsible for fetching the benchmark result.

        Returns:
            dict: A dictionary containing the details of the benchmark result.

        Raises:
            HTTPException: An error occurred while trying to find the results file (404) or
                           an unspecified error occurred (500).

        Parameters
        ----------
        result_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.benchmark_results.get_one_results(
            result_id="result_id",
        )
        """
        _response = self._raw_client.get_one_results(result_id, request_options=request_options)
        return _response.data

    def delete_result(
        self, result_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse:
        """
        Delete a benchmark result by its ID.

        This endpoint deletes a specific benchmark result identified by the provided result_id.

        Args:
            result_id (str): The unique identifier of the benchmark result to delete.
            benchmark_result_service (BenchmarkResultService): The service responsible for deleting the benchmark result.

        Returns:
            dict[str, str] | tuple[dict[str, str], int]: A message indicating successful deletion,
            or an HTTPException with an appropriate status code.

        Raises:
            HTTPException: An error occurred while trying to delete the result due to the result not being found (404),
                           a validation error occurred (400), or
                           an unspecified error occurred (500).

        Parameters
        ----------
        result_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.benchmark_results.delete_result(
            result_id="result_id",
        )
        """
        _response = self._raw_client.delete_result(result_id, request_options=request_options)
        return _response.data


class AsyncBenchmarkResultsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBenchmarkResultsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBenchmarkResultsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBenchmarkResultsClient
        """
        return self._raw_client

    async def get_all_results(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Retrieve all benchmark results.

        This endpoint retrieves a list of all benchmark results from the database. Each benchmark result is
        represented as a dictionary containing its associated data.

        Args:
            benchmark_result_service (BenchmarkResultService): The service responsible for fetching benchmark results.

        Returns:
            list[dict]: A list of dictionaries, each representing a single benchmark result.

        Raises:
            HTTPException: Raised if the results file cannot be found (404) or if an unspecified error occurs (500).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.benchmark_results.get_all_results()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_results(request_options=request_options)
        return _response.data

    async def get_all_results_name(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get all benchmark result names from the database.

        This endpoint retrieves the names of all benchmark results stored in the database.

        Args:
            benchmark_result_service (BenchmarkResultService): The service responsible for fetching
            the names of the benchmark results.

        Returns:
            A list of all benchmark result names.

        Raises:
            HTTPException: An error occurred while trying to find the result names file (404),
                           a validation error occurred (400), or
                           an unspecified error occurred (500).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.benchmark_results.get_all_results_name()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_results_name(request_options=request_options)
        return _response.data

    async def get_one_results(
        self, result_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Retrieve a single benchmark result by its ID.

        This endpoint fetches the details of a specific benchmark result identified by the provided result_id.

        Args:
            result_id (str): The unique identifier of the benchmark result to retrieve.
            benchmark_result_service (BenchmarkResultService): The service responsible for fetching the benchmark result.

        Returns:
            dict: A dictionary containing the details of the benchmark result.

        Raises:
            HTTPException: An error occurred while trying to find the results file (404) or
                           an unspecified error occurred (500).

        Parameters
        ----------
        result_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.benchmark_results.get_one_results(
                result_id="result_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_one_results(result_id, request_options=request_options)
        return _response.data

    async def delete_result(
        self, result_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse:
        """
        Delete a benchmark result by its ID.

        This endpoint deletes a specific benchmark result identified by the provided result_id.

        Args:
            result_id (str): The unique identifier of the benchmark result to delete.
            benchmark_result_service (BenchmarkResultService): The service responsible for deleting the benchmark result.

        Returns:
            dict[str, str] | tuple[dict[str, str], int]: A message indicating successful deletion,
            or an HTTPException with an appropriate status code.

        Raises:
            HTTPException: An error occurred while trying to delete the result due to the result not being found (404),
                           a validation error occurred (400), or
                           an unspecified error occurred (500).

        Parameters
        ----------
        result_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.benchmark_results.delete_result(
                result_id="result_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_result(result_id, request_options=request_options)
        return _response.data
