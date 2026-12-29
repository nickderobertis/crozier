

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.location import Location
from ..types.ref_device import RefDevice
from ..types.thing_response import ThingResponse
from .raw_client import AsyncRawThingsClient, RawThingsClient
from .types.get_things_id_request_distinct import GetThingsIdRequestDistinct
from .types.get_things_id_request_op import GetThingsIdRequestOp
from .types.get_things_id_request_options import GetThingsIdRequestOptions
from .types.get_things_id_request_timerel import GetThingsIdRequestTimerel
from .types.get_things_id_request_timeunit import GetThingsIdRequestTimeunit
from .types.get_things_request_op import GetThingsRequestOp
from .types.get_things_response import GetThingsResponse
from .types.get_things_values_request_distinct import GetThingsValuesRequestDistinct
from .types.get_things_values_request_op import GetThingsValuesRequestOp
from .types.get_things_values_request_options import GetThingsValuesRequestOptions
from .types.get_things_values_request_timerel import GetThingsValuesRequestTimerel
from .types.get_things_values_request_timeunit import GetThingsValuesRequestTimeunit
from .types.get_things_values_response import GetThingsValuesResponse


OMIT = typing.cast(typing.Any, ...)


class ThingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawThingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawThingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawThingsClient
        """
        return self._raw_client

    def query_things(
        self,
        *,
        id: typing.Optional[str] = None,
        type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        subtype: typing.Optional[str] = None,
        tags: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        refdevice: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        export: typing.Optional[bool] = None,
        op: typing.Optional[GetThingsRequestOp] = None,
        v_field: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetThingsResponse:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        type : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        subtype : typing.Optional[str]

        tags : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        refdevice : typing.Optional[str]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        export : typing.Optional[bool]

        op : typing.Optional[GetThingsRequestOp]
            Operator used for numeric field filters such as `v[level]=50`.

        v_field : typing.Optional[float]
            Numeric field filter. Replace `field` with the value field name to filter on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetThingsResponse
            Things returned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.things.query_things()
        """
        _response = self._raw_client.query_things(
            id=id,
            type=type,
            subtype=subtype,
            tags=tags,
            refdevice=refdevice,
            limit=limit,
            offset=offset,
            export=export,
            op=op,
            v_field=v_field,
            request_options=request_options,
        )
        return _response.data

    def create_thing_or_seed_things_from_file(
        self,
        *,
        id: str,
        type: str,
        location: Location,
        tenant: str,
        sub_type: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        alternative_name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        area: typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]] = OMIT,
        ref_devices: typing.Optional[typing.Sequence[RefDevice]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        observed_at: typing.Optional[dt.datetime] = OMIT,
        valid_urn: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str

        type : str

        location : Location

        tenant : str

        sub_type : typing.Optional[str]

        name : typing.Optional[str]

        alternative_name : typing.Optional[str]

        description : typing.Optional[str]

        area : typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]]

        ref_devices : typing.Optional[typing.Sequence[RefDevice]]

        tags : typing.Optional[typing.Sequence[str]]

        observed_at : typing.Optional[dt.datetime]

        valid_urn : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, Location

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.things.create_thing_or_seed_things_from_file(
            id="id",
            type="type",
            location=Location(
                latitude=1.1,
                longitude=1.1,
            ),
            tenant="tenant",
        )
        """
        _response = self._raw_client.create_thing_or_seed_things_from_file(
            id=id,
            type=type,
            location=location,
            tenant=tenant,
            sub_type=sub_type,
            name=name,
            alternative_name=alternative_name,
            description=description,
            area=area,
            ref_devices=ref_devices,
            tags=tags,
            observed_at=observed_at,
            valid_urn=valid_urn,
            request_options=request_options,
        )
        return _response.data

    def get_thing_by_id(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = None,
        urn: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        refdevice: typing.Optional[str] = None,
        n: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        timerel: typing.Optional[GetThingsIdRequestTimerel] = None,
        timeat: typing.Optional[dt.datetime] = None,
        endtimeat: typing.Optional[dt.datetime] = None,
        value: typing.Optional[float] = None,
        v: typing.Optional[float] = None,
        op: typing.Optional[GetThingsIdRequestOp] = None,
        vb: typing.Optional[bool] = None,
        timeunit: typing.Optional[GetThingsIdRequestTimeunit] = None,
        distinct: typing.Optional[GetThingsIdRequestDistinct] = None,
        latest: typing.Optional[bool] = None,
        options: typing.Optional[GetThingsIdRequestOptions] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThingResponse:
        """
        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[str]

        urn : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        refdevice : typing.Optional[str]

        n : typing.Optional[str]
            Value name filter.

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        timerel : typing.Optional[GetThingsIdRequestTimerel]

        timeat : typing.Optional[dt.datetime]

        endtimeat : typing.Optional[dt.datetime]

        value : typing.Optional[float]

        v : typing.Optional[float]
            Alias for `value`.

        op : typing.Optional[GetThingsIdRequestOp]

        vb : typing.Optional[bool]

        timeunit : typing.Optional[GetThingsIdRequestTimeunit]

        distinct : typing.Optional[GetThingsIdRequestDistinct]

        latest : typing.Optional[bool]

        options : typing.Optional[GetThingsIdRequestOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThingResponse
            Thing returned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.things.get_thing_by_id(
            id_path_param="id",
        )
        """
        _response = self._raw_client.get_thing_by_id(
            id_path_param,
            id=id,
            urn=urn,
            refdevice=refdevice,
            n=n,
            limit=limit,
            offset=offset,
            timerel=timerel,
            timeat=timeat,
            endtimeat=endtimeat,
            value=value,
            v=v,
            op=op,
            vb=vb,
            timeunit=timeunit,
            distinct=distinct,
            latest=latest,
            options=options,
            request_options=request_options,
        )
        return _response.data

    def update_thing(
        self,
        id_: str,
        *,
        id: str,
        type: str,
        location: Location,
        tenant: str,
        sub_type: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        alternative_name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        area: typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]] = OMIT,
        ref_devices: typing.Optional[typing.Sequence[RefDevice]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        observed_at: typing.Optional[dt.datetime] = OMIT,
        valid_urn: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : str

        id : str

        type : str

        location : Location

        tenant : str

        sub_type : typing.Optional[str]

        name : typing.Optional[str]

        alternative_name : typing.Optional[str]

        description : typing.Optional[str]

        area : typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]]

        ref_devices : typing.Optional[typing.Sequence[RefDevice]]

        tags : typing.Optional[typing.Sequence[str]]

        observed_at : typing.Optional[dt.datetime]

        valid_urn : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, Location

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.things.update_thing(
            id_="id",
            id="id",
            type="type",
            location=Location(
                latitude=1.1,
                longitude=1.1,
            ),
            tenant="tenant",
        )
        """
        _response = self._raw_client.update_thing(
            id_,
            id=id,
            type=type,
            location=location,
            tenant=tenant,
            sub_type=sub_type,
            name=name,
            alternative_name=alternative_name,
            description=description,
            area=area,
            ref_devices=ref_devices,
            tags=tags,
            observed_at=observed_at,
            valid_urn=valid_urn,
            request_options=request_options,
        )
        return _response.data

    def delete_thing(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.things.delete_thing(
            id="id",
        )
        """
        _response = self._raw_client.delete_thing(id, request_options=request_options)
        return _response.data

    def patch_thing(
        self, id: str, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.things.patch_thing(
            id="id",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.patch_thing(id, request=request, request_options=request_options)
        return _response.data

    def query_thing_values(
        self,
        *,
        id: typing.Optional[str] = None,
        thingid: typing.Optional[str] = None,
        urn: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        refdevice: typing.Optional[str] = None,
        n: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        timerel: typing.Optional[GetThingsValuesRequestTimerel] = None,
        timeat: typing.Optional[dt.datetime] = None,
        endtimeat: typing.Optional[dt.datetime] = None,
        value: typing.Optional[float] = None,
        v: typing.Optional[float] = None,
        op: typing.Optional[GetThingsValuesRequestOp] = None,
        vb: typing.Optional[bool] = None,
        timeunit: typing.Optional[GetThingsValuesRequestTimeunit] = None,
        distinct: typing.Optional[GetThingsValuesRequestDistinct] = None,
        latest: typing.Optional[bool] = None,
        options: typing.Optional[GetThingsValuesRequestOptions] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetThingsValuesResponse:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        thingid : typing.Optional[str]

        urn : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        refdevice : typing.Optional[str]

        n : typing.Optional[str]
            Value name filter.

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        timerel : typing.Optional[GetThingsValuesRequestTimerel]

        timeat : typing.Optional[dt.datetime]

        endtimeat : typing.Optional[dt.datetime]

        value : typing.Optional[float]

        v : typing.Optional[float]
            Alias for `value`.

        op : typing.Optional[GetThingsValuesRequestOp]

        vb : typing.Optional[bool]

        timeunit : typing.Optional[GetThingsValuesRequestTimeunit]

        distinct : typing.Optional[GetThingsValuesRequestDistinct]

        latest : typing.Optional[bool]
            Requires `thingid`; cannot be combined with `distinct` or `timeunit`.

        options : typing.Optional[GetThingsValuesRequestOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetThingsValuesResponse
            Values returned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.things.query_thing_values()
        """
        _response = self._raw_client.query_thing_values(
            id=id,
            thingid=thingid,
            urn=urn,
            refdevice=refdevice,
            n=n,
            limit=limit,
            offset=offset,
            timerel=timerel,
            timeat=timeat,
            endtimeat=endtimeat,
            value=value,
            v=v,
            op=op,
            vb=vb,
            timeunit=timeunit,
            distinct=distinct,
            latest=latest,
            options=options,
            request_options=request_options,
        )
        return _response.data


class AsyncThingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawThingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawThingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawThingsClient
        """
        return self._raw_client

    async def query_things(
        self,
        *,
        id: typing.Optional[str] = None,
        type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        subtype: typing.Optional[str] = None,
        tags: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        refdevice: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        export: typing.Optional[bool] = None,
        op: typing.Optional[GetThingsRequestOp] = None,
        v_field: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetThingsResponse:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        type : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        subtype : typing.Optional[str]

        tags : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        refdevice : typing.Optional[str]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        export : typing.Optional[bool]

        op : typing.Optional[GetThingsRequestOp]
            Operator used for numeric field filters such as `v[level]=50`.

        v_field : typing.Optional[float]
            Numeric field filter. Replace `field` with the value field name to filter on.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetThingsResponse
            Things returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.things.query_things()


        asyncio.run(main())
        """
        _response = await self._raw_client.query_things(
            id=id,
            type=type,
            subtype=subtype,
            tags=tags,
            refdevice=refdevice,
            limit=limit,
            offset=offset,
            export=export,
            op=op,
            v_field=v_field,
            request_options=request_options,
        )
        return _response.data

    async def create_thing_or_seed_things_from_file(
        self,
        *,
        id: str,
        type: str,
        location: Location,
        tenant: str,
        sub_type: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        alternative_name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        area: typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]] = OMIT,
        ref_devices: typing.Optional[typing.Sequence[RefDevice]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        observed_at: typing.Optional[dt.datetime] = OMIT,
        valid_urn: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str

        type : str

        location : Location

        tenant : str

        sub_type : typing.Optional[str]

        name : typing.Optional[str]

        alternative_name : typing.Optional[str]

        description : typing.Optional[str]

        area : typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]]

        ref_devices : typing.Optional[typing.Sequence[RefDevice]]

        tags : typing.Optional[typing.Sequence[str]]

        observed_at : typing.Optional[dt.datetime]

        valid_urn : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Location

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.things.create_thing_or_seed_things_from_file(
                id="id",
                type="type",
                location=Location(
                    latitude=1.1,
                    longitude=1.1,
                ),
                tenant="tenant",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_thing_or_seed_things_from_file(
            id=id,
            type=type,
            location=location,
            tenant=tenant,
            sub_type=sub_type,
            name=name,
            alternative_name=alternative_name,
            description=description,
            area=area,
            ref_devices=ref_devices,
            tags=tags,
            observed_at=observed_at,
            valid_urn=valid_urn,
            request_options=request_options,
        )
        return _response.data

    async def get_thing_by_id(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = None,
        urn: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        refdevice: typing.Optional[str] = None,
        n: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        timerel: typing.Optional[GetThingsIdRequestTimerel] = None,
        timeat: typing.Optional[dt.datetime] = None,
        endtimeat: typing.Optional[dt.datetime] = None,
        value: typing.Optional[float] = None,
        v: typing.Optional[float] = None,
        op: typing.Optional[GetThingsIdRequestOp] = None,
        vb: typing.Optional[bool] = None,
        timeunit: typing.Optional[GetThingsIdRequestTimeunit] = None,
        distinct: typing.Optional[GetThingsIdRequestDistinct] = None,
        latest: typing.Optional[bool] = None,
        options: typing.Optional[GetThingsIdRequestOptions] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThingResponse:
        """
        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[str]

        urn : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        refdevice : typing.Optional[str]

        n : typing.Optional[str]
            Value name filter.

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        timerel : typing.Optional[GetThingsIdRequestTimerel]

        timeat : typing.Optional[dt.datetime]

        endtimeat : typing.Optional[dt.datetime]

        value : typing.Optional[float]

        v : typing.Optional[float]
            Alias for `value`.

        op : typing.Optional[GetThingsIdRequestOp]

        vb : typing.Optional[bool]

        timeunit : typing.Optional[GetThingsIdRequestTimeunit]

        distinct : typing.Optional[GetThingsIdRequestDistinct]

        latest : typing.Optional[bool]

        options : typing.Optional[GetThingsIdRequestOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThingResponse
            Thing returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.things.get_thing_by_id(
                id_path_param="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_thing_by_id(
            id_path_param,
            id=id,
            urn=urn,
            refdevice=refdevice,
            n=n,
            limit=limit,
            offset=offset,
            timerel=timerel,
            timeat=timeat,
            endtimeat=endtimeat,
            value=value,
            v=v,
            op=op,
            vb=vb,
            timeunit=timeunit,
            distinct=distinct,
            latest=latest,
            options=options,
            request_options=request_options,
        )
        return _response.data

    async def update_thing(
        self,
        id_: str,
        *,
        id: str,
        type: str,
        location: Location,
        tenant: str,
        sub_type: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        alternative_name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        area: typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]] = OMIT,
        ref_devices: typing.Optional[typing.Sequence[RefDevice]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        observed_at: typing.Optional[dt.datetime] = OMIT,
        valid_urn: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : str

        id : str

        type : str

        location : Location

        tenant : str

        sub_type : typing.Optional[str]

        name : typing.Optional[str]

        alternative_name : typing.Optional[str]

        description : typing.Optional[str]

        area : typing.Optional[typing.Sequence[typing.Sequence[typing.Sequence[float]]]]

        ref_devices : typing.Optional[typing.Sequence[RefDevice]]

        tags : typing.Optional[typing.Sequence[str]]

        observed_at : typing.Optional[dt.datetime]

        valid_urn : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Location

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.things.update_thing(
                id_="id",
                id="id",
                type="type",
                location=Location(
                    latitude=1.1,
                    longitude=1.1,
                ),
                tenant="tenant",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_thing(
            id_,
            id=id,
            type=type,
            location=location,
            tenant=tenant,
            sub_type=sub_type,
            name=name,
            alternative_name=alternative_name,
            description=description,
            area=area,
            ref_devices=ref_devices,
            tags=tags,
            observed_at=observed_at,
            valid_urn=valid_urn,
            request_options=request_options,
        )
        return _response.data

    async def delete_thing(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.things.delete_thing(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_thing(id, request_options=request_options)
        return _response.data

    async def patch_thing(
        self, id: str, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.things.patch_thing(
                id="id",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_thing(id, request=request, request_options=request_options)
        return _response.data

    async def query_thing_values(
        self,
        *,
        id: typing.Optional[str] = None,
        thingid: typing.Optional[str] = None,
        urn: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        refdevice: typing.Optional[str] = None,
        n: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        timerel: typing.Optional[GetThingsValuesRequestTimerel] = None,
        timeat: typing.Optional[dt.datetime] = None,
        endtimeat: typing.Optional[dt.datetime] = None,
        value: typing.Optional[float] = None,
        v: typing.Optional[float] = None,
        op: typing.Optional[GetThingsValuesRequestOp] = None,
        vb: typing.Optional[bool] = None,
        timeunit: typing.Optional[GetThingsValuesRequestTimeunit] = None,
        distinct: typing.Optional[GetThingsValuesRequestDistinct] = None,
        latest: typing.Optional[bool] = None,
        options: typing.Optional[GetThingsValuesRequestOptions] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetThingsValuesResponse:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        thingid : typing.Optional[str]

        urn : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        refdevice : typing.Optional[str]

        n : typing.Optional[str]
            Value name filter.

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        timerel : typing.Optional[GetThingsValuesRequestTimerel]

        timeat : typing.Optional[dt.datetime]

        endtimeat : typing.Optional[dt.datetime]

        value : typing.Optional[float]

        v : typing.Optional[float]
            Alias for `value`.

        op : typing.Optional[GetThingsValuesRequestOp]

        vb : typing.Optional[bool]

        timeunit : typing.Optional[GetThingsValuesRequestTimeunit]

        distinct : typing.Optional[GetThingsValuesRequestDistinct]

        latest : typing.Optional[bool]
            Requires `thingid`; cannot be combined with `distinct` or `timeunit`.

        options : typing.Optional[GetThingsValuesRequestOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetThingsValuesResponse
            Values returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.things.query_thing_values()


        asyncio.run(main())
        """
        _response = await self._raw_client.query_thing_values(
            id=id,
            thingid=thingid,
            urn=urn,
            refdevice=refdevice,
            n=n,
            limit=limit,
            offset=offset,
            timerel=timerel,
            timeat=timeat,
            endtimeat=endtimeat,
            value=value,
            v=v,
            op=op,
            vb=vb,
            timeunit=timeunit,
            distinct=distinct,
            latest=latest,
            options=options,
            request_options=request_options,
        )
        return _response.data
