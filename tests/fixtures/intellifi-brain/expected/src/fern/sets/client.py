

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.custom import Custom
from ..types.id_read_only import IdReadOnly
from ..types.item_list import ItemList
from ..types.label import Label
from ..types.list_of_item_ids import ListOfItemIds
from ..types.metadata import Metadata
from ..types.response_default_resource import ResponseDefaultResource
from ..types.response_list_resource import ResponseListResource
from ..types.spot_list import SpotList
from ..types.time_created import TimeCreated
from ..types.time_updated import TimeUpdated
from ..types.url import Url
from .raw_client import AsyncRawSetsClient, RawSetsClient
from .types.get_item_lists_response import GetItemListsResponse
from .types.get_spot_lists_response import GetSpotListsResponse


OMIT = typing.cast(typing.Any, ...)


class SetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSetsClient
        """
        return self._raw_client

    def get_item_lists(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        label: typing.Optional[Label] = None,
        metadata: typing.Optional[str] = None,
        text: typing.Optional[str] = None,
        total: typing.Optional[int] = None,
        sha1: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetItemListsResponse:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        label : typing.Optional[Label]
            Filter based on the label value. Supports wildcards: `*`

        metadata : typing.Optional[str]
            Filter based on metadata. Does a partial match on any value in the metadata object. It is also possible to do an exact/wildcard match on specific properties, e.g. `metadata.foo=bar`

        text : typing.Optional[str]
            Filter based on a full text search. Searched properties depend on the resource type. Matches on any of the given words. Supports quote (exact words) and minus (exclude) operators.

        total : typing.Optional[int]
            Filter based on the total amount of items in the list

        sha1 : typing.Optional[str]
            The sha1 checksum of the list. This will change when the list is mutated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetItemListsResponse
            A JSON object containing a list of item lists

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.get_item_lists(
            after_id="56a88364e783152127d15340",
            before_id="56a88364e783152127d15340",
            from_id="56a88364e783152127d15340",
            populate="location,item",
            select="type,location.label",
            sort="-move_count,technology",
            until_id="56a88364e783152127d15340",
            id="5b7d6cbd7503c445552a1664",
            label="Foo Bar",
            text="penguin",
            sha1="92cfceb39d57d914ed8b14d0e37643de0797ae56",
        )
        """
        _response = self._raw_client.get_item_lists(
            after=after,
            after_id=after_id,
            before=before,
            before_id=before_id,
            from_=from_,
            from_id=from_id,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            id=id,
            time_created=time_created,
            time_updated=time_updated,
            label=label,
            metadata=metadata,
            text=text,
            total=total,
            sha1=sha1,
            request_options=request_options,
        )
        return _response.data

    def add_item_list(
        self,
        *,
        custom: typing.Optional[Custom] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        label: typing.Optional[Label] = OMIT,
        list_: typing.Optional[Url] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        sha1: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        total: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        custom : typing.Optional[Custom]

        id : typing.Optional[IdReadOnly]

        label : typing.Optional[Label]

        list_ : typing.Optional[Url]

        metadata : typing.Optional[Metadata]

        sha1 : typing.Optional[str]
            The sha1 checksum of the list. This will change when the list is mutated.

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        total : typing.Optional[int]
            Total amount of items in this set

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the newly added resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.add_item_list()
        """
        _response = self._raw_client.add_item_list(
            custom=custom,
            id=id,
            label=label,
            list_=list_,
            metadata=metadata,
            sha1=sha1,
            time_created=time_created,
            time_updated=time_updated,
            total=total,
            request_options=request_options,
        )
        return _response.data

    def get_item_list_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ItemList:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ItemList
            A JSON object containing the item list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.get_item_list_by_id(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.get_item_list_by_id(id, request_options=request_options)
        return _response.data

    def update_item_list(
        self,
        id_: str,
        *,
        custom: typing.Optional[Custom] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        label: typing.Optional[Label] = OMIT,
        list_: typing.Optional[Url] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        sha1: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        total: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id_ : str
            Unique identifier

        custom : typing.Optional[Custom]

        id : typing.Optional[IdReadOnly]

        label : typing.Optional[Label]

        list_ : typing.Optional[Url]

        metadata : typing.Optional[Metadata]

        sha1 : typing.Optional[str]
            The sha1 checksum of the list. This will change when the list is mutated.

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        total : typing.Optional[int]
            Total amount of items in this set

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the modified resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.update_item_list(
            id_="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.update_item_list(
            id_,
            custom=custom,
            id=id,
            label=label,
            list_=list_,
            metadata=metadata,
            sha1=sha1,
            time_created=time_created,
            time_updated=time_updated,
            total=total,
            request_options=request_options,
        )
        return _response.data

    def delete_item_set(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the deleted resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.delete_item_set(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.delete_item_set(id, request_options=request_options)
        return _response.data

    def get_item_list_ids_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListOfItemIds:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListOfItemIds
            An array object containing the item ids for this list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.get_item_list_ids_by_id(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.get_item_list_ids_by_id(id, request_options=request_options)
        return _response.data

    def add_item_ids_list(
        self, id: str, *, request: ListOfItemIds, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseListResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request : ListOfItemIds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseListResource
            A JSON object containing the status and the total amount of items in the newly added list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.add_item_ids_list(
            id="5b8d0b717503c445552a1865",
            request=["5b7d6cbd7503c445552a1664"],
        )
        """
        _response = self._raw_client.add_item_ids_list(id, request=request, request_options=request_options)
        return _response.data

    def delete_item_id_from_item_list(
        self, id: str, item_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseListResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        item_id : str
            Item ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseListResource
            A JSON object containing the status and the total amount of items in the list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.delete_item_id_from_item_list(
            id="5b8d0b717503c445552a1865",
            item_id="itemId",
        )
        """
        _response = self._raw_client.delete_item_id_from_item_list(id, item_id, request_options=request_options)
        return _response.data

    def get_spot_lists(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        label: typing.Optional[Label] = None,
        metadata: typing.Optional[str] = None,
        text: typing.Optional[str] = None,
        total: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSpotListsResponse:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        label : typing.Optional[Label]
            Filter based on the label value. Supports wildcards: `*`

        metadata : typing.Optional[str]
            Filter based on metadata. Does a partial match on any value in the metadata object. It is also possible to do an exact/wildcard match on specific properties, e.g. `metadata.foo=bar`

        text : typing.Optional[str]
            Filter based on a full text search. Searched properties depend on the resource type. Matches on any of the given words. Supports quote (exact words) and minus (exclude) operators.

        total : typing.Optional[int]
            Filter based on the total amount of spots in the list

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSpotListsResponse
            A JSON object containing a list of spot lists

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.get_spot_lists(
            after_id="56a88364e783152127d15340",
            before_id="56a88364e783152127d15340",
            from_id="56a88364e783152127d15340",
            populate="location,item",
            select="type,location.label",
            sort="-move_count,technology",
            until_id="56a88364e783152127d15340",
            id="5b7d6cbd7503c445552a1664",
            label="Foo Bar",
            text="penguin",
        )
        """
        _response = self._raw_client.get_spot_lists(
            after=after,
            after_id=after_id,
            before=before,
            before_id=before_id,
            from_=from_,
            from_id=from_id,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            id=id,
            time_created=time_created,
            time_updated=time_updated,
            label=label,
            metadata=metadata,
            text=text,
            total=total,
            request_options=request_options,
        )
        return _response.data

    def add_spot_list(
        self,
        *,
        custom: typing.Optional[Custom] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        label: typing.Optional[Label] = OMIT,
        list_: typing.Optional[Url] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        sha1: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        total: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        custom : typing.Optional[Custom]

        id : typing.Optional[IdReadOnly]

        label : typing.Optional[Label]

        list_ : typing.Optional[Url]

        metadata : typing.Optional[Metadata]

        sha1 : typing.Optional[str]
            The sha1 checksum of the list. This will change when the list is mutated.

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        total : typing.Optional[int]
            Total amount of items in this set

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the newly added resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.add_spot_list()
        """
        _response = self._raw_client.add_spot_list(
            custom=custom,
            id=id,
            label=label,
            list_=list_,
            metadata=metadata,
            sha1=sha1,
            time_created=time_created,
            time_updated=time_updated,
            total=total,
            request_options=request_options,
        )
        return _response.data

    def get_spot_list_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> SpotList:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpotList
            A JSON object containing the spot list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.get_spot_list_by_id(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.get_spot_list_by_id(id, request_options=request_options)
        return _response.data

    def update_spot_list(
        self,
        id_: str,
        *,
        custom: typing.Optional[Custom] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        label: typing.Optional[Label] = OMIT,
        list_: typing.Optional[Url] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        total: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id_ : str
            Unique identifier

        custom : typing.Optional[Custom]

        id : typing.Optional[IdReadOnly]

        label : typing.Optional[Label]

        list_ : typing.Optional[Url]

        metadata : typing.Optional[Metadata]

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        total : typing.Optional[int]
            Total amount of spots in this set

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the modified resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.update_spot_list(
            id_="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.update_spot_list(
            id_,
            custom=custom,
            id=id,
            label=label,
            list_=list_,
            metadata=metadata,
            time_created=time_created,
            time_updated=time_updated,
            total=total,
            request_options=request_options,
        )
        return _response.data

    def delete_spot_list(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the deleted resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.delete_spot_list(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.delete_spot_list(id, request_options=request_options)
        return _response.data

    def get_spot_list_ids_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListOfItemIds:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListOfItemIds
            An array object containing the item ids for this list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.get_spot_list_ids_by_id(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.get_spot_list_ids_by_id(id, request_options=request_options)
        return _response.data

    def add_item_ids_spot_list(
        self, id: str, *, request: ListOfItemIds, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseListResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request : ListOfItemIds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseListResource
            A JSON object containing the status and the total amount of items in the newly added list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.add_item_ids_spot_list(
            id="5b8d0b717503c445552a1865",
            request=["5b7d6cbd7503c445552a1664"],
        )
        """
        _response = self._raw_client.add_item_ids_spot_list(id, request=request, request_options=request_options)
        return _response.data

    def delete_item_id_from_spot_list(
        self, id: str, item_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseListResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        item_id : str
            Item ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseListResource
            A JSON object containing the status and the total amount of items in the list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.sets.delete_item_id_from_spot_list(
            id="5b8d0b717503c445552a1865",
            item_id="itemId",
        )
        """
        _response = self._raw_client.delete_item_id_from_spot_list(id, item_id, request_options=request_options)
        return _response.data


class AsyncSetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSetsClient
        """
        return self._raw_client

    async def get_item_lists(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        label: typing.Optional[Label] = None,
        metadata: typing.Optional[str] = None,
        text: typing.Optional[str] = None,
        total: typing.Optional[int] = None,
        sha1: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetItemListsResponse:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        label : typing.Optional[Label]
            Filter based on the label value. Supports wildcards: `*`

        metadata : typing.Optional[str]
            Filter based on metadata. Does a partial match on any value in the metadata object. It is also possible to do an exact/wildcard match on specific properties, e.g. `metadata.foo=bar`

        text : typing.Optional[str]
            Filter based on a full text search. Searched properties depend on the resource type. Matches on any of the given words. Supports quote (exact words) and minus (exclude) operators.

        total : typing.Optional[int]
            Filter based on the total amount of items in the list

        sha1 : typing.Optional[str]
            The sha1 checksum of the list. This will change when the list is mutated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetItemListsResponse
            A JSON object containing a list of item lists

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.get_item_lists(
                after_id="56a88364e783152127d15340",
                before_id="56a88364e783152127d15340",
                from_id="56a88364e783152127d15340",
                populate="location,item",
                select="type,location.label",
                sort="-move_count,technology",
                until_id="56a88364e783152127d15340",
                id="5b7d6cbd7503c445552a1664",
                label="Foo Bar",
                text="penguin",
                sha1="92cfceb39d57d914ed8b14d0e37643de0797ae56",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_item_lists(
            after=after,
            after_id=after_id,
            before=before,
            before_id=before_id,
            from_=from_,
            from_id=from_id,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            id=id,
            time_created=time_created,
            time_updated=time_updated,
            label=label,
            metadata=metadata,
            text=text,
            total=total,
            sha1=sha1,
            request_options=request_options,
        )
        return _response.data

    async def add_item_list(
        self,
        *,
        custom: typing.Optional[Custom] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        label: typing.Optional[Label] = OMIT,
        list_: typing.Optional[Url] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        sha1: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        total: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        custom : typing.Optional[Custom]

        id : typing.Optional[IdReadOnly]

        label : typing.Optional[Label]

        list_ : typing.Optional[Url]

        metadata : typing.Optional[Metadata]

        sha1 : typing.Optional[str]
            The sha1 checksum of the list. This will change when the list is mutated.

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        total : typing.Optional[int]
            Total amount of items in this set

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the newly added resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.add_item_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.add_item_list(
            custom=custom,
            id=id,
            label=label,
            list_=list_,
            metadata=metadata,
            sha1=sha1,
            time_created=time_created,
            time_updated=time_updated,
            total=total,
            request_options=request_options,
        )
        return _response.data

    async def get_item_list_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ItemList:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ItemList
            A JSON object containing the item list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.get_item_list_by_id(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_item_list_by_id(id, request_options=request_options)
        return _response.data

    async def update_item_list(
        self,
        id_: str,
        *,
        custom: typing.Optional[Custom] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        label: typing.Optional[Label] = OMIT,
        list_: typing.Optional[Url] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        sha1: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        total: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id_ : str
            Unique identifier

        custom : typing.Optional[Custom]

        id : typing.Optional[IdReadOnly]

        label : typing.Optional[Label]

        list_ : typing.Optional[Url]

        metadata : typing.Optional[Metadata]

        sha1 : typing.Optional[str]
            The sha1 checksum of the list. This will change when the list is mutated.

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        total : typing.Optional[int]
            Total amount of items in this set

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the modified resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.update_item_list(
                id_="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_item_list(
            id_,
            custom=custom,
            id=id,
            label=label,
            list_=list_,
            metadata=metadata,
            sha1=sha1,
            time_created=time_created,
            time_updated=time_updated,
            total=total,
            request_options=request_options,
        )
        return _response.data

    async def delete_item_set(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the deleted resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.delete_item_set(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_item_set(id, request_options=request_options)
        return _response.data

    async def get_item_list_ids_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListOfItemIds:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListOfItemIds
            An array object containing the item ids for this list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.get_item_list_ids_by_id(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_item_list_ids_by_id(id, request_options=request_options)
        return _response.data

    async def add_item_ids_list(
        self, id: str, *, request: ListOfItemIds, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseListResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request : ListOfItemIds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseListResource
            A JSON object containing the status and the total amount of items in the newly added list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.add_item_ids_list(
                id="5b8d0b717503c445552a1865",
                request=["5b7d6cbd7503c445552a1664"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_item_ids_list(id, request=request, request_options=request_options)
        return _response.data

    async def delete_item_id_from_item_list(
        self, id: str, item_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseListResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        item_id : str
            Item ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseListResource
            A JSON object containing the status and the total amount of items in the list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.delete_item_id_from_item_list(
                id="5b8d0b717503c445552a1865",
                item_id="itemId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_item_id_from_item_list(id, item_id, request_options=request_options)
        return _response.data

    async def get_spot_lists(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        label: typing.Optional[Label] = None,
        metadata: typing.Optional[str] = None,
        text: typing.Optional[str] = None,
        total: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSpotListsResponse:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        label : typing.Optional[Label]
            Filter based on the label value. Supports wildcards: `*`

        metadata : typing.Optional[str]
            Filter based on metadata. Does a partial match on any value in the metadata object. It is also possible to do an exact/wildcard match on specific properties, e.g. `metadata.foo=bar`

        text : typing.Optional[str]
            Filter based on a full text search. Searched properties depend on the resource type. Matches on any of the given words. Supports quote (exact words) and minus (exclude) operators.

        total : typing.Optional[int]
            Filter based on the total amount of spots in the list

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSpotListsResponse
            A JSON object containing a list of spot lists

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.get_spot_lists(
                after_id="56a88364e783152127d15340",
                before_id="56a88364e783152127d15340",
                from_id="56a88364e783152127d15340",
                populate="location,item",
                select="type,location.label",
                sort="-move_count,technology",
                until_id="56a88364e783152127d15340",
                id="5b7d6cbd7503c445552a1664",
                label="Foo Bar",
                text="penguin",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_spot_lists(
            after=after,
            after_id=after_id,
            before=before,
            before_id=before_id,
            from_=from_,
            from_id=from_id,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            id=id,
            time_created=time_created,
            time_updated=time_updated,
            label=label,
            metadata=metadata,
            text=text,
            total=total,
            request_options=request_options,
        )
        return _response.data

    async def add_spot_list(
        self,
        *,
        custom: typing.Optional[Custom] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        label: typing.Optional[Label] = OMIT,
        list_: typing.Optional[Url] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        sha1: typing.Optional[str] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        total: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        custom : typing.Optional[Custom]

        id : typing.Optional[IdReadOnly]

        label : typing.Optional[Label]

        list_ : typing.Optional[Url]

        metadata : typing.Optional[Metadata]

        sha1 : typing.Optional[str]
            The sha1 checksum of the list. This will change when the list is mutated.

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        total : typing.Optional[int]
            Total amount of items in this set

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the newly added resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.add_spot_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.add_spot_list(
            custom=custom,
            id=id,
            label=label,
            list_=list_,
            metadata=metadata,
            sha1=sha1,
            time_created=time_created,
            time_updated=time_updated,
            total=total,
            request_options=request_options,
        )
        return _response.data

    async def get_spot_list_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SpotList:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpotList
            A JSON object containing the spot list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.get_spot_list_by_id(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_spot_list_by_id(id, request_options=request_options)
        return _response.data

    async def update_spot_list(
        self,
        id_: str,
        *,
        custom: typing.Optional[Custom] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        label: typing.Optional[Label] = OMIT,
        list_: typing.Optional[Url] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        total: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id_ : str
            Unique identifier

        custom : typing.Optional[Custom]

        id : typing.Optional[IdReadOnly]

        label : typing.Optional[Label]

        list_ : typing.Optional[Url]

        metadata : typing.Optional[Metadata]

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

        total : typing.Optional[int]
            Total amount of spots in this set

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the modified resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.update_spot_list(
                id_="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_spot_list(
            id_,
            custom=custom,
            id=id,
            label=label,
            list_=list_,
            metadata=metadata,
            time_created=time_created,
            time_updated=time_updated,
            total=total,
            request_options=request_options,
        )
        return _response.data

    async def delete_spot_list(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the deleted resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.delete_spot_list(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_spot_list(id, request_options=request_options)
        return _response.data

    async def get_spot_list_ids_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListOfItemIds:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListOfItemIds
            An array object containing the item ids for this list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.get_spot_list_ids_by_id(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_spot_list_ids_by_id(id, request_options=request_options)
        return _response.data

    async def add_item_ids_spot_list(
        self, id: str, *, request: ListOfItemIds, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseListResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request : ListOfItemIds

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseListResource
            A JSON object containing the status and the total amount of items in the newly added list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.add_item_ids_spot_list(
                id="5b8d0b717503c445552a1865",
                request=["5b7d6cbd7503c445552a1664"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_item_ids_spot_list(id, request=request, request_options=request_options)
        return _response.data

    async def delete_item_id_from_spot_list(
        self, id: str, item_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseListResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        item_id : str
            Item ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseListResource
            A JSON object containing the status and the total amount of items in the list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sets.delete_item_id_from_spot_list(
                id="5b8d0b717503c445552a1865",
                item_id="itemId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_item_id_from_spot_list(id, item_id, request_options=request_options)
        return _response.data
