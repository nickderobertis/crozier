

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.id import Id
from ..types.id_read_only import IdReadOnly
from ..types.item_protocol import ItemProtocol
from ..types.item_type import ItemType
from ..types.response_default_resource import ResponseDefaultResource
from ..types.spot_set import SpotSet
from ..types.spot_set_create_operator import SpotSetCreateOperator
from ..types.spot_set_create_restrictions import SpotSetCreateRestrictions
from ..types.spot_set_create_type import SpotSetCreateType
from ..types.spot_set_create_value import SpotSetCreateValue
from ..types.technology import Technology
from ..types.time_created import TimeCreated
from ..types.time_updated import TimeUpdated
from .raw_client import AsyncRawSpotsetsClient, RawSpotsetsClient


OMIT = typing.cast(typing.Any, ...)


class SpotsetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSpotsetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSpotsetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSpotsetsClient
        """
        return self._raw_client

    def get_spotsets(self, *, request_options: typing.Optional[RequestOptions] = None) -> SpotSet:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpotSet
            A JSON object containing the spotset

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.spotsets.get_spotsets()
        """
        _response = self._raw_client.get_spotsets(request_options=request_options)
        return _response.data

    def create_spotset(
        self,
        *,
        area_code: typing.Optional[int] = OMIT,
        type: typing.Optional[SpotSetCreateType] = OMIT,
        length_bits: typing.Optional[int] = OMIT,
        code: typing.Optional[str] = OMIT,
        mask: typing.Optional[str] = OMIT,
        end: typing.Optional[str] = OMIT,
        start: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        operator: typing.Optional[SpotSetCreateOperator] = OMIT,
        value: typing.Optional[SpotSetCreateValue] = OMIT,
        itemlist_id: typing.Optional[Id] = OMIT,
        limit: typing.Optional[int] = OMIT,
        mutation: typing.Optional[str] = OMIT,
        restrictions: typing.Optional[SpotSetCreateRestrictions] = OMIT,
        sha1: typing.Optional[str] = OMIT,
        total: typing.Optional[int] = OMIT,
        item_protocol: typing.Optional[ItemProtocol] = OMIT,
        item_technology: typing.Optional[Technology] = OMIT,
        item_type: typing.Optional[ItemType] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        setid: typing.Optional[int] = OMIT,
        spot_id: typing.Optional[IdReadOnly] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        area_code : typing.Optional[int]
            Area Code

        type : typing.Optional[SpotSetCreateType]
            Spot set type `areacode`; Matches Item with the same Area Code as specified by this set

        length_bits : typing.Optional[int]
            The length of the item code in bits

        code : typing.Optional[str]
            Item code

        mask : typing.Optional[str]
            Mask which part of the code should match.

        end : typing.Optional[str]
            End of the code range

        start : typing.Optional[str]
            Start of the code range

        key : typing.Optional[str]
            Extended data property key

        operator : typing.Optional[SpotSetCreateOperator]
            Operator

        value : typing.Optional[SpotSetCreateValue]
            Extended data property value.

        itemlist_id : typing.Optional[Id]

        limit : typing.Optional[int]
            Number, list limit, default `1000` if not specified.

        mutation : typing.Optional[str]
            Last mutation that was synchronized to the device. This is used for internal synchronization between the device and the server.

        restrictions : typing.Optional[SpotSetCreateRestrictions]
            Restrict changes spot and brain.

        sha1 : typing.Optional[str]
            The sha1 checksum of the list. This will change when the list is mutated.

        total : typing.Optional[int]
            Total amount of items in this set

        item_protocol : typing.Optional[ItemProtocol]

        item_technology : typing.Optional[Technology]

        item_type : typing.Optional[ItemType]

        created_by : typing.Optional[str]
            Who was responsible for the creation of this spot list. Value determines who's allowed to manages this object.

        id : typing.Optional[IdReadOnly]

        setid : typing.Optional[int]
            Spot set unique identifier. Must be unique within a single device

        spot_id : typing.Optional[IdReadOnly]

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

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
        client.spotsets.create_spotset()
        """
        _response = self._raw_client.create_spotset(
            area_code=area_code,
            type=type,
            length_bits=length_bits,
            code=code,
            mask=mask,
            end=end,
            start=start,
            key=key,
            operator=operator,
            value=value,
            itemlist_id=itemlist_id,
            limit=limit,
            mutation=mutation,
            restrictions=restrictions,
            sha1=sha1,
            total=total,
            item_protocol=item_protocol,
            item_technology=item_technology,
            item_type=item_type,
            created_by=created_by,
            id=id,
            setid=setid,
            spot_id=spot_id,
            time_created=time_created,
            time_updated=time_updated,
            request_options=request_options,
        )
        return _response.data

    def get_spotset(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> SpotSet:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpotSet
            A JSON object containing the spotset

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.spotsets.get_spotset(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.get_spotset(id, request_options=request_options)
        return _response.data

    def update_existing_spotset(
        self, id: str, *, delete: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        delete : typing.Optional[bool]
            Request to delete a set. Remove request needs to be synchronized to the device, so it may take some time before the resource is being removed.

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
        client.spotsets.update_existing_spotset(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.update_existing_spotset(id, delete=delete, request_options=request_options)
        return _response.data


class AsyncSpotsetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSpotsetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSpotsetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSpotsetsClient
        """
        return self._raw_client

    async def get_spotsets(self, *, request_options: typing.Optional[RequestOptions] = None) -> SpotSet:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpotSet
            A JSON object containing the spotset

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.spotsets.get_spotsets()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_spotsets(request_options=request_options)
        return _response.data

    async def create_spotset(
        self,
        *,
        area_code: typing.Optional[int] = OMIT,
        type: typing.Optional[SpotSetCreateType] = OMIT,
        length_bits: typing.Optional[int] = OMIT,
        code: typing.Optional[str] = OMIT,
        mask: typing.Optional[str] = OMIT,
        end: typing.Optional[str] = OMIT,
        start: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        operator: typing.Optional[SpotSetCreateOperator] = OMIT,
        value: typing.Optional[SpotSetCreateValue] = OMIT,
        itemlist_id: typing.Optional[Id] = OMIT,
        limit: typing.Optional[int] = OMIT,
        mutation: typing.Optional[str] = OMIT,
        restrictions: typing.Optional[SpotSetCreateRestrictions] = OMIT,
        sha1: typing.Optional[str] = OMIT,
        total: typing.Optional[int] = OMIT,
        item_protocol: typing.Optional[ItemProtocol] = OMIT,
        item_technology: typing.Optional[Technology] = OMIT,
        item_type: typing.Optional[ItemType] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        setid: typing.Optional[int] = OMIT,
        spot_id: typing.Optional[IdReadOnly] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        area_code : typing.Optional[int]
            Area Code

        type : typing.Optional[SpotSetCreateType]
            Spot set type `areacode`; Matches Item with the same Area Code as specified by this set

        length_bits : typing.Optional[int]
            The length of the item code in bits

        code : typing.Optional[str]
            Item code

        mask : typing.Optional[str]
            Mask which part of the code should match.

        end : typing.Optional[str]
            End of the code range

        start : typing.Optional[str]
            Start of the code range

        key : typing.Optional[str]
            Extended data property key

        operator : typing.Optional[SpotSetCreateOperator]
            Operator

        value : typing.Optional[SpotSetCreateValue]
            Extended data property value.

        itemlist_id : typing.Optional[Id]

        limit : typing.Optional[int]
            Number, list limit, default `1000` if not specified.

        mutation : typing.Optional[str]
            Last mutation that was synchronized to the device. This is used for internal synchronization between the device and the server.

        restrictions : typing.Optional[SpotSetCreateRestrictions]
            Restrict changes spot and brain.

        sha1 : typing.Optional[str]
            The sha1 checksum of the list. This will change when the list is mutated.

        total : typing.Optional[int]
            Total amount of items in this set

        item_protocol : typing.Optional[ItemProtocol]

        item_technology : typing.Optional[Technology]

        item_type : typing.Optional[ItemType]

        created_by : typing.Optional[str]
            Who was responsible for the creation of this spot list. Value determines who's allowed to manages this object.

        id : typing.Optional[IdReadOnly]

        setid : typing.Optional[int]
            Spot set unique identifier. Must be unique within a single device

        spot_id : typing.Optional[IdReadOnly]

        time_created : typing.Optional[TimeCreated]

        time_updated : typing.Optional[TimeUpdated]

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
            await client.spotsets.create_spotset()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_spotset(
            area_code=area_code,
            type=type,
            length_bits=length_bits,
            code=code,
            mask=mask,
            end=end,
            start=start,
            key=key,
            operator=operator,
            value=value,
            itemlist_id=itemlist_id,
            limit=limit,
            mutation=mutation,
            restrictions=restrictions,
            sha1=sha1,
            total=total,
            item_protocol=item_protocol,
            item_technology=item_technology,
            item_type=item_type,
            created_by=created_by,
            id=id,
            setid=setid,
            spot_id=spot_id,
            time_created=time_created,
            time_updated=time_updated,
            request_options=request_options,
        )
        return _response.data

    async def get_spotset(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> SpotSet:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpotSet
            A JSON object containing the spotset

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.spotsets.get_spotset(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_spotset(id, request_options=request_options)
        return _response.data

    async def update_existing_spotset(
        self, id: str, *, delete: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        delete : typing.Optional[bool]
            Request to delete a set. Remove request needs to be synchronized to the device, so it may take some time before the resource is being removed.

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
            await client.spotsets.update_existing_spotset(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_existing_spotset(id, delete=delete, request_options=request_options)
        return _response.data
