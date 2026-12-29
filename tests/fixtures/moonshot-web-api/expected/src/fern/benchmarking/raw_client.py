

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
from ..types.benchmark_collection_type import BenchmarkCollectionType
from ..types.http_validation_error import HttpValidationError
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBenchmarkingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def benchmark_executor(
        self,
        *,
        type: BenchmarkCollectionType,
        run_name: str,
        description: str,
        endpoints: typing.Sequence[str],
        inputs: typing.Sequence[str],
        num_of_prompts: int,
        random_seed: int,
        system_prompt: str,
        runner_processing_module: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
        """
        Execute a benchmark test.

        Args:
            type (BenchmarkCollectionType): The type of benchmark to execute.
            data (BenchmarkRunnerDTO): The data required to execute the benchmark.
            benchmarking_service (BenchmarkingService, optional): The service that will execute the benchmark.

        Returns:
            dict: A dictionary with the 'id' key containing the ID of the created execution task.

        Raises:
            HTTPException: If the provided type is invalid (status code 400) or if the service fails to create
            and execute the benchmark (status code 500).

        Parameters
        ----------
        type : BenchmarkCollectionType

        run_name : str

        description : str

        endpoints : typing.Sequence[str]

        inputs : typing.Sequence[str]

        num_of_prompts : int

        random_seed : int

        system_prompt : str

        runner_processing_module : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.Any]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/benchmarks",
            method="POST",
            params={
                "type": type,
            },
            json={
                "run_name": run_name,
                "description": description,
                "endpoints": endpoints,
                "inputs": inputs,
                "num_of_prompts": num_of_prompts,
                "random_seed": random_seed,
                "system_prompt": system_prompt,
                "runner_processing_module": runner_processing_module,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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

    def get_benchmark_progress(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Retrieve the progress status of all benchmarks.

        Args:
            benchmark_state (BenchmarkTestState, optional): The state service that tracks benchmark progress.

        Returns:
            The progress status of all benchmarks.

        Raises:
            HTTPException: If there is an error retrieving the progress status, with a status code indicating the
            nature of the error (404 for file not found, 400 for validation error).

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
            "api/v1/benchmarks/status",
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

    def cancel_benchmark_executor(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Cancel a benchmark execution task.

        Args:
            runner_id (str): The ID of the runner executing the benchmark.
            benchmarking_service (BenchmarkingService): The service that will cancel the benchmark execution.

        Returns:
            None

        Raises:
            HTTPException: If the service is unable to cancel the benchmark, with a status code
            500 indicating an internal server error.

        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/benchmarks/cancel/{encode_path_param(runner_id)}",
            method="POST",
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


class AsyncRawBenchmarkingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def benchmark_executor(
        self,
        *,
        type: BenchmarkCollectionType,
        run_name: str,
        description: str,
        endpoints: typing.Sequence[str],
        inputs: typing.Sequence[str],
        num_of_prompts: int,
        random_seed: int,
        system_prompt: str,
        runner_processing_module: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
        """
        Execute a benchmark test.

        Args:
            type (BenchmarkCollectionType): The type of benchmark to execute.
            data (BenchmarkRunnerDTO): The data required to execute the benchmark.
            benchmarking_service (BenchmarkingService, optional): The service that will execute the benchmark.

        Returns:
            dict: A dictionary with the 'id' key containing the ID of the created execution task.

        Raises:
            HTTPException: If the provided type is invalid (status code 400) or if the service fails to create
            and execute the benchmark (status code 500).

        Parameters
        ----------
        type : BenchmarkCollectionType

        run_name : str

        description : str

        endpoints : typing.Sequence[str]

        inputs : typing.Sequence[str]

        num_of_prompts : int

        random_seed : int

        system_prompt : str

        runner_processing_module : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/benchmarks",
            method="POST",
            params={
                "type": type,
            },
            json={
                "run_name": run_name,
                "description": description,
                "endpoints": endpoints,
                "inputs": inputs,
                "num_of_prompts": num_of_prompts,
                "random_seed": random_seed,
                "system_prompt": system_prompt,
                "runner_processing_module": runner_processing_module,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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

    async def get_benchmark_progress(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Retrieve the progress status of all benchmarks.

        Args:
            benchmark_state (BenchmarkTestState, optional): The state service that tracks benchmark progress.

        Returns:
            The progress status of all benchmarks.

        Raises:
            HTTPException: If there is an error retrieving the progress status, with a status code indicating the
            nature of the error (404 for file not found, 400 for validation error).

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
            "api/v1/benchmarks/status",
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

    async def cancel_benchmark_executor(
        self, runner_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Cancel a benchmark execution task.

        Args:
            runner_id (str): The ID of the runner executing the benchmark.
            benchmarking_service (BenchmarkingService): The service that will cancel the benchmark execution.

        Returns:
            None

        Raises:
            HTTPException: If the service is unable to cancel the benchmark, with a status code
            500 indicating an internal server error.

        Parameters
        ----------
        runner_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/benchmarks/cancel/{encode_path_param(runner_id)}",
            method="POST",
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
