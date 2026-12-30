

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.http_validation_error import HttpValidationError
from .types.delete_result_api_v1benchmarks_results_result_id_delete_response import (
    DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse,
)
from pydantic import ValidationError


class RawBenchmarkResultsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_results(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[typing.Dict[str, typing.Any]]]:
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
        HttpResponse[typing.List[typing.Dict[str, typing.Any]]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/benchmarks/results",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[typing.Dict[str, typing.Any]],
                    parse_obj_as(
                        type_=typing.List[typing.Dict[str, typing.Any]],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_all_results_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/benchmarks/results/name",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_one_results(
        self, result_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/benchmarks/results/{encode_path_param(result_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_result(
        self, result_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse]:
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
        HttpResponse[DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/benchmarks/results/{encode_path_param(result_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse,
                    parse_obj_as(
                        type_=DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawBenchmarkResultsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_results(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[typing.Dict[str, typing.Any]]]:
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
        AsyncHttpResponse[typing.List[typing.Dict[str, typing.Any]]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/benchmarks/results",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[typing.Dict[str, typing.Any]],
                    parse_obj_as(
                        type_=typing.List[typing.Dict[str, typing.Any]],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_all_results_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/benchmarks/results/name",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_one_results(
        self, result_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/benchmarks/results/{encode_path_param(result_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_result(
        self, result_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse]:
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
        AsyncHttpResponse[DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/benchmarks/results/{encode_path_param(result_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse,
                    parse_obj_as(
                        type_=DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
