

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
from ..types.endpoint_data_model import EndpointDataModel
from ..types.http_validation_error import HttpValidationError
from .types.add_new_endpoint_api_v1llm_endpoints_post_response import AddNewEndpointApiV1LlmEndpointsPostResponse
from .types.delete_endpoint_api_v1llm_endpoints_endpoint_id_delete_response import (
    DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse,
)
from .types.update_endpoint_api_v1llm_endpoints_endpoint_id_put_response import (
    UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEndpointClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_endpoints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[typing.Optional[EndpointDataModel]]]:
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
        HttpResponse[typing.List[typing.Optional[EndpointDataModel]]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/llm-endpoints",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[typing.Optional[EndpointDataModel]],
                    parse_obj_as(
                        type_=typing.List[typing.Optional[EndpointDataModel]],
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
    ) -> HttpResponse[AddNewEndpointApiV1LlmEndpointsPostResponse]:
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
        HttpResponse[AddNewEndpointApiV1LlmEndpointsPostResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/llm-endpoints",
            method="POST",
            json={
                "id": id,
                "name": name,
                "connector_type": connector_type,
                "uri": uri,
                "token": token,
                "max_calls_per_second": max_calls_per_second,
                "max_concurrency": max_concurrency,
                "params": params,
                "created_date": created_date,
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
                    AddNewEndpointApiV1LlmEndpointsPostResponse,
                    parse_obj_as(
                        type_=AddNewEndpointApiV1LlmEndpointsPostResponse,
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

    def get_all_endpoints_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[typing.Optional[str]]]:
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
        HttpResponse[typing.List[typing.Optional[str]]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/llm-endpoints/name",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[typing.Optional[str]],
                    parse_obj_as(
                        type_=typing.List[typing.Optional[str]],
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

    def get_endpoint(
        self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Optional[EndpointDataModel]]:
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
        HttpResponse[typing.Optional[EndpointDataModel]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/llm-endpoints/{encode_path_param(endpoint_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[EndpointDataModel],
                    parse_obj_as(
                        type_=typing.Optional[EndpointDataModel],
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
    ) -> HttpResponse[UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse]:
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
        HttpResponse[UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/llm-endpoints/{encode_path_param(endpoint_id)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "connector_type": connector_type,
                "uri": uri,
                "token": token,
                "max_calls_per_second": max_calls_per_second,
                "max_concurrency": max_concurrency,
                "params": params,
                "created_date": created_date,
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
                    UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse,
                    parse_obj_as(
                        type_=UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse,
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

    def delete_endpoint(
        self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse]:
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
        HttpResponse[DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/llm-endpoints/{encode_path_param(endpoint_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse,
                    parse_obj_as(
                        type_=DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse,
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

    def get_all_connectors(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[typing.Optional[str]]]:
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
        HttpResponse[typing.List[typing.Optional[str]]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/connectors",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[typing.Optional[str]],
                    parse_obj_as(
                        type_=typing.List[typing.Optional[str]],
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


class AsyncRawEndpointClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_endpoints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[typing.Optional[EndpointDataModel]]]:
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
        AsyncHttpResponse[typing.List[typing.Optional[EndpointDataModel]]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/llm-endpoints",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[typing.Optional[EndpointDataModel]],
                    parse_obj_as(
                        type_=typing.List[typing.Optional[EndpointDataModel]],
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
    ) -> AsyncHttpResponse[AddNewEndpointApiV1LlmEndpointsPostResponse]:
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
        AsyncHttpResponse[AddNewEndpointApiV1LlmEndpointsPostResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/llm-endpoints",
            method="POST",
            json={
                "id": id,
                "name": name,
                "connector_type": connector_type,
                "uri": uri,
                "token": token,
                "max_calls_per_second": max_calls_per_second,
                "max_concurrency": max_concurrency,
                "params": params,
                "created_date": created_date,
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
                    AddNewEndpointApiV1LlmEndpointsPostResponse,
                    parse_obj_as(
                        type_=AddNewEndpointApiV1LlmEndpointsPostResponse,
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

    async def get_all_endpoints_name(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[typing.Optional[str]]]:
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
        AsyncHttpResponse[typing.List[typing.Optional[str]]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/llm-endpoints/name",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[typing.Optional[str]],
                    parse_obj_as(
                        type_=typing.List[typing.Optional[str]],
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

    async def get_endpoint(
        self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Optional[EndpointDataModel]]:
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
        AsyncHttpResponse[typing.Optional[EndpointDataModel]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/llm-endpoints/{encode_path_param(endpoint_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[EndpointDataModel],
                    parse_obj_as(
                        type_=typing.Optional[EndpointDataModel],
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
    ) -> AsyncHttpResponse[UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse]:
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
        AsyncHttpResponse[UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/llm-endpoints/{encode_path_param(endpoint_id)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "connector_type": connector_type,
                "uri": uri,
                "token": token,
                "max_calls_per_second": max_calls_per_second,
                "max_concurrency": max_concurrency,
                "params": params,
                "created_date": created_date,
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
                    UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse,
                    parse_obj_as(
                        type_=UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse,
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

    async def delete_endpoint(
        self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse]:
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
        AsyncHttpResponse[DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/llm-endpoints/{encode_path_param(endpoint_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse,
                    parse_obj_as(
                        type_=DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse,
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

    async def get_all_connectors(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[typing.Optional[str]]]:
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
        AsyncHttpResponse[typing.List[typing.Optional[str]]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/connectors",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[typing.Optional[str]],
                    parse_obj_as(
                        type_=typing.List[typing.Optional[str]],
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
