

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dataspace_dto import DataspaceDto
from .raw_client import AsyncRawResourcesClient, RawResourcesClient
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


class ResourcesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawResourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawResourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawResourcesClient
        """
        return self._raw_client

    def resources_read_api_list_dataspaces(
        self,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ResourcesReadApiListDataspacesResponseItem]:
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
        typing.List[ResourcesReadApiListDataspacesResponseItem]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.resources_read_api_list_dataspaces()
        """
        _response = self._raw_client.resources_read_api_list_dataspaces(
            skip=skip, top=top, store_last_write_filter=store_last_write_filter, request_options=request_options
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiGraphResourcesResponseItem]:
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
        typing.List[ResourcesReadApiGraphResourcesResponseItem]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.resources_read_api_graph_resources(
            dataspace_id="demo/Volve",
        )
        """
        _response = self._raw_client.resources_read_api_graph_resources(
            dataspace_id,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            data_object_types=data_object_types,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiGraphSourcesResponseItem]:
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
        typing.List[ResourcesReadApiGraphSourcesResponseItem]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.resources_read_api_graph_sources(
            dataspace_id="demo/Volve",
            data_object_type="resqml20.obj_ContinuousProperty",
            guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
            include_secondary_targets=False,
        )
        """
        _response = self._raw_client.resources_read_api_graph_sources(
            dataspace_id,
            data_object_type,
            guid,
            version=version,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            data_object_types=data_object_types,
            depth=depth,
            include_secondary_targets=include_secondary_targets,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiGraphTargetsResponseItem]:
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
        typing.List[ResourcesReadApiGraphTargetsResponseItem]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.resources_read_api_graph_targets(
            dataspace_id="demo/Volve",
            data_object_type="resqml20.obj_ContinuousProperty",
            guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
            include_secondary_sources=False,
        )
        """
        _response = self._raw_client.resources_read_api_graph_targets(
            dataspace_id,
            data_object_type,
            guid,
            version=version,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            data_object_types=data_object_types,
            depth=depth,
            include_secondary_sources=include_secondary_sources,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data

    def resources_read_api_get_dataspace_info(
        self, dataspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DataspaceDto:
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
        DataspaceDto
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.resources_read_api_get_dataspace_info(
            dataspace_id="demo/Volve",
        )
        """
        _response = self._raw_client.resources_read_api_get_dataspace_info(
            dataspace_id, request_options=request_options
        )
        return _response.data

    def resources_read_api_lock_dataspace(
        self, dataspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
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
        bool
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.resources_read_api_lock_dataspace(
            dataspace_id="demo/Volve",
        )
        """
        _response = self._raw_client.resources_read_api_lock_dataspace(dataspace_id, request_options=request_options)
        return _response.data

    def resources_read_api_unlock_dataspace(
        self, dataspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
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
        bool
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.resources_read_api_unlock_dataspace(
            dataspace_id="demo/Volve",
        )
        """
        _response = self._raw_client.resources_read_api_unlock_dataspace(dataspace_id, request_options=request_options)
        return _response.data

    def resources_read_api_list_types(
        self,
        dataspace_id: str,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ResourcesReadApiListTypesResponseItem]:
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
        typing.List[ResourcesReadApiListTypesResponseItem]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.resources_read_api_list_types(
            dataspace_id="demo/Volve",
        )
        """
        _response = self._raw_client.resources_read_api_list_types(
            dataspace_id, skip=skip, top=top, request_options=request_options
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiListResourcesResponseItem]:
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
        typing.List[ResourcesReadApiListResourcesResponseItem]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.resources_read_api_list_resources(
            dataspace_id="demo/Volve",
        )
        """
        _response = self._raw_client.resources_read_api_list_resources(
            dataspace_id,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            data_object_types=data_object_types,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiListResourcesByTypesResponseItem]:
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
        typing.List[ResourcesReadApiListResourcesByTypesResponseItem]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.resources_read_api_list_resources_by_types(
            dataspace_id="demo/Volve",
            data_object_type="resqml20.obj_ContinuousProperty",
        )
        """
        _response = self._raw_client.resources_read_api_list_resources_by_types(
            dataspace_id,
            data_object_type,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[ObjectsReadApiGetDataObjectResponseItem]:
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
        typing.List[ObjectsReadApiGetDataObjectResponseItem]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.objects_read_api_get_data_object(
            dataspace_id="demo/Volve",
            data_object_type="resqml20.obj_ContinuousProperty",
            guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
        )
        """
        _response = self._raw_client.objects_read_api_get_data_object(
            dataspace_id,
            data_object_type,
            guid,
            version=version,
            format=format,
            array_metadata=array_metadata,
            array_values=array_values,
            referenced_content=referenced_content,
            request_options=request_options,
        )
        return _response.data

    def data_array_read_api_get_object_arrays(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DataArrayReadApiGetObjectArraysResponseItem]:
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
        typing.List[DataArrayReadApiGetObjectArraysResponseItem]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.data_array_read_api_get_object_arrays(
            dataspace_id="demo/Volve",
            data_object_type="resqml20.obj_ContinuousProperty",
            guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
        )
        """
        _response = self._raw_client.data_array_read_api_get_object_arrays(
            dataspace_id, data_object_type, guid, version=version, request_options=request_options
        )
        return _response.data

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
    ) -> DataArrayReadApiGetArrayResponse:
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
        DataArrayReadApiGetArrayResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.data_array_read_api_get_array(
            dataspace_id="demo/Volve",
            data_object_type="eml20.obj_EpcExternalPartReference",
            guid="53395ada-6f93-4bac-b506-d45997ded2a2",
            path_in_resource="/RESQML/a3f31b20-c93a-4682-8f6c-71be087202a4/points_patch0",
        )
        """
        _response = self._raw_client.data_array_read_api_get_array(
            dataspace_id,
            data_object_type,
            guid,
            path_in_resource,
            version=version,
            starts=starts,
            counts=counts,
            format=format,
            request_options=request_options,
        )
        return _response.data

    def data_array_read_api_get_array_meta_data(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        path_in_resource: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataArrayReadApiGetArrayMetaDataResponse:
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
        DataArrayReadApiGetArrayMetaDataResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.data_array_read_api_get_array_meta_data(
            dataspace_id="demo/Volve",
            data_object_type="eml20.obj_EpcExternalPartReference",
            guid="53395ada-6f93-4bac-b506-d45997ded2a2",
            path_in_resource="/RESQML/a3f31b20-c93a-4682-8f6c-71be087202a4/points_patch0",
        )
        """
        _response = self._raw_client.data_array_read_api_get_array_meta_data(
            dataspace_id, data_object_type, guid, path_in_resource, version=version, request_options=request_options
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiListSourcesResponseItem]:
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
        typing.List[ResourcesReadApiListSourcesResponseItem]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.resources_read_api_list_sources(
            dataspace_id="demo/Volve",
            data_object_type="resqml20.obj_ContinuousProperty",
            guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
            include_secondary_targets=False,
        )
        """
        _response = self._raw_client.resources_read_api_list_sources(
            dataspace_id,
            data_object_type,
            guid,
            version=version,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            data_object_types=data_object_types,
            depth=depth,
            include_secondary_targets=include_secondary_targets,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiListTargetsResponseItem]:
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
        typing.List[ResourcesReadApiListTargetsResponseItem]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )
        client.resources.resources_read_api_list_targets(
            dataspace_id="demo/Volve",
            data_object_type="resqml20.obj_ContinuousProperty",
            guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
            include_secondary_sources=False,
        )
        """
        _response = self._raw_client.resources_read_api_list_targets(
            dataspace_id,
            data_object_type,
            guid,
            version=version,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            data_object_types=data_object_types,
            depth=depth,
            include_secondary_sources=include_secondary_sources,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data


class AsyncResourcesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawResourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawResourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawResourcesClient
        """
        return self._raw_client

    async def resources_read_api_list_dataspaces(
        self,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        store_last_write_filter: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ResourcesReadApiListDataspacesResponseItem]:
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
        typing.List[ResourcesReadApiListDataspacesResponseItem]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.resources_read_api_list_dataspaces()


        asyncio.run(main())
        """
        _response = await self._raw_client.resources_read_api_list_dataspaces(
            skip=skip, top=top, store_last_write_filter=store_last_write_filter, request_options=request_options
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiGraphResourcesResponseItem]:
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
        typing.List[ResourcesReadApiGraphResourcesResponseItem]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.resources_read_api_graph_resources(
                dataspace_id="demo/Volve",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resources_read_api_graph_resources(
            dataspace_id,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            data_object_types=data_object_types,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiGraphSourcesResponseItem]:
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
        typing.List[ResourcesReadApiGraphSourcesResponseItem]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.resources_read_api_graph_sources(
                dataspace_id="demo/Volve",
                data_object_type="resqml20.obj_ContinuousProperty",
                guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
                include_secondary_targets=False,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resources_read_api_graph_sources(
            dataspace_id,
            data_object_type,
            guid,
            version=version,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            data_object_types=data_object_types,
            depth=depth,
            include_secondary_targets=include_secondary_targets,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiGraphTargetsResponseItem]:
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
        typing.List[ResourcesReadApiGraphTargetsResponseItem]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.resources_read_api_graph_targets(
                dataspace_id="demo/Volve",
                data_object_type="resqml20.obj_ContinuousProperty",
                guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
                include_secondary_sources=False,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resources_read_api_graph_targets(
            dataspace_id,
            data_object_type,
            guid,
            version=version,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            data_object_types=data_object_types,
            depth=depth,
            include_secondary_sources=include_secondary_sources,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data

    async def resources_read_api_get_dataspace_info(
        self, dataspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DataspaceDto:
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
        DataspaceDto
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.resources_read_api_get_dataspace_info(
                dataspace_id="demo/Volve",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resources_read_api_get_dataspace_info(
            dataspace_id, request_options=request_options
        )
        return _response.data

    async def resources_read_api_lock_dataspace(
        self, dataspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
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
        bool
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.resources_read_api_lock_dataspace(
                dataspace_id="demo/Volve",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resources_read_api_lock_dataspace(
            dataspace_id, request_options=request_options
        )
        return _response.data

    async def resources_read_api_unlock_dataspace(
        self, dataspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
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
        bool
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.resources_read_api_unlock_dataspace(
                dataspace_id="demo/Volve",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resources_read_api_unlock_dataspace(
            dataspace_id, request_options=request_options
        )
        return _response.data

    async def resources_read_api_list_types(
        self,
        dataspace_id: str,
        *,
        skip: typing.Optional[float] = None,
        top: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ResourcesReadApiListTypesResponseItem]:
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
        typing.List[ResourcesReadApiListTypesResponseItem]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.resources_read_api_list_types(
                dataspace_id="demo/Volve",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resources_read_api_list_types(
            dataspace_id, skip=skip, top=top, request_options=request_options
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiListResourcesResponseItem]:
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
        typing.List[ResourcesReadApiListResourcesResponseItem]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.resources_read_api_list_resources(
                dataspace_id="demo/Volve",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resources_read_api_list_resources(
            dataspace_id,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            data_object_types=data_object_types,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiListResourcesByTypesResponseItem]:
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
        typing.List[ResourcesReadApiListResourcesByTypesResponseItem]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.resources_read_api_list_resources_by_types(
                dataspace_id="demo/Volve",
                data_object_type="resqml20.obj_ContinuousProperty",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resources_read_api_list_resources_by_types(
            dataspace_id,
            data_object_type,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[ObjectsReadApiGetDataObjectResponseItem]:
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
        typing.List[ObjectsReadApiGetDataObjectResponseItem]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.objects_read_api_get_data_object(
                dataspace_id="demo/Volve",
                data_object_type="resqml20.obj_ContinuousProperty",
                guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.objects_read_api_get_data_object(
            dataspace_id,
            data_object_type,
            guid,
            version=version,
            format=format,
            array_metadata=array_metadata,
            array_values=array_values,
            referenced_content=referenced_content,
            request_options=request_options,
        )
        return _response.data

    async def data_array_read_api_get_object_arrays(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DataArrayReadApiGetObjectArraysResponseItem]:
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
        typing.List[DataArrayReadApiGetObjectArraysResponseItem]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.data_array_read_api_get_object_arrays(
                dataspace_id="demo/Volve",
                data_object_type="resqml20.obj_ContinuousProperty",
                guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.data_array_read_api_get_object_arrays(
            dataspace_id, data_object_type, guid, version=version, request_options=request_options
        )
        return _response.data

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
    ) -> DataArrayReadApiGetArrayResponse:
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
        DataArrayReadApiGetArrayResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.data_array_read_api_get_array(
                dataspace_id="demo/Volve",
                data_object_type="eml20.obj_EpcExternalPartReference",
                guid="53395ada-6f93-4bac-b506-d45997ded2a2",
                path_in_resource="/RESQML/a3f31b20-c93a-4682-8f6c-71be087202a4/points_patch0",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.data_array_read_api_get_array(
            dataspace_id,
            data_object_type,
            guid,
            path_in_resource,
            version=version,
            starts=starts,
            counts=counts,
            format=format,
            request_options=request_options,
        )
        return _response.data

    async def data_array_read_api_get_array_meta_data(
        self,
        dataspace_id: str,
        data_object_type: str,
        guid: str,
        path_in_resource: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataArrayReadApiGetArrayMetaDataResponse:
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
        DataArrayReadApiGetArrayMetaDataResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.data_array_read_api_get_array_meta_data(
                dataspace_id="demo/Volve",
                data_object_type="eml20.obj_EpcExternalPartReference",
                guid="53395ada-6f93-4bac-b506-d45997ded2a2",
                path_in_resource="/RESQML/a3f31b20-c93a-4682-8f6c-71be087202a4/points_patch0",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.data_array_read_api_get_array_meta_data(
            dataspace_id, data_object_type, guid, path_in_resource, version=version, request_options=request_options
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiListSourcesResponseItem]:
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
        typing.List[ResourcesReadApiListSourcesResponseItem]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.resources_read_api_list_sources(
                dataspace_id="demo/Volve",
                data_object_type="resqml20.obj_ContinuousProperty",
                guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
                include_secondary_targets=False,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resources_read_api_list_sources(
            dataspace_id,
            data_object_type,
            guid,
            version=version,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            data_object_types=data_object_types,
            depth=depth,
            include_secondary_targets=include_secondary_targets,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.List[ResourcesReadApiListTargetsResponseItem]:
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
        typing.List[ResourcesReadApiListTargetsResponseItem]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            data_partition_id="YOUR_DATA_PARTITION_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resources.resources_read_api_list_targets(
                dataspace_id="demo/Volve",
                data_object_type="resqml20.obj_ContinuousProperty",
                guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
                include_secondary_sources=False,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resources_read_api_list_targets(
            dataspace_id,
            data_object_type,
            guid,
            version=version,
            skip=skip,
            top=top,
            filter=filter,
            store_last_write_filter=store_last_write_filter,
            data_object_types=data_object_types,
            depth=depth,
            include_secondary_sources=include_secondary_sources,
            count_objects=count_objects,
            request_options=request_options,
        )
        return _response.data
