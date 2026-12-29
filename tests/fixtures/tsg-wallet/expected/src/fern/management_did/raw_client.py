

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..types.did_document_dto import DidDocumentDto
from ..types.error_dto import ErrorDto
from ..types.service_dto import ServiceDto
from .types.did_management_controller_get_services_request_order import DidManagementControllerGetServicesRequestOrder
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawManagementDidClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def did_management_controller_get_did_document(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DidDocumentDto]:
        """
        Retrieves the current DID document for this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DidDocumentDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/did",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DidDocumentDto,
                    parse_obj_as(
                        type_=DidDocumentDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    def did_management_controller_get_services(
        self,
        *,
        order: typing.Optional[DidManagementControllerGetServicesRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ServiceDto]]:
        """
        Retrieves the currently registered DID services for this wallet

        Parameters
        ----------
        order : typing.Optional[DidManagementControllerGetServicesRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ServiceDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/did/services",
            method="GET",
            params={
                "order": order,
                "order_by": order_by,
                "page": page,
                "per_page": per_page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ServiceDto],
                    parse_obj_as(
                        type_=typing.List[ServiceDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    def did_management_controller_add_service(
        self, *, id: str, type: str, service_endpoint: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ServiceDto]:
        """
        Registers a new DID service for this wallet

        Parameters
        ----------
        id : str

        type : str

        service_endpoint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServiceDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/did/services",
            method="POST",
            json={
                "id": id,
                "type": type,
                "serviceEndpoint": service_endpoint,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServiceDto,
                    parse_obj_as(
                        type_=ServiceDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    def did_management_controller_update_service(
        self,
        id_: str,
        *,
        id: str,
        type: str,
        service_endpoint: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ServiceDto]:
        """
        Updates an existing DID service for this wallet

        Parameters
        ----------
        id_ : str

        id : str

        type : str

        service_endpoint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServiceDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/management/did/services/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "type": type,
                "serviceEndpoint": service_endpoint,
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
                    ServiceDto,
                    parse_obj_as(
                        type_=ServiceDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    def did_management_controller_delete_service(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes an existing DID service for this wallet

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/management/did/services/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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


class AsyncRawManagementDidClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def did_management_controller_get_did_document(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DidDocumentDto]:
        """
        Retrieves the current DID document for this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DidDocumentDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/did",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DidDocumentDto,
                    parse_obj_as(
                        type_=DidDocumentDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    async def did_management_controller_get_services(
        self,
        *,
        order: typing.Optional[DidManagementControllerGetServicesRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ServiceDto]]:
        """
        Retrieves the currently registered DID services for this wallet

        Parameters
        ----------
        order : typing.Optional[DidManagementControllerGetServicesRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ServiceDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/did/services",
            method="GET",
            params={
                "order": order,
                "order_by": order_by,
                "page": page,
                "per_page": per_page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ServiceDto],
                    parse_obj_as(
                        type_=typing.List[ServiceDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    async def did_management_controller_add_service(
        self, *, id: str, type: str, service_endpoint: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ServiceDto]:
        """
        Registers a new DID service for this wallet

        Parameters
        ----------
        id : str

        type : str

        service_endpoint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServiceDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/did/services",
            method="POST",
            json={
                "id": id,
                "type": type,
                "serviceEndpoint": service_endpoint,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServiceDto,
                    parse_obj_as(
                        type_=ServiceDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    async def did_management_controller_update_service(
        self,
        id_: str,
        *,
        id: str,
        type: str,
        service_endpoint: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ServiceDto]:
        """
        Updates an existing DID service for this wallet

        Parameters
        ----------
        id_ : str

        id : str

        type : str

        service_endpoint : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServiceDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/management/did/services/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "type": type,
                "serviceEndpoint": service_endpoint,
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
                    ServiceDto,
                    parse_obj_as(
                        type_=ServiceDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    async def did_management_controller_delete_service(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes an existing DID service for this wallet

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/management/did/services/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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
