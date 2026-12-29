

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.debug_options import DebugOptions
from ..types.index_item_options import IndexItemOptions
from ..types.item import Item
from ..types.list_items_response import ListItemsResponse
from ..types.operation import Operation
from ..types.poll_items_response import PollItemsResponse
from ..types.push_item import PushItem
from ..types.schema import Schema
from ..types.upload_item_ref import UploadItemRef
from .raw_client import AsyncRawIndexingClient, RawIndexingClient
from .types.cloudsearch_indexing_datasources_delete_schema_request_alt import (
    CloudsearchIndexingDatasourcesDeleteSchemaRequestAlt,
)
from .types.cloudsearch_indexing_datasources_delete_schema_request_xgafv import (
    CloudsearchIndexingDatasourcesDeleteSchemaRequestXgafv,
)
from .types.cloudsearch_indexing_datasources_get_schema_request_alt import (
    CloudsearchIndexingDatasourcesGetSchemaRequestAlt,
)
from .types.cloudsearch_indexing_datasources_get_schema_request_xgafv import (
    CloudsearchIndexingDatasourcesGetSchemaRequestXgafv,
)
from .types.cloudsearch_indexing_datasources_items_delete_queue_items_request_alt import (
    CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestAlt,
)
from .types.cloudsearch_indexing_datasources_items_delete_queue_items_request_xgafv import (
    CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestXgafv,
)
from .types.cloudsearch_indexing_datasources_items_delete_request_alt import (
    CloudsearchIndexingDatasourcesItemsDeleteRequestAlt,
)
from .types.cloudsearch_indexing_datasources_items_delete_request_mode import (
    CloudsearchIndexingDatasourcesItemsDeleteRequestMode,
)
from .types.cloudsearch_indexing_datasources_items_delete_request_xgafv import (
    CloudsearchIndexingDatasourcesItemsDeleteRequestXgafv,
)
from .types.cloudsearch_indexing_datasources_items_get_request_alt import (
    CloudsearchIndexingDatasourcesItemsGetRequestAlt,
)
from .types.cloudsearch_indexing_datasources_items_get_request_xgafv import (
    CloudsearchIndexingDatasourcesItemsGetRequestXgafv,
)
from .types.cloudsearch_indexing_datasources_items_index_request_alt import (
    CloudsearchIndexingDatasourcesItemsIndexRequestAlt,
)
from .types.cloudsearch_indexing_datasources_items_index_request_xgafv import (
    CloudsearchIndexingDatasourcesItemsIndexRequestXgafv,
)
from .types.cloudsearch_indexing_datasources_items_list_request_alt import (
    CloudsearchIndexingDatasourcesItemsListRequestAlt,
)
from .types.cloudsearch_indexing_datasources_items_list_request_xgafv import (
    CloudsearchIndexingDatasourcesItemsListRequestXgafv,
)
from .types.cloudsearch_indexing_datasources_items_poll_request_alt import (
    CloudsearchIndexingDatasourcesItemsPollRequestAlt,
)
from .types.cloudsearch_indexing_datasources_items_poll_request_xgafv import (
    CloudsearchIndexingDatasourcesItemsPollRequestXgafv,
)
from .types.cloudsearch_indexing_datasources_items_push_request_alt import (
    CloudsearchIndexingDatasourcesItemsPushRequestAlt,
)
from .types.cloudsearch_indexing_datasources_items_push_request_xgafv import (
    CloudsearchIndexingDatasourcesItemsPushRequestXgafv,
)
from .types.cloudsearch_indexing_datasources_items_unreserve_request_alt import (
    CloudsearchIndexingDatasourcesItemsUnreserveRequestAlt,
)
from .types.cloudsearch_indexing_datasources_items_unreserve_request_xgafv import (
    CloudsearchIndexingDatasourcesItemsUnreserveRequestXgafv,
)
from .types.cloudsearch_indexing_datasources_items_upload_request_alt import (
    CloudsearchIndexingDatasourcesItemsUploadRequestAlt,
)
from .types.cloudsearch_indexing_datasources_items_upload_request_xgafv import (
    CloudsearchIndexingDatasourcesItemsUploadRequestXgafv,
)
from .types.cloudsearch_indexing_datasources_update_schema_request_alt import (
    CloudsearchIndexingDatasourcesUpdateSchemaRequestAlt,
)
from .types.cloudsearch_indexing_datasources_update_schema_request_xgafv import (
    CloudsearchIndexingDatasourcesUpdateSchemaRequestXgafv,
)
from .types.index_item_request_mode import IndexItemRequestMode
from .types.poll_items_request_status_codes_item import PollItemsRequestStatusCodesItem


OMIT = typing.cast(typing.Any, ...)


class IndexingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawIndexingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawIndexingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawIndexingClient
        """
        return self._raw_client

    def cloudsearch_indexing_datasources_items_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Item:
        """
        Gets Item resource by item name. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the item to get info. Format: datasources/{source_id}/items/{item_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsGetRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Item
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.indexing.cloudsearch_indexing_datasources_items_get(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_indexing_datasources_items_get(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options_enable_debugging=debug_options_enable_debugging,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_indexing_datasources_items_delete(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        mode: typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestMode] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Deletes Item resource for the specified resource name. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            Required. The name of the item to delete. Format: datasources/{source_id}/items/{item_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        mode : typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestMode]
            Required. The RequestMode for this request.

        version : typing.Optional[str]
            Required. The incremented version of the item to delete from the index. The indexing system stores the version from the datasource as a byte string and compares the Item version in the index to the version of the queued Item using lexical ordering. Cloud Search Indexing won't delete any queued item with a version value that is less than or equal to the version of the currently indexed item. The maximum length for this field is 1024 bytes. For information on how item version affects the deletion process, refer to [Handle revisions after manual deletes](https://developers.google.com/cloud-search/docs/guides/operations).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.indexing.cloudsearch_indexing_datasources_items_delete(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_indexing_datasources_items_delete(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options_enable_debugging=debug_options_enable_debugging,
            mode=mode,
            version=version,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_indexing_datasources_items_list(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        brief: typing.Optional[bool] = None,
        connector_name: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListItemsResponse:
        """
        Lists all or a subset of Item resources. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the Data Source to list Items. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        brief : typing.Optional[bool]
            When set to true, the indexing system only populates the following fields: name, version, queue. metadata.hash, metadata.title, metadata.sourceRepositoryURL, metadata.objectType, metadata.createTime, metadata.updateTime, metadata.contentLanguage, metadata.mimeType, structured_data.hash, content.hash, itemType, itemStatus.code, itemStatus.processingError.code, itemStatus.repositoryError.type, If this value is false, then all the fields are populated in Item.

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        page_size : typing.Optional[int]
            Maximum number of items to fetch in a request. The max value is 1000 when brief is true. The max value is 10 if brief is false. The default value is 10

        page_token : typing.Optional[str]
            The next_page_token value returned from a previous List request, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListItemsResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.indexing.cloudsearch_indexing_datasources_items_list(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_indexing_datasources_items_list(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            brief=brief,
            connector_name=connector_name,
            debug_options_enable_debugging=debug_options_enable_debugging,
            page_size=page_size,
            page_token=page_token,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_indexing_datasources_items_delete_queue_items(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = OMIT,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        queue: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Deletes all items in a queue. This method is useful for deleting stale items. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the Data Source to delete items in a queue. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        queue : typing.Optional[str]
            The name of a queue to delete items from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.indexing.cloudsearch_indexing_datasources_items_delete_queue_items(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_indexing_datasources_items_delete_queue_items(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options=debug_options,
            queue=queue,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_indexing_datasources_items_poll(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsPollRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsPollRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = OMIT,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        limit: typing.Optional[int] = OMIT,
        queue: typing.Optional[str] = OMIT,
        status_codes: typing.Optional[typing.Sequence[PollItemsRequestStatusCodesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PollItemsResponse:
        """
        Polls for unreserved items from the indexing queue and marks a set as reserved, starting with items that have the oldest timestamp from the highest priority ItemStatus. The priority order is as follows: ERROR MODIFIED NEW_ITEM ACCEPTED Reserving items ensures that polling from other threads cannot create overlapping sets. After handling the reserved items, the client should put items back into the unreserved state, either by calling index, or by calling push with the type REQUEUE. Items automatically become available (unreserved) after 4 hours even if no update or push method is called. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the Data Source to poll items. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsPollRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsPollRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        limit : typing.Optional[int]
            Maximum number of items to return. The maximum value is 100 and the default value is 20.

        queue : typing.Optional[str]
            Queue name to fetch items from. If unspecified, PollItems will fetch from 'default' queue. The maximum length is 100 characters.

        status_codes : typing.Optional[typing.Sequence[PollItemsRequestStatusCodesItem]]
            Limit the items polled to the ones with these statuses.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PollItemsResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.indexing.cloudsearch_indexing_datasources_items_poll(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_indexing_datasources_items_poll(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options=debug_options,
            limit=limit,
            queue=queue,
            status_codes=status_codes,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_indexing_datasources_items_unreserve(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsUnreserveRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsUnreserveRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = OMIT,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        queue: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Unreserves all items from a queue, making them all eligible to be polled. This method is useful for resetting the indexing queue after a connector has been restarted. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the Data Source to unreserve all items. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsUnreserveRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsUnreserveRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        queue : typing.Optional[str]
            The name of a queue to unreserve items from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.indexing.cloudsearch_indexing_datasources_items_unreserve(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_indexing_datasources_items_unreserve(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options=debug_options,
            queue=queue,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_indexing_datasources_get_schema(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesGetSchemaRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesGetSchemaRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Schema:
        """
        Gets the schema of a data source. **Note:** This API requires an admin or service account to execute.

        Parameters
        ----------
        name : str
            The name of the data source to get Schema. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesGetSchemaRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesGetSchemaRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Schema
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.indexing.cloudsearch_indexing_datasources_get_schema(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_indexing_datasources_get_schema(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options_enable_debugging=debug_options_enable_debugging,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_indexing_datasources_update_schema(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesUpdateSchemaRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesUpdateSchemaRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        schema: typing.Optional[Schema] = OMIT,
        validate_only: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Updates the schema of a data source. This method does not perform incremental updates to the schema. Instead, this method updates the schema by overwriting the entire schema. **Note:** This API requires an admin or service account to execute.

        Parameters
        ----------
        name : str
            The name of the data source to update Schema. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesUpdateSchemaRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesUpdateSchemaRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        schema : typing.Optional[Schema]
            The new schema for the source.

        validate_only : typing.Optional[bool]
            If true, the schema will be checked for validity, but will not be registered with the data source, even if valid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.indexing.cloudsearch_indexing_datasources_update_schema(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_indexing_datasources_update_schema(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options=debug_options,
            schema=schema,
            validate_only=validate_only,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_indexing_datasources_delete_schema(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesDeleteSchemaRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesDeleteSchemaRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Deletes the schema of a data source. **Note:** This API requires an admin or service account to execute.

        Parameters
        ----------
        name : str
            The name of the data source to delete Schema. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesDeleteSchemaRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesDeleteSchemaRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.indexing.cloudsearch_indexing_datasources_delete_schema(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_indexing_datasources_delete_schema(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options_enable_debugging=debug_options_enable_debugging,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_indexing_datasources_items_index(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsIndexRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsIndexRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = OMIT,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        index_item_options: typing.Optional[IndexItemOptions] = OMIT,
        item: typing.Optional[Item] = OMIT,
        mode: typing.Optional[IndexItemRequestMode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Updates Item ACL, metadata, and content. It will insert the Item if it does not exist. This method does not support partial updates. Fields with no provided values are cleared out in the Cloud Search index. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the Item. Format: datasources/{source_id}/items/{item_id} This is a required field. The maximum length is 1536 characters.

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsIndexRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsIndexRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        index_item_options : typing.Optional[IndexItemOptions]

        item : typing.Optional[Item]
            The name of the item. Format: datasources/{source_id}/items/{item_id}

        mode : typing.Optional[IndexItemRequestMode]
            Required. The RequestMode for this request.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.indexing.cloudsearch_indexing_datasources_items_index(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_indexing_datasources_items_index(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options=debug_options,
            index_item_options=index_item_options,
            item=item,
            mode=mode,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_indexing_datasources_items_push(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsPushRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsPushRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = OMIT,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        item: typing.Optional[PushItem] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Item:
        """
        Pushes an item onto a queue for later polling and updating. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the item to push into the indexing queue. Format: datasources/{source_id}/items/{ID} This is a required field. The maximum length is 1536 characters.

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsPushRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsPushRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        item : typing.Optional[PushItem]
            Item to push onto the queue.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Item
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.indexing.cloudsearch_indexing_datasources_items_push(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_indexing_datasources_items_push(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options=debug_options,
            item=item,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_indexing_datasources_items_upload(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsUploadRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsUploadRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = OMIT,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadItemRef:
        """
        Creates an upload session for uploading item content. For items smaller than 100 KB, it's easier to embed the content inline within an index request. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the Item to start a resumable upload. Format: datasources/{source_id}/items/{item_id}. The maximum length is 1536 bytes.

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsUploadRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsUploadRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadItemRef
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.indexing.cloudsearch_indexing_datasources_items_upload(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_indexing_datasources_items_upload(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options=debug_options,
            request_options=request_options,
        )
        return _response.data


class AsyncIndexingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawIndexingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawIndexingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawIndexingClient
        """
        return self._raw_client

    async def cloudsearch_indexing_datasources_items_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Item:
        """
        Gets Item resource by item name. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the item to get info. Format: datasources/{source_id}/items/{item_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsGetRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Item
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.indexing.cloudsearch_indexing_datasources_items_get(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_indexing_datasources_items_get(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options_enable_debugging=debug_options_enable_debugging,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_indexing_datasources_items_delete(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        mode: typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestMode] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Deletes Item resource for the specified resource name. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            Required. The name of the item to delete. Format: datasources/{source_id}/items/{item_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        mode : typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestMode]
            Required. The RequestMode for this request.

        version : typing.Optional[str]
            Required. The incremented version of the item to delete from the index. The indexing system stores the version from the datasource as a byte string and compares the Item version in the index to the version of the queued Item using lexical ordering. Cloud Search Indexing won't delete any queued item with a version value that is less than or equal to the version of the currently indexed item. The maximum length for this field is 1024 bytes. For information on how item version affects the deletion process, refer to [Handle revisions after manual deletes](https://developers.google.com/cloud-search/docs/guides/operations).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.indexing.cloudsearch_indexing_datasources_items_delete(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_indexing_datasources_items_delete(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options_enable_debugging=debug_options_enable_debugging,
            mode=mode,
            version=version,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_indexing_datasources_items_list(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        brief: typing.Optional[bool] = None,
        connector_name: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListItemsResponse:
        """
        Lists all or a subset of Item resources. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the Data Source to list Items. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        brief : typing.Optional[bool]
            When set to true, the indexing system only populates the following fields: name, version, queue. metadata.hash, metadata.title, metadata.sourceRepositoryURL, metadata.objectType, metadata.createTime, metadata.updateTime, metadata.contentLanguage, metadata.mimeType, structured_data.hash, content.hash, itemType, itemStatus.code, itemStatus.processingError.code, itemStatus.repositoryError.type, If this value is false, then all the fields are populated in Item.

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        page_size : typing.Optional[int]
            Maximum number of items to fetch in a request. The max value is 1000 when brief is true. The max value is 10 if brief is false. The default value is 10

        page_token : typing.Optional[str]
            The next_page_token value returned from a previous List request, if any.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListItemsResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.indexing.cloudsearch_indexing_datasources_items_list(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_indexing_datasources_items_list(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            brief=brief,
            connector_name=connector_name,
            debug_options_enable_debugging=debug_options_enable_debugging,
            page_size=page_size,
            page_token=page_token,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_indexing_datasources_items_delete_queue_items(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = OMIT,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        queue: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Deletes all items in a queue. This method is useful for deleting stale items. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the Data Source to delete items in a queue. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        queue : typing.Optional[str]
            The name of a queue to delete items from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.indexing.cloudsearch_indexing_datasources_items_delete_queue_items(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_indexing_datasources_items_delete_queue_items(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options=debug_options,
            queue=queue,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_indexing_datasources_items_poll(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsPollRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsPollRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = OMIT,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        limit: typing.Optional[int] = OMIT,
        queue: typing.Optional[str] = OMIT,
        status_codes: typing.Optional[typing.Sequence[PollItemsRequestStatusCodesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PollItemsResponse:
        """
        Polls for unreserved items from the indexing queue and marks a set as reserved, starting with items that have the oldest timestamp from the highest priority ItemStatus. The priority order is as follows: ERROR MODIFIED NEW_ITEM ACCEPTED Reserving items ensures that polling from other threads cannot create overlapping sets. After handling the reserved items, the client should put items back into the unreserved state, either by calling index, or by calling push with the type REQUEUE. Items automatically become available (unreserved) after 4 hours even if no update or push method is called. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the Data Source to poll items. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsPollRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsPollRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        limit : typing.Optional[int]
            Maximum number of items to return. The maximum value is 100 and the default value is 20.

        queue : typing.Optional[str]
            Queue name to fetch items from. If unspecified, PollItems will fetch from 'default' queue. The maximum length is 100 characters.

        status_codes : typing.Optional[typing.Sequence[PollItemsRequestStatusCodesItem]]
            Limit the items polled to the ones with these statuses.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PollItemsResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.indexing.cloudsearch_indexing_datasources_items_poll(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_indexing_datasources_items_poll(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options=debug_options,
            limit=limit,
            queue=queue,
            status_codes=status_codes,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_indexing_datasources_items_unreserve(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsUnreserveRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsUnreserveRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = OMIT,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        queue: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Unreserves all items from a queue, making them all eligible to be polled. This method is useful for resetting the indexing queue after a connector has been restarted. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the Data Source to unreserve all items. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsUnreserveRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsUnreserveRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        queue : typing.Optional[str]
            The name of a queue to unreserve items from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.indexing.cloudsearch_indexing_datasources_items_unreserve(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_indexing_datasources_items_unreserve(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options=debug_options,
            queue=queue,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_indexing_datasources_get_schema(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesGetSchemaRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesGetSchemaRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Schema:
        """
        Gets the schema of a data source. **Note:** This API requires an admin or service account to execute.

        Parameters
        ----------
        name : str
            The name of the data source to get Schema. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesGetSchemaRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesGetSchemaRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Schema
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.indexing.cloudsearch_indexing_datasources_get_schema(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_indexing_datasources_get_schema(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options_enable_debugging=debug_options_enable_debugging,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_indexing_datasources_update_schema(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesUpdateSchemaRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesUpdateSchemaRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        schema: typing.Optional[Schema] = OMIT,
        validate_only: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Updates the schema of a data source. This method does not perform incremental updates to the schema. Instead, this method updates the schema by overwriting the entire schema. **Note:** This API requires an admin or service account to execute.

        Parameters
        ----------
        name : str
            The name of the data source to update Schema. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesUpdateSchemaRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesUpdateSchemaRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        schema : typing.Optional[Schema]
            The new schema for the source.

        validate_only : typing.Optional[bool]
            If true, the schema will be checked for validity, but will not be registered with the data source, even if valid.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.indexing.cloudsearch_indexing_datasources_update_schema(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_indexing_datasources_update_schema(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options=debug_options,
            schema=schema,
            validate_only=validate_only,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_indexing_datasources_delete_schema(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesDeleteSchemaRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesDeleteSchemaRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Deletes the schema of a data source. **Note:** This API requires an admin or service account to execute.

        Parameters
        ----------
        name : str
            The name of the data source to delete Schema. Format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesDeleteSchemaRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesDeleteSchemaRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.indexing.cloudsearch_indexing_datasources_delete_schema(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_indexing_datasources_delete_schema(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options_enable_debugging=debug_options_enable_debugging,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_indexing_datasources_items_index(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsIndexRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsIndexRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = OMIT,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        index_item_options: typing.Optional[IndexItemOptions] = OMIT,
        item: typing.Optional[Item] = OMIT,
        mode: typing.Optional[IndexItemRequestMode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Operation:
        """
        Updates Item ACL, metadata, and content. It will insert the Item if it does not exist. This method does not support partial updates. Fields with no provided values are cleared out in the Cloud Search index. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the Item. Format: datasources/{source_id}/items/{item_id} This is a required field. The maximum length is 1536 characters.

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsIndexRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsIndexRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        index_item_options : typing.Optional[IndexItemOptions]

        item : typing.Optional[Item]
            The name of the item. Format: datasources/{source_id}/items/{item_id}

        mode : typing.Optional[IndexItemRequestMode]
            Required. The RequestMode for this request.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.indexing.cloudsearch_indexing_datasources_items_index(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_indexing_datasources_items_index(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options=debug_options,
            index_item_options=index_item_options,
            item=item,
            mode=mode,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_indexing_datasources_items_push(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsPushRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsPushRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = OMIT,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        item: typing.Optional[PushItem] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Item:
        """
        Pushes an item onto a queue for later polling and updating. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the item to push into the indexing queue. Format: datasources/{source_id}/items/{ID} This is a required field. The maximum length is 1536 characters.

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsPushRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsPushRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        item : typing.Optional[PushItem]
            Item to push onto the queue.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Item
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.indexing.cloudsearch_indexing_datasources_items_push(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_indexing_datasources_items_push(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options=debug_options,
            item=item,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_indexing_datasources_items_upload(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchIndexingDatasourcesItemsUploadRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchIndexingDatasourcesItemsUploadRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        connector_name: typing.Optional[str] = OMIT,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadItemRef:
        """
        Creates an upload session for uploading item content. For items smaller than 100 KB, it's easier to embed the content inline within an index request. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.

        Parameters
        ----------
        name : str
            The name of the Item to start a resumable upload. Format: datasources/{source_id}/items/{item_id}. The maximum length is 1536 bytes.

        xgafv : typing.Optional[CloudsearchIndexingDatasourcesItemsUploadRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchIndexingDatasourcesItemsUploadRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        connector_name : typing.Optional[str]
            The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadItemRef
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.indexing.cloudsearch_indexing_datasources_items_upload(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_indexing_datasources_items_upload(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            connector_name=connector_name,
            debug_options=debug_options,
            request_options=request_options,
        )
        return _response.data
