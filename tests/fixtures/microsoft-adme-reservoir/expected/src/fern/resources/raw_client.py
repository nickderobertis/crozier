

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_acceptable_error import NotAcceptableError
from ..errors.not_found_error import NotFoundError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.bad_request_error_body import BadRequestErrorBody
from ..types.dataspace_dto import DataspaceDto
from ..types.forbidden_error_body import ForbiddenErrorBody
from ..types.internal_server_error_body import InternalServerErrorBody
from ..types.not_acceptable_error_body import NotAcceptableErrorBody
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.too_many_requests_error_body import TooManyRequestsErrorBody
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from .types.data_array_read_api_get_array_meta_data_response import DataArrayReadApiGetArrayMetaDataResponse
from .types.data_array_read_api_get_array_request_format import DataArrayReadApiGetArrayRequestFormat
from .types.data_array_read_api_get_array_response import DataArrayReadApiGetArrayResponse
from .types.data_array_read_api_get_object_arrays_response_item import DataArrayReadApiGetObjectArraysResponseItem
from .types.objects_read_api_get_data_object_request_format import ObjectsReadApiGetDataObjectRequestFormat
from .types.objects_read_api_get_data_object_response_item import ObjectsReadApiGetDataObjectResponseItem
from .types.resources_read_api_graph_resources_response_item import ResourcesReadApiGraphResourcesResponseItem
from .types.resources_read_api_graph_sources_response_item import ResourcesReadApiGraphSourcesResponseItem
from .types.resources_read_api_graph_targets_response_item import ResourcesReadApiGraphTargetsResponseItem
from .types.resources_read_api_list_dataspaces_response_item import ResourcesReadApiListDataspacesResponseItem
from .types.resources_read_api_list_resources_by_types_response_item import (
    ResourcesReadApiListResourcesByTypesResponseItem,
)
from .types.resources_read_api_list_resources_response_item import ResourcesReadApiListResourcesResponseItem
from .types.resources_read_api_list_sources_response_item import ResourcesReadApiListSourcesResponseItem
from .types.resources_read_api_list_targets_response_item import ResourcesReadApiListTargetsResponseItem
from .types.resources_read_api_list_types_response_item import ResourcesReadApiListTypesResponseItem
from pydantic import ValidationError


class RawResourcesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def resources_read_api_list_dataspaces(
        self,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ResourcesReadApiListDataspacesResponseItem]]:
        """
        List the dataspaces available in a server. Output can be paginated.

        Parameters
        ----------
        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ResourcesReadApiListDataspacesResponseItem]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "dataspaces",
            method="GET",
            params={
                "$skip": skip,
                "$top": top,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiListDataspacesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiListDataspacesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def resources_read_api_graph_resources(
        self,
        dataspace_id: str,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        data_object_types: typing.Optional[str] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ResourcesReadApiGraphResourcesResponseItem]]:
        """
        Create a graph for all resources in a dataspaces.
            Output can be paginated and filtered by types, content, last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        data_object_types : typing.Optional[str]
            If present, only objects with given types will be listed. Provided as comma separated list.

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ResourcesReadApiGraphResourcesResponseItem]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/graph/all",
            method="GET",
            params={
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "dataObjectTypes": data_object_types,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiGraphResourcesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiGraphResourcesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def resources_read_api_graph_sources(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        data_object_types: typing.Optional[str] = None,
        depth: typing.Optional[float] = None,
        include_secondary_targets: typing.Optional[bool] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ResourcesReadApiGraphSourcesResponseItem]]:
        """
        Graph all resources referencing a given resource.
            Referencing can be recursive with a depth greater than 1.
            Includes the relationships between the resources.
            Output can be paginated and filtered by content, types and last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        version : typing.Optional[str]
            Optional version of the object

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        data_object_types : typing.Optional[str]
            If present, only objects with given types will be listed. Provided as comma separated list.

        depth : typing.Optional[float]
            If present, indicate the number of recursive levels when looking for relations

        include_secondary_targets : typing.Optional[bool]
            If present, indicate that secondary targets should be included in the response

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ResourcesReadApiGraphSourcesResponseItem]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/graph/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/sources",
            method="GET",
            params={
                "version": version,
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "dataObjectTypes": data_object_types,
                "depth": depth,
                "includeSecondaryTargets": include_secondary_targets,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiGraphSourcesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiGraphSourcesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def resources_read_api_graph_targets(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        data_object_types: typing.Optional[str] = None,
        depth: typing.Optional[float] = None,
        include_secondary_sources: typing.Optional[bool] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ResourcesReadApiGraphTargetsResponseItem]]:
        """
        Graph all resources referenced by a given resource.
            Referencing can be recursive with a depth greater than 1.
            Includes the relationships between the resources.
            Output can be paginated and filtered by content, types and last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        version : typing.Optional[str]
            Optional version of the object

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        data_object_types : typing.Optional[str]
            If present, only objects with given types will be listed. Provided as comma separated list.

        depth : typing.Optional[float]
            If present, indicate the number of recursive levels when looking for relations

        include_secondary_sources : typing.Optional[bool]
            If present, indicate that secondary sources should be included in the response

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ResourcesReadApiGraphTargetsResponseItem]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/graph/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/targets",
            method="GET",
            params={
                "version": version,
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "dataObjectTypes": data_object_types,
                "depth": depth,
                "includeSecondarySources": include_secondary_sources,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiGraphTargetsResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiGraphTargetsResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def resources_read_api_get_dataspace_info(
        self, dataspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DataspaceDto]:
        """
        Get all information bout explicit dataspace.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DataspaceDto]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/info",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DataspaceDto,
                    parse_obj_as(
                        type_=DataspaceDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def resources_read_api_lock_dataspace(
        self, dataspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[bool]:
        """
        Set a dataspace read-only.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/lock",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def resources_read_api_unlock_dataspace(
        self, dataspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[bool]:
        """
        Set a dataspace read-write.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/lock",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def resources_read_api_list_types(
        self,
        dataspace_id: str,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ResourcesReadApiListTypesResponseItem]]:
        """
        List the types present in the dataspace, and the number of items for each type.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ResourcesReadApiListTypesResponseItem]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources",
            method="GET",
            params={
                "$skip": skip,
                "$top": top,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiListTypesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiListTypesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def resources_read_api_list_resources(
        self,
        dataspace_id: str,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        data_object_types: typing.Optional[str] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ResourcesReadApiListResourcesResponseItem]]:
        """
        List all resources in a dataspaces.
            Output can be paginated and filtered by types, content, last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        data_object_types : typing.Optional[str]
            If present, only objects with given types will be listed. Provided as comma separated list.

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ResourcesReadApiListResourcesResponseItem]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/all",
            method="GET",
            params={
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "dataObjectTypes": data_object_types,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiListResourcesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiListResourcesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def resources_read_api_list_resources_by_types(
        self,
        dataspace_id: str,
        data_object_type: str,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ResourcesReadApiListResourcesByTypesResponseItem]]:
        """
        List all resources of a given type inside a dataspace.
            Output can be paginated and filtered by content, last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ResourcesReadApiListResourcesByTypesResponseItem]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}",
            method="GET",
            params={
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiListResourcesByTypesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiListResourcesByTypesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def objects_read_api_get_data_object(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        format: typing.Optional[ObjectsReadApiGetDataObjectRequestFormat] = None,
        array_metadata: typing.Optional[bool] = None,
        array_values: typing.Optional[bool] = None,
        referenced_content: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ObjectsReadApiGetDataObjectResponseItem]]:
        """
        Get the actual content of a data object formatted as xml or json.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        version : typing.Optional[str]
            Optional version of the object

        format : typing.Optional[ObjectsReadApiGetDataObjectRequestFormat]
            Expected return format

        array_metadata : typing.Optional[bool]
            If true, includes the content of referenced objects and includes the metadata of arrays such as size and type

        array_values : typing.Optional[bool]
            If true, includes the content of referenced objects and the content of array values

        referenced_content : typing.Optional[bool]
            If true, includes the content of referenced objects

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ObjectsReadApiGetDataObjectResponseItem]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}/{encode_path_param(guid)}",
            method="GET",
            params={
                "version": version,
                "$format": format,
                "arrayMetadata": array_metadata,
                "arrayValues": array_values,
                "referencedContent": referenced_content,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ObjectsReadApiGetDataObjectResponseItem],
                    parse_obj_as(
                        type_=typing.List[ObjectsReadApiGetDataObjectResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def data_array_read_api_get_object_arrays(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[DataArrayReadApiGetObjectArraysResponseItem]]:
        """
        Get the description of a all the arrays (Type and dimensions) referenced by a data object.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        version : typing.Optional[str]
            Optional version of the object

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[DataArrayReadApiGetObjectArraysResponseItem]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/arrays",
            method="GET",
            params={
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DataArrayReadApiGetObjectArraysResponseItem],
                    parse_obj_as(
                        type_=typing.List[DataArrayReadApiGetObjectArraysResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def data_array_read_api_get_array(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        path_in_resource: str,
        *,
        version: typing.Optional[str] = None,
        starts: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        counts: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        format: typing.Optional[DataArrayReadApiGetArrayRequestFormat] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DataArrayReadApiGetArrayResponse]:
        """
        For large arrays, it is recommended to use starts and counts and get array by slices.
              Note that starts and counts need to be used together or not at all.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        path_in_resource : str
            Identifier of the array inside the container.

        version : typing.Optional[str]
            Optional version of the object

        starts : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            When selecting a subarray, start of the slice in each dimension

        counts : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            When selecting a subarray, number of items in each dimension

        format : typing.Optional[DataArrayReadApiGetArrayRequestFormat]
            Representation of the array: JSON(default) or base64

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DataArrayReadApiGetArrayResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/arrays/{encode_path_param(path_in_resource)}",
            method="GET",
            params={
                "version": version,
                "starts": starts,
                "counts": counts,
                "format": format,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DataArrayReadApiGetArrayResponse,
                    parse_obj_as(
                        type_=DataArrayReadApiGetArrayResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def data_array_read_api_get_array_meta_data(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        path_in_resource: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DataArrayReadApiGetArrayMetaDataResponse]:
        """
        Returns type and dimension of the array.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        path_in_resource : str
            Identifier of the array inside the container.

        version : typing.Optional[str]
            Optional version of the object

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DataArrayReadApiGetArrayMetaDataResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/arrays/{encode_path_param(path_in_resource)}/metadata",
            method="GET",
            params={
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DataArrayReadApiGetArrayMetaDataResponse,
                    parse_obj_as(
                        type_=DataArrayReadApiGetArrayMetaDataResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def resources_read_api_list_sources(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        data_object_types: typing.Optional[str] = None,
        depth: typing.Optional[float] = None,
        include_secondary_targets: typing.Optional[bool] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ResourcesReadApiListSourcesResponseItem]]:
        """
        List all resources referencing a given resource.
            Referencing can be recursive with a depth greater than 1.
            Output can be paginated and filtered by content, types and last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        version : typing.Optional[str]
            Optional version of the object

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        data_object_types : typing.Optional[str]
            If present, only objects with given types will be listed. Provided as comma separated list.

        depth : typing.Optional[float]
            If present, indicate the number of recursive levels when looking for relations

        include_secondary_targets : typing.Optional[bool]
            If present, indicate that secondary targets should be included in the response

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ResourcesReadApiListSourcesResponseItem]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/sources",
            method="GET",
            params={
                "version": version,
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "dataObjectTypes": data_object_types,
                "depth": depth,
                "includeSecondaryTargets": include_secondary_targets,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiListSourcesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiListSourcesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def resources_read_api_list_targets(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        data_object_types: typing.Optional[str] = None,
        depth: typing.Optional[float] = None,
        include_secondary_sources: typing.Optional[bool] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ResourcesReadApiListTargetsResponseItem]]:
        """
        List all resources referenced by a given resource.
            Referencing can be recursive with a depth greater than 1.
            Output can be paginated and filtered by content, types and last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        version : typing.Optional[str]
            Optional version of the object

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        data_object_types : typing.Optional[str]
            If present, only objects with given types will be listed. Provided as comma separated list.

        depth : typing.Optional[float]
            If present, indicate the number of recursive levels when looking for relations

        include_secondary_sources : typing.Optional[bool]
            If present, indicate that secondary sources should be included in the response

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ResourcesReadApiListTargetsResponseItem]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/targets",
            method="GET",
            params={
                "version": version,
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "dataObjectTypes": data_object_types,
                "depth": depth,
                "includeSecondarySources": include_secondary_sources,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiListTargetsResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiListTargetsResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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


class AsyncRawResourcesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def resources_read_api_list_dataspaces(
        self,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ResourcesReadApiListDataspacesResponseItem]]:
        """
        List the dataspaces available in a server. Output can be paginated.

        Parameters
        ----------
        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ResourcesReadApiListDataspacesResponseItem]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "dataspaces",
            method="GET",
            params={
                "$skip": skip,
                "$top": top,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiListDataspacesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiListDataspacesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def resources_read_api_graph_resources(
        self,
        dataspace_id: str,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        data_object_types: typing.Optional[str] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ResourcesReadApiGraphResourcesResponseItem]]:
        """
        Create a graph for all resources in a dataspaces.
            Output can be paginated and filtered by types, content, last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        data_object_types : typing.Optional[str]
            If present, only objects with given types will be listed. Provided as comma separated list.

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ResourcesReadApiGraphResourcesResponseItem]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/graph/all",
            method="GET",
            params={
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "dataObjectTypes": data_object_types,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiGraphResourcesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiGraphResourcesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def resources_read_api_graph_sources(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        data_object_types: typing.Optional[str] = None,
        depth: typing.Optional[float] = None,
        include_secondary_targets: typing.Optional[bool] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ResourcesReadApiGraphSourcesResponseItem]]:
        """
        Graph all resources referencing a given resource.
            Referencing can be recursive with a depth greater than 1.
            Includes the relationships between the resources.
            Output can be paginated and filtered by content, types and last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        version : typing.Optional[str]
            Optional version of the object

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        data_object_types : typing.Optional[str]
            If present, only objects with given types will be listed. Provided as comma separated list.

        depth : typing.Optional[float]
            If present, indicate the number of recursive levels when looking for relations

        include_secondary_targets : typing.Optional[bool]
            If present, indicate that secondary targets should be included in the response

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ResourcesReadApiGraphSourcesResponseItem]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/graph/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/sources",
            method="GET",
            params={
                "version": version,
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "dataObjectTypes": data_object_types,
                "depth": depth,
                "includeSecondaryTargets": include_secondary_targets,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiGraphSourcesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiGraphSourcesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def resources_read_api_graph_targets(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        data_object_types: typing.Optional[str] = None,
        depth: typing.Optional[float] = None,
        include_secondary_sources: typing.Optional[bool] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ResourcesReadApiGraphTargetsResponseItem]]:
        """
        Graph all resources referenced by a given resource.
            Referencing can be recursive with a depth greater than 1.
            Includes the relationships between the resources.
            Output can be paginated and filtered by content, types and last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        version : typing.Optional[str]
            Optional version of the object

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        data_object_types : typing.Optional[str]
            If present, only objects with given types will be listed. Provided as comma separated list.

        depth : typing.Optional[float]
            If present, indicate the number of recursive levels when looking for relations

        include_secondary_sources : typing.Optional[bool]
            If present, indicate that secondary sources should be included in the response

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ResourcesReadApiGraphTargetsResponseItem]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/graph/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/targets",
            method="GET",
            params={
                "version": version,
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "dataObjectTypes": data_object_types,
                "depth": depth,
                "includeSecondarySources": include_secondary_sources,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiGraphTargetsResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiGraphTargetsResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def resources_read_api_get_dataspace_info(
        self, dataspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DataspaceDto]:
        """
        Get all information bout explicit dataspace.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DataspaceDto]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/info",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DataspaceDto,
                    parse_obj_as(
                        type_=DataspaceDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def resources_read_api_lock_dataspace(
        self, dataspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[bool]:
        """
        Set a dataspace read-only.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/lock",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def resources_read_api_unlock_dataspace(
        self, dataspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[bool]:
        """
        Set a dataspace read-write.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/lock",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def resources_read_api_list_types(
        self,
        dataspace_id: str,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ResourcesReadApiListTypesResponseItem]]:
        """
        List the types present in the dataspace, and the number of items for each type.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ResourcesReadApiListTypesResponseItem]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources",
            method="GET",
            params={
                "$skip": skip,
                "$top": top,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiListTypesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiListTypesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def resources_read_api_list_resources(
        self,
        dataspace_id: str,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        data_object_types: typing.Optional[str] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ResourcesReadApiListResourcesResponseItem]]:
        """
        List all resources in a dataspaces.
            Output can be paginated and filtered by types, content, last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        data_object_types : typing.Optional[str]
            If present, only objects with given types will be listed. Provided as comma separated list.

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ResourcesReadApiListResourcesResponseItem]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/all",
            method="GET",
            params={
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "dataObjectTypes": data_object_types,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiListResourcesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiListResourcesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def resources_read_api_list_resources_by_types(
        self,
        dataspace_id: str,
        data_object_type: str,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ResourcesReadApiListResourcesByTypesResponseItem]]:
        """
        List all resources of a given type inside a dataspace.
            Output can be paginated and filtered by content, last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ResourcesReadApiListResourcesByTypesResponseItem]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}",
            method="GET",
            params={
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiListResourcesByTypesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiListResourcesByTypesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def objects_read_api_get_data_object(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        format: typing.Optional[ObjectsReadApiGetDataObjectRequestFormat] = None,
        array_metadata: typing.Optional[bool] = None,
        array_values: typing.Optional[bool] = None,
        referenced_content: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ObjectsReadApiGetDataObjectResponseItem]]:
        """
        Get the actual content of a data object formatted as xml or json.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        version : typing.Optional[str]
            Optional version of the object

        format : typing.Optional[ObjectsReadApiGetDataObjectRequestFormat]
            Expected return format

        array_metadata : typing.Optional[bool]
            If true, includes the content of referenced objects and includes the metadata of arrays such as size and type

        array_values : typing.Optional[bool]
            If true, includes the content of referenced objects and the content of array values

        referenced_content : typing.Optional[bool]
            If true, includes the content of referenced objects

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ObjectsReadApiGetDataObjectResponseItem]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}/{encode_path_param(guid)}",
            method="GET",
            params={
                "version": version,
                "$format": format,
                "arrayMetadata": array_metadata,
                "arrayValues": array_values,
                "referencedContent": referenced_content,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ObjectsReadApiGetDataObjectResponseItem],
                    parse_obj_as(
                        type_=typing.List[ObjectsReadApiGetDataObjectResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def data_array_read_api_get_object_arrays(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[DataArrayReadApiGetObjectArraysResponseItem]]:
        """
        Get the description of a all the arrays (Type and dimensions) referenced by a data object.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        version : typing.Optional[str]
            Optional version of the object

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[DataArrayReadApiGetObjectArraysResponseItem]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/arrays",
            method="GET",
            params={
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DataArrayReadApiGetObjectArraysResponseItem],
                    parse_obj_as(
                        type_=typing.List[DataArrayReadApiGetObjectArraysResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def data_array_read_api_get_array(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        path_in_resource: str,
        *,
        version: typing.Optional[str] = None,
        starts: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        counts: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        format: typing.Optional[DataArrayReadApiGetArrayRequestFormat] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DataArrayReadApiGetArrayResponse]:
        """
        For large arrays, it is recommended to use starts and counts and get array by slices.
              Note that starts and counts need to be used together or not at all.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        path_in_resource : str
            Identifier of the array inside the container.

        version : typing.Optional[str]
            Optional version of the object

        starts : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            When selecting a subarray, start of the slice in each dimension

        counts : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            When selecting a subarray, number of items in each dimension

        format : typing.Optional[DataArrayReadApiGetArrayRequestFormat]
            Representation of the array: JSON(default) or base64

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DataArrayReadApiGetArrayResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/arrays/{encode_path_param(path_in_resource)}",
            method="GET",
            params={
                "version": version,
                "starts": starts,
                "counts": counts,
                "format": format,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DataArrayReadApiGetArrayResponse,
                    parse_obj_as(
                        type_=DataArrayReadApiGetArrayResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def data_array_read_api_get_array_meta_data(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        path_in_resource: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DataArrayReadApiGetArrayMetaDataResponse]:
        """
        Returns type and dimension of the array.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        path_in_resource : str
            Identifier of the array inside the container.

        version : typing.Optional[str]
            Optional version of the object

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DataArrayReadApiGetArrayMetaDataResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/arrays/{encode_path_param(path_in_resource)}/metadata",
            method="GET",
            params={
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DataArrayReadApiGetArrayMetaDataResponse,
                    parse_obj_as(
                        type_=DataArrayReadApiGetArrayMetaDataResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def resources_read_api_list_sources(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        data_object_types: typing.Optional[str] = None,
        depth: typing.Optional[float] = None,
        include_secondary_targets: typing.Optional[bool] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ResourcesReadApiListSourcesResponseItem]]:
        """
        List all resources referencing a given resource.
            Referencing can be recursive with a depth greater than 1.
            Output can be paginated and filtered by content, types and last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        version : typing.Optional[str]
            Optional version of the object

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        data_object_types : typing.Optional[str]
            If present, only objects with given types will be listed. Provided as comma separated list.

        depth : typing.Optional[float]
            If present, indicate the number of recursive levels when looking for relations

        include_secondary_targets : typing.Optional[bool]
            If present, indicate that secondary targets should be included in the response

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ResourcesReadApiListSourcesResponseItem]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/sources",
            method="GET",
            params={
                "version": version,
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "dataObjectTypes": data_object_types,
                "depth": depth,
                "includeSecondaryTargets": include_secondary_targets,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiListSourcesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiListSourcesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def resources_read_api_list_targets(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        filter: typing.Optional[str] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        data_object_types: typing.Optional[str] = None,
        depth: typing.Optional[float] = None,
        include_secondary_sources: typing.Optional[bool] = None,
        count_objects: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ResourcesReadApiListTargetsResponseItem]]:
        """
        List all resources referenced by a given resource.
            Referencing can be recursive with a depth greater than 1.
            Output can be paginated and filtered by content, types and last update time.

        Parameters
        ----------
        dataspace_id : str
            Name of dataspace

        data_object_type : str
            Energistics type of the object

        guid : str
            Unique Id of the object

        version : typing.Optional[str]
            Optional version of the object

        skip : typing.Optional[float]
            ODATA Pagination: Index of first item returned. [0..100000]

        top : typing.Optional[float]
            ODATA Pagination: Maximum number of items returned. [1..10000]

        filter : typing.Optional[str]
            ODATA filter using XPath syntax

        store_last_write_filter : typing.Optional[dt.datetime]
            If present, only the object modified after given date will be listed.

        data_object_types : typing.Optional[str]
            If present, only objects with given types will be listed. Provided as comma separated list.

        depth : typing.Optional[float]
            If present, indicate the number of recursive levels when looking for relations

        include_secondary_sources : typing.Optional[bool]
            If present, indicate that secondary sources should be included in the response

        count_objects : typing.Optional[bool]
            If true, the source and target count will be computed for each resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ResourcesReadApiListTargetsResponseItem]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dataspaces/{encode_path_param(dataspace_id)}/resources/{encode_path_param(data_object_type)}/{encode_path_param(guid)}/targets",
            method="GET",
            params={
                "version": version,
                "$skip": skip,
                "$top": top,
                "$filter": filter,
                "storeLastWriteFilter": serialize_datetime(store_last_write_filter)
                if store_last_write_filter is not None
                else None,
                "dataObjectTypes": data_object_types,
                "depth": depth,
                "includeSecondarySources": include_secondary_sources,
                "countObjects": count_objects,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ResourcesReadApiListTargetsResponseItem],
                    parse_obj_as(
                        type_=typing.List[ResourcesReadApiListTargetsResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotAcceptableErrorBody,
                        parse_obj_as(
                            type_=NotAcceptableErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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
