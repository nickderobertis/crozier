

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.catalog_item_info_response import CatalogItemInfoResponse
from ..types.info_type_response import InfoTypeResponse
from ..types.microservice_container_images import MicroserviceContainerImages
from ..types.microservices_catalog_response import MicroservicesCatalogResponse
from .types.create_microservice_catalog_item_response import CreateMicroserviceCatalogItemResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCatalogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_microservices_catalog(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MicroservicesCatalogResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MicroservicesCatalogResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "catalog/microservices",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MicroservicesCatalogResponse,
                    parse_obj_as(
                        type_=MicroservicesCatalogResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def create_microservice_catalog_item(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        images: typing.Optional[MicroserviceContainerImages] = OMIT,
        publisher: typing.Optional[str] = OMIT,
        disk_required: typing.Optional[float] = OMIT,
        ram_required: typing.Optional[float] = OMIT,
        picture: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        registry_id: typing.Optional[float] = OMIT,
        input_type: typing.Optional[InfoTypeResponse] = OMIT,
        output_type: typing.Optional[InfoTypeResponse] = OMIT,
        config_example: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateMicroserviceCatalogItemResponse]:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        category : typing.Optional[str]

        images : typing.Optional[MicroserviceContainerImages]

        publisher : typing.Optional[str]

        disk_required : typing.Optional[float]

        ram_required : typing.Optional[float]

        picture : typing.Optional[str]

        is_public : typing.Optional[bool]

        registry_id : typing.Optional[float]

        input_type : typing.Optional[InfoTypeResponse]

        output_type : typing.Optional[InfoTypeResponse]

        config_example : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateMicroserviceCatalogItemResponse]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "catalog/microservices",
            method="POST",
            json={
                "name": name,
                "description": description,
                "category": category,
                "images": convert_and_respect_annotation_metadata(
                    object_=images, annotation=MicroserviceContainerImages, direction="write"
                ),
                "publisher": publisher,
                "diskRequired": disk_required,
                "ramRequired": ram_required,
                "picture": picture,
                "isPublic": is_public,
                "registryId": registry_id,
                "inputType": convert_and_respect_annotation_metadata(
                    object_=input_type, annotation=InfoTypeResponse, direction="write"
                ),
                "outputType": convert_and_respect_annotation_metadata(
                    object_=output_type, annotation=InfoTypeResponse, direction="write"
                ),
                "configExample": config_example,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateMicroserviceCatalogItemResponse,
                    parse_obj_as(
                        type_=CreateMicroserviceCatalogItemResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def get_microservice_catalog_item(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CatalogItemInfoResponse]:
        """
        Parameters
        ----------
        id : str
            Catalog Item Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CatalogItemInfoResponse]
            Catalog Item Info
        """
        _response = self._client_wrapper.httpx_client.request(
            f"catalog/microservices/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CatalogItemInfoResponse,
                    parse_obj_as(
                        type_=CatalogItemInfoResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def delete_microservice_catalog_item(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str
            Catalog Item Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"catalog/microservices/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def update_microservice_catalog_item(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        images: typing.Optional[MicroserviceContainerImages] = OMIT,
        publisher: typing.Optional[str] = OMIT,
        disk_required: typing.Optional[float] = OMIT,
        ram_required: typing.Optional[float] = OMIT,
        picture: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        registry_id: typing.Optional[float] = OMIT,
        input_type: typing.Optional[InfoTypeResponse] = OMIT,
        output_type: typing.Optional[InfoTypeResponse] = OMIT,
        config_example: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str
            Catalog Item Id

        name : typing.Optional[str]

        description : typing.Optional[str]

        category : typing.Optional[str]

        images : typing.Optional[MicroserviceContainerImages]

        publisher : typing.Optional[str]

        disk_required : typing.Optional[float]

        ram_required : typing.Optional[float]

        picture : typing.Optional[str]

        is_public : typing.Optional[bool]

        registry_id : typing.Optional[float]

        input_type : typing.Optional[InfoTypeResponse]

        output_type : typing.Optional[InfoTypeResponse]

        config_example : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"catalog/microservices/{encode_path_param(id)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "category": category,
                "images": convert_and_respect_annotation_metadata(
                    object_=images, annotation=MicroserviceContainerImages, direction="write"
                ),
                "publisher": publisher,
                "diskRequired": disk_required,
                "ramRequired": ram_required,
                "picture": picture,
                "isPublic": is_public,
                "registryId": registry_id,
                "inputType": convert_and_respect_annotation_metadata(
                    object_=input_type, annotation=InfoTypeResponse, direction="write"
                ),
                "outputType": convert_and_respect_annotation_metadata(
                    object_=output_type, annotation=InfoTypeResponse, direction="write"
                ),
                "configExample": config_example,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawCatalogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_microservices_catalog(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MicroservicesCatalogResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MicroservicesCatalogResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "catalog/microservices",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MicroservicesCatalogResponse,
                    parse_obj_as(
                        type_=MicroservicesCatalogResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def create_microservice_catalog_item(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        images: typing.Optional[MicroserviceContainerImages] = OMIT,
        publisher: typing.Optional[str] = OMIT,
        disk_required: typing.Optional[float] = OMIT,
        ram_required: typing.Optional[float] = OMIT,
        picture: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        registry_id: typing.Optional[float] = OMIT,
        input_type: typing.Optional[InfoTypeResponse] = OMIT,
        output_type: typing.Optional[InfoTypeResponse] = OMIT,
        config_example: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateMicroserviceCatalogItemResponse]:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        category : typing.Optional[str]

        images : typing.Optional[MicroserviceContainerImages]

        publisher : typing.Optional[str]

        disk_required : typing.Optional[float]

        ram_required : typing.Optional[float]

        picture : typing.Optional[str]

        is_public : typing.Optional[bool]

        registry_id : typing.Optional[float]

        input_type : typing.Optional[InfoTypeResponse]

        output_type : typing.Optional[InfoTypeResponse]

        config_example : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateMicroserviceCatalogItemResponse]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "catalog/microservices",
            method="POST",
            json={
                "name": name,
                "description": description,
                "category": category,
                "images": convert_and_respect_annotation_metadata(
                    object_=images, annotation=MicroserviceContainerImages, direction="write"
                ),
                "publisher": publisher,
                "diskRequired": disk_required,
                "ramRequired": ram_required,
                "picture": picture,
                "isPublic": is_public,
                "registryId": registry_id,
                "inputType": convert_and_respect_annotation_metadata(
                    object_=input_type, annotation=InfoTypeResponse, direction="write"
                ),
                "outputType": convert_and_respect_annotation_metadata(
                    object_=output_type, annotation=InfoTypeResponse, direction="write"
                ),
                "configExample": config_example,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateMicroserviceCatalogItemResponse,
                    parse_obj_as(
                        type_=CreateMicroserviceCatalogItemResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def get_microservice_catalog_item(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CatalogItemInfoResponse]:
        """
        Parameters
        ----------
        id : str
            Catalog Item Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CatalogItemInfoResponse]
            Catalog Item Info
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"catalog/microservices/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CatalogItemInfoResponse,
                    parse_obj_as(
                        type_=CatalogItemInfoResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def delete_microservice_catalog_item(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str
            Catalog Item Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"catalog/microservices/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def update_microservice_catalog_item(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        images: typing.Optional[MicroserviceContainerImages] = OMIT,
        publisher: typing.Optional[str] = OMIT,
        disk_required: typing.Optional[float] = OMIT,
        ram_required: typing.Optional[float] = OMIT,
        picture: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        registry_id: typing.Optional[float] = OMIT,
        input_type: typing.Optional[InfoTypeResponse] = OMIT,
        output_type: typing.Optional[InfoTypeResponse] = OMIT,
        config_example: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str
            Catalog Item Id

        name : typing.Optional[str]

        description : typing.Optional[str]

        category : typing.Optional[str]

        images : typing.Optional[MicroserviceContainerImages]

        publisher : typing.Optional[str]

        disk_required : typing.Optional[float]

        ram_required : typing.Optional[float]

        picture : typing.Optional[str]

        is_public : typing.Optional[bool]

        registry_id : typing.Optional[float]

        input_type : typing.Optional[InfoTypeResponse]

        output_type : typing.Optional[InfoTypeResponse]

        config_example : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"catalog/microservices/{encode_path_param(id)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "category": category,
                "images": convert_and_respect_annotation_metadata(
                    object_=images, annotation=MicroserviceContainerImages, direction="write"
                ),
                "publisher": publisher,
                "diskRequired": disk_required,
                "ramRequired": ram_required,
                "picture": picture,
                "isPublic": is_public,
                "registryId": registry_id,
                "inputType": convert_and_respect_annotation_metadata(
                    object_=input_type, annotation=InfoTypeResponse, direction="write"
                ),
                "outputType": convert_and_respect_annotation_metadata(
                    object_=output_type, annotation=InfoTypeResponse, direction="write"
                ),
                "configExample": config_example,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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
