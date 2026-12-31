

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.code_hex import CodeHex
from ..types.config_request import ConfigRequest
from ..types.custom import Custom
from ..types.geo_coords_read_only import GeoCoordsReadOnly
from ..types.id_read_only import IdReadOnly
from ..types.item import Item
from ..types.item_protocol import ItemProtocol
from ..types.item_type import ItemType
from ..types.label import Label
from ..types.list_of_set_ids import ListOfSetIds
from ..types.location import Location
from ..types.location_request import LocationRequest
from ..types.metadata import Metadata
from ..types.move_count import MoveCount
from ..types.response_default_resource import ResponseDefaultResource
from ..types.technology import Technology
from ..types.time_created import TimeCreated
from ..types.time_moved import TimeMoved
from ..types.time_updated import TimeUpdated
from ..types.url import Url
from .raw_client import AsyncRawItemsClient, RawItemsClient
from .types.get_items_response import GetItemsResponse


OMIT = typing.cast(typing.Any, ...)


class ItemsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawItemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawItemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawItemsClient
        """
        return self._raw_client

    def get_items(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        after_code: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        before_code: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        from_code: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        until_code: typing.Optional[str] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        code_hex: typing.Optional[CodeHex] = None,
        is_present: typing.Optional[bool] = None,
        label: typing.Optional[Label] = None,
        location: typing.Optional[IdReadOnly] = None,
        metadata: typing.Optional[str] = None,
        move_count: typing.Optional[MoveCount] = None,
        protocol: typing.Optional[ItemProtocol] = None,
        sets: typing.Optional[IdReadOnly] = None,
        technology: typing.Optional[Technology] = None,
        text: typing.Optional[str] = None,
        time_last_present: typing.Optional[str] = None,
        time_moved: typing.Optional[TimeMoved] = None,
        type: typing.Optional[ItemType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetItemsResponse:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        after_code : typing.Optional[str]
            Limits directly on `code_hex`. Marks the start of a range, optionally use `before_code` to set the end. Result output excludes the given `code_hex` value.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before_code : typing.Optional[str]
            Limits directly on `code_hex`. Marks the end of a range, optionally use `after_code` to set the start. Result output excludes the given `code_hex` value.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        from_code : typing.Optional[str]
            Limits on `code_hex`. Marks the start of a range, optionally use `until_code` to set the end. Result output includes the given `code_hex` value.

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

        until_code : typing.Optional[str]
            Limits on `code_hex`. Marks the end of a range, optionally use `from_code` to set the start. Result output includes the given `code_hex` value.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        code_hex : typing.Optional[CodeHex]
            Filter based on the hexadecimal string representation of the item. Supports wildcards: `*`.

        is_present : typing.Optional[bool]
            Only show items which are present of not.

        label : typing.Optional[Label]
            Filter based on the label value. Supports wildcards: `*`

        location : typing.Optional[IdReadOnly]
            Filter based on the location

        metadata : typing.Optional[str]
            Filter based on metadata. Does a partial match on any value in the metadata object. It is also possible to do an exact/wildcard match on specific properties, e.g. `metadata.foo=bar`

        move_count : typing.Optional[MoveCount]
            Filter based on move count

        protocol : typing.Optional[ItemProtocol]
            Filter based on the detected protocol of an item.

        sets : typing.Optional[IdReadOnly]
            Filter based on the set the resource is in.

        technology : typing.Optional[Technology]
            Filter based on the detected technology of an item.

        text : typing.Optional[str]
            Filter based on a full text search. Searched properties depend on the resource type. Matches on any of the given words. Supports quote (exact words) and minus (exclude) operators.

        time_last_present : typing.Optional[str]
            Filter based on the time last present

        time_moved : typing.Optional[TimeMoved]
            Filter based on time last moved

        type : typing.Optional[ItemType]
            Filter based on the type of an item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetItemsResponse
            A JSON object containing a list of items

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.items.get_items(
            after_id="56a88364e783152127d15340",
            after_code="e20000000000000000000000",
            before_id="56a88364e783152127d15340",
            before_code="e20000000000000000001fff",
            from_id="56a88364e783152127d15340",
            from_code="e20000000000000000000000",
            populate="location,item",
            select="type,location.label",
            sort="-move_count,technology",
            until_id="56a88364e783152127d15340",
            until_code="e20000000000000000001ffff",
            id="5b7d6cbd7503c445552a1664",
            code_hex="deadbeef",
            label="Foo Bar",
            location="5b7d6cbd7503c445552a1664",
            move_count=4523,
            sets="5b7d6cbd7503c445552a1664",
            text="penguin",
        )
        """
        _response = self._raw_client.get_items(
            after=after,
            after_id=after_id,
            after_code=after_code,
            before=before,
            before_id=before_id,
            before_code=before_code,
            from_=from_,
            from_id=from_id,
            from_code=from_code,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            until_code=until_code,
            id=id,
            time_created=time_created,
            time_updated=time_updated,
            code_hex=code_hex,
            is_present=is_present,
            label=label,
            location=location,
            metadata=metadata,
            move_count=move_count,
            protocol=protocol,
            sets=sets,
            technology=technology,
            text=text,
            time_last_present=time_last_present,
            time_moved=time_moved,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def add_item(
        self,
        *,
        code_hex: typing.Optional[CodeHex] = OMIT,
        geo_coords: typing.Optional[GeoCoordsReadOnly] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        is_present: typing.Optional[bool] = OMIT,
        move_count: typing.Optional[MoveCount] = OMIT,
        protocol: typing.Optional[ItemProtocol] = OMIT,
        sets: typing.Optional[ListOfSetIds] = OMIT,
        technology: typing.Optional[Technology] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_last_present: typing.Optional[str] = OMIT,
        time_moved: typing.Optional[TimeMoved] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        type: typing.Optional[ItemType] = OMIT,
        url: typing.Optional[Url] = OMIT,
        location: typing.Optional[Location] = OMIT,
        location_id: typing.Optional[IdReadOnly] = OMIT,
        location_url: typing.Optional[Url] = OMIT,
        config_request: typing.Optional[ConfigRequest] = OMIT,
        custom: typing.Optional[Custom] = OMIT,
        label: typing.Optional[Label] = OMIT,
        location_request: typing.Optional[LocationRequest] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        code_hex : typing.Optional[CodeHex]

        geo_coords : typing.Optional[GeoCoordsReadOnly]

        id : typing.Optional[IdReadOnly]

        is_present : typing.Optional[bool]
            Is this item actively detected in one of the zones at this moment? True when it is, false if it's not.

        move_count : typing.Optional[MoveCount]

        protocol : typing.Optional[ItemProtocol]

        sets : typing.Optional[ListOfSetIds]

        technology : typing.Optional[Technology]

        time_created : typing.Optional[TimeCreated]

        time_last_present : typing.Optional[str]
            Last time the item was present.

        time_moved : typing.Optional[TimeMoved]

        time_updated : typing.Optional[TimeUpdated]

        type : typing.Optional[ItemType]

        url : typing.Optional[Url]

        location : typing.Optional[Location]
            Reference to the location resource where the item is located. Or, if the item is out of reach, the last known location. Only returned when populate is set to 'location'

        location_id : typing.Optional[IdReadOnly]

        location_url : typing.Optional[Url]

        config_request : typing.Optional[ConfigRequest]

        custom : typing.Optional[Custom]

        label : typing.Optional[Label]

        location_request : typing.Optional[LocationRequest]

        metadata : typing.Optional[Metadata]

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
        client.items.add_item()
        """
        _response = self._raw_client.add_item(
            code_hex=code_hex,
            geo_coords=geo_coords,
            id=id,
            is_present=is_present,
            move_count=move_count,
            protocol=protocol,
            sets=sets,
            technology=technology,
            time_created=time_created,
            time_last_present=time_last_present,
            time_moved=time_moved,
            time_updated=time_updated,
            type=type,
            url=url,
            location=location,
            location_id=location_id,
            location_url=location_url,
            config_request=config_request,
            custom=custom,
            label=label,
            location_request=location_request,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def get_item_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Item:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Item
            A JSON object containing the items

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.items.get_item_by_id(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.get_item_by_id(id, request_options=request_options)
        return _response.data

    def update_item(
        self,
        id: str,
        *,
        config_request: typing.Optional[ConfigRequest] = OMIT,
        custom: typing.Optional[Custom] = OMIT,
        label: typing.Optional[Label] = OMIT,
        location_request: typing.Optional[LocationRequest] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        config_request : typing.Optional[ConfigRequest]

        custom : typing.Optional[Custom]

        label : typing.Optional[Label]

        location_request : typing.Optional[LocationRequest]

        metadata : typing.Optional[Metadata]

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
        client.items.update_item(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.update_item(
            id,
            config_request=config_request,
            custom=custom,
            label=label,
            location_request=location_request,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def delete_item(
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
        client.items.delete_item(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.delete_item(id, request_options=request_options)
        return _response.data


class AsyncItemsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawItemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawItemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawItemsClient
        """
        return self._raw_client

    async def get_items(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        after_code: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        before_code: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        from_code: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        until_code: typing.Optional[str] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        code_hex: typing.Optional[CodeHex] = None,
        is_present: typing.Optional[bool] = None,
        label: typing.Optional[Label] = None,
        location: typing.Optional[IdReadOnly] = None,
        metadata: typing.Optional[str] = None,
        move_count: typing.Optional[MoveCount] = None,
        protocol: typing.Optional[ItemProtocol] = None,
        sets: typing.Optional[IdReadOnly] = None,
        technology: typing.Optional[Technology] = None,
        text: typing.Optional[str] = None,
        time_last_present: typing.Optional[str] = None,
        time_moved: typing.Optional[TimeMoved] = None,
        type: typing.Optional[ItemType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetItemsResponse:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        after_code : typing.Optional[str]
            Limits directly on `code_hex`. Marks the start of a range, optionally use `before_code` to set the end. Result output excludes the given `code_hex` value.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before_code : typing.Optional[str]
            Limits directly on `code_hex`. Marks the end of a range, optionally use `after_code` to set the start. Result output excludes the given `code_hex` value.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        from_code : typing.Optional[str]
            Limits on `code_hex`. Marks the start of a range, optionally use `until_code` to set the end. Result output includes the given `code_hex` value.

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

        until_code : typing.Optional[str]
            Limits on `code_hex`. Marks the end of a range, optionally use `from_code` to set the start. Result output includes the given `code_hex` value.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        code_hex : typing.Optional[CodeHex]
            Filter based on the hexadecimal string representation of the item. Supports wildcards: `*`.

        is_present : typing.Optional[bool]
            Only show items which are present of not.

        label : typing.Optional[Label]
            Filter based on the label value. Supports wildcards: `*`

        location : typing.Optional[IdReadOnly]
            Filter based on the location

        metadata : typing.Optional[str]
            Filter based on metadata. Does a partial match on any value in the metadata object. It is also possible to do an exact/wildcard match on specific properties, e.g. `metadata.foo=bar`

        move_count : typing.Optional[MoveCount]
            Filter based on move count

        protocol : typing.Optional[ItemProtocol]
            Filter based on the detected protocol of an item.

        sets : typing.Optional[IdReadOnly]
            Filter based on the set the resource is in.

        technology : typing.Optional[Technology]
            Filter based on the detected technology of an item.

        text : typing.Optional[str]
            Filter based on a full text search. Searched properties depend on the resource type. Matches on any of the given words. Supports quote (exact words) and minus (exclude) operators.

        time_last_present : typing.Optional[str]
            Filter based on the time last present

        time_moved : typing.Optional[TimeMoved]
            Filter based on time last moved

        type : typing.Optional[ItemType]
            Filter based on the type of an item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetItemsResponse
            A JSON object containing a list of items

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.items.get_items(
                after_id="56a88364e783152127d15340",
                after_code="e20000000000000000000000",
                before_id="56a88364e783152127d15340",
                before_code="e20000000000000000001fff",
                from_id="56a88364e783152127d15340",
                from_code="e20000000000000000000000",
                populate="location,item",
                select="type,location.label",
                sort="-move_count,technology",
                until_id="56a88364e783152127d15340",
                until_code="e20000000000000000001ffff",
                id="5b7d6cbd7503c445552a1664",
                code_hex="deadbeef",
                label="Foo Bar",
                location="5b7d6cbd7503c445552a1664",
                move_count=4523,
                sets="5b7d6cbd7503c445552a1664",
                text="penguin",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_items(
            after=after,
            after_id=after_id,
            after_code=after_code,
            before=before,
            before_id=before_id,
            before_code=before_code,
            from_=from_,
            from_id=from_id,
            from_code=from_code,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            until_code=until_code,
            id=id,
            time_created=time_created,
            time_updated=time_updated,
            code_hex=code_hex,
            is_present=is_present,
            label=label,
            location=location,
            metadata=metadata,
            move_count=move_count,
            protocol=protocol,
            sets=sets,
            technology=technology,
            text=text,
            time_last_present=time_last_present,
            time_moved=time_moved,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def add_item(
        self,
        *,
        code_hex: typing.Optional[CodeHex] = OMIT,
        geo_coords: typing.Optional[GeoCoordsReadOnly] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        is_present: typing.Optional[bool] = OMIT,
        move_count: typing.Optional[MoveCount] = OMIT,
        protocol: typing.Optional[ItemProtocol] = OMIT,
        sets: typing.Optional[ListOfSetIds] = OMIT,
        technology: typing.Optional[Technology] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_last_present: typing.Optional[str] = OMIT,
        time_moved: typing.Optional[TimeMoved] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        type: typing.Optional[ItemType] = OMIT,
        url: typing.Optional[Url] = OMIT,
        location: typing.Optional[Location] = OMIT,
        location_id: typing.Optional[IdReadOnly] = OMIT,
        location_url: typing.Optional[Url] = OMIT,
        config_request: typing.Optional[ConfigRequest] = OMIT,
        custom: typing.Optional[Custom] = OMIT,
        label: typing.Optional[Label] = OMIT,
        location_request: typing.Optional[LocationRequest] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        code_hex : typing.Optional[CodeHex]

        geo_coords : typing.Optional[GeoCoordsReadOnly]

        id : typing.Optional[IdReadOnly]

        is_present : typing.Optional[bool]
            Is this item actively detected in one of the zones at this moment? True when it is, false if it's not.

        move_count : typing.Optional[MoveCount]

        protocol : typing.Optional[ItemProtocol]

        sets : typing.Optional[ListOfSetIds]

        technology : typing.Optional[Technology]

        time_created : typing.Optional[TimeCreated]

        time_last_present : typing.Optional[str]
            Last time the item was present.

        time_moved : typing.Optional[TimeMoved]

        time_updated : typing.Optional[TimeUpdated]

        type : typing.Optional[ItemType]

        url : typing.Optional[Url]

        location : typing.Optional[Location]
            Reference to the location resource where the item is located. Or, if the item is out of reach, the last known location. Only returned when populate is set to 'location'

        location_id : typing.Optional[IdReadOnly]

        location_url : typing.Optional[Url]

        config_request : typing.Optional[ConfigRequest]

        custom : typing.Optional[Custom]

        label : typing.Optional[Label]

        location_request : typing.Optional[LocationRequest]

        metadata : typing.Optional[Metadata]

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
            await client.items.add_item()


        asyncio.run(main())
        """
        _response = await self._raw_client.add_item(
            code_hex=code_hex,
            geo_coords=geo_coords,
            id=id,
            is_present=is_present,
            move_count=move_count,
            protocol=protocol,
            sets=sets,
            technology=technology,
            time_created=time_created,
            time_last_present=time_last_present,
            time_moved=time_moved,
            time_updated=time_updated,
            type=type,
            url=url,
            location=location,
            location_id=location_id,
            location_url=location_url,
            config_request=config_request,
            custom=custom,
            label=label,
            location_request=location_request,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def get_item_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Item:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Item
            A JSON object containing the items

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.items.get_item_by_id(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_item_by_id(id, request_options=request_options)
        return _response.data

    async def update_item(
        self,
        id: str,
        *,
        config_request: typing.Optional[ConfigRequest] = OMIT,
        custom: typing.Optional[Custom] = OMIT,
        label: typing.Optional[Label] = OMIT,
        location_request: typing.Optional[LocationRequest] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        config_request : typing.Optional[ConfigRequest]

        custom : typing.Optional[Custom]

        label : typing.Optional[Label]

        location_request : typing.Optional[LocationRequest]

        metadata : typing.Optional[Metadata]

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
            await client.items.update_item(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_item(
            id,
            config_request=config_request,
            custom=custom,
            label=label,
            location_request=location_request,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def delete_item(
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
            await client.items.delete_item(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_item(id, request_options=request_options)
        return _response.data
