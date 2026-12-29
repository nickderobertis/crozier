

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bandwidth_schedule import BandwidthSchedule
from ..types.bandwidth_schedule_properties import BandwidthScheduleProperties
from ..types.bandwidth_schedules_list import BandwidthSchedulesList
from .raw_client import AsyncRawBandwidthschedulesClient, RawBandwidthschedulesClient


OMIT = typing.cast(typing.Any, ...)


class BandwidthschedulesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBandwidthschedulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBandwidthschedulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBandwidthschedulesClient
        """
        return self._raw_client

    def listbydataboxedgedevice(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BandwidthSchedulesList:
        """
        Gets all the bandwidth schedules for a data box edge/gateway device.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BandwidthSchedulesList
            The collection of bandwidth schedules.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bandwidthschedules.listbydataboxedgedevice(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
        )
        """
        _response = self._raw_client.listbydataboxedgedevice(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    def get(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BandwidthSchedule:
        """
        Gets the properties of the specified bandwidth schedule.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The bandwidth schedule name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BandwidthSchedule
            The bandwidth schedule.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bandwidthschedules.get(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            name="bandwidth-1",
            api_version="api-version",
        )
        """
        _response = self._raw_client.get(
            subscription_id,
            resource_group_name,
            device_name,
            name,
            api_version=api_version,
            request_options=request_options,
        )
        return _response.data

    def createorupdate(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name_: str,
        *,
        api_version: str,
        properties: BandwidthScheduleProperties,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BandwidthSchedule:
        """
        Creates or updates a bandwidth schedule.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name_ : str
            The bandwidth schedule name which needs to be added/updated.

        api_version : str
            The API version.

        properties : BandwidthScheduleProperties

        id : typing.Optional[str]
            The path ID that uniquely identifies the object.

        name : typing.Optional[str]
            The object name.

        type : typing.Optional[str]
            The hierarchical type of the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BandwidthSchedule
            Successfully created or updated the bandwidth schedule.

        Examples
        --------
        from fern import (
            BandwidthScheduleProperties,
            BandwidthSchedulePropertiesDaysItem,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bandwidthschedules.createorupdate(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            name_="bandwidth-1",
            api_version="api-version",
            properties=BandwidthScheduleProperties(
                days=[BandwidthSchedulePropertiesDaysItem.SUNDAY],
                rate_in_mbps=1,
                start="start",
                stop="stop",
            ),
        )
        """
        _response = self._raw_client.createorupdate(
            subscription_id,
            resource_group_name,
            device_name,
            name_,
            api_version=api_version,
            properties=properties,
            id=id,
            name=name,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def delete(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes the specified bandwidth schedule.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The bandwidth schedule name.

        api_version : str
            The API version.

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
        client.bandwidthschedules.delete(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            name="bandwidth-1",
            api_version="api-version",
        )
        """
        _response = self._raw_client.delete(
            subscription_id,
            resource_group_name,
            device_name,
            name,
            api_version=api_version,
            request_options=request_options,
        )
        return _response.data


class AsyncBandwidthschedulesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBandwidthschedulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBandwidthschedulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBandwidthschedulesClient
        """
        return self._raw_client

    async def listbydataboxedgedevice(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BandwidthSchedulesList:
        """
        Gets all the bandwidth schedules for a data box edge/gateway device.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BandwidthSchedulesList
            The collection of bandwidth schedules.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bandwidthschedules.listbydataboxedgedevice(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.listbydataboxedgedevice(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    async def get(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BandwidthSchedule:
        """
        Gets the properties of the specified bandwidth schedule.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The bandwidth schedule name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BandwidthSchedule
            The bandwidth schedule.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bandwidthschedules.get(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                name="bandwidth-1",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(
            subscription_id,
            resource_group_name,
            device_name,
            name,
            api_version=api_version,
            request_options=request_options,
        )
        return _response.data

    async def createorupdate(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name_: str,
        *,
        api_version: str,
        properties: BandwidthScheduleProperties,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BandwidthSchedule:
        """
        Creates or updates a bandwidth schedule.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name_ : str
            The bandwidth schedule name which needs to be added/updated.

        api_version : str
            The API version.

        properties : BandwidthScheduleProperties

        id : typing.Optional[str]
            The path ID that uniquely identifies the object.

        name : typing.Optional[str]
            The object name.

        type : typing.Optional[str]
            The hierarchical type of the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BandwidthSchedule
            Successfully created or updated the bandwidth schedule.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            BandwidthScheduleProperties,
            BandwidthSchedulePropertiesDaysItem,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bandwidthschedules.createorupdate(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                name_="bandwidth-1",
                api_version="api-version",
                properties=BandwidthScheduleProperties(
                    days=[BandwidthSchedulePropertiesDaysItem.SUNDAY],
                    rate_in_mbps=1,
                    start="start",
                    stop="stop",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createorupdate(
            subscription_id,
            resource_group_name,
            device_name,
            name_,
            api_version=api_version,
            properties=properties,
            id=id,
            name=name,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def delete(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes the specified bandwidth schedule.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The bandwidth schedule name.

        api_version : str
            The API version.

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
            await client.bandwidthschedules.delete(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                name="bandwidth-1",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(
            subscription_id,
            resource_group_name,
            device_name,
            name,
            api_version=api_version,
            request_options=request_options,
        )
        return _response.data
