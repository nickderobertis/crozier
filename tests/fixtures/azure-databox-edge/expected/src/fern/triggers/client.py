

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.trigger import Trigger
from ..types.trigger_kind import TriggerKind
from ..types.trigger_list import TriggerList
from .raw_client import AsyncRawTriggersClient, RawTriggersClient


OMIT = typing.cast(typing.Any, ...)


class TriggersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTriggersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTriggersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTriggersClient
        """
        return self._raw_client

    def listbydataboxedgedevice(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        expand: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TriggerList:
        """
        Lists all the triggers configured in the device.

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

        expand : typing.Optional[str]
            Specify $filter='CustomContextTag eq <tag>' to filter on custom context tag property

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TriggerList
            List all the triggers configured in the device

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.triggers.listbydataboxedgedevice(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
        )
        """
        _response = self._raw_client.listbydataboxedgedevice(
            subscription_id,
            resource_group_name,
            device_name,
            api_version=api_version,
            expand=expand,
            request_options=request_options,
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
    ) -> Trigger:
        """
        Get a specific trigger by name.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The trigger name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Trigger
            The trigger.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.triggers.get(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            name="trigger1",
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
        kind: TriggerKind,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Trigger:
        """
        Creates or updates a trigger.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            Creates or updates a trigger

        name_ : str
            The trigger name.

        api_version : str
            The API version.

        kind : TriggerKind
            Trigger Kind.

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
        Trigger
            Successfully created or updated the trigger.

        Examples
        --------
        from fern import FernApi, TriggerKind

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.triggers.createorupdate(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            name_="trigger1",
            api_version="api-version",
            kind=TriggerKind.FILE_EVENT,
        )
        """
        _response = self._raw_client.createorupdate(
            subscription_id,
            resource_group_name,
            device_name,
            name_,
            api_version=api_version,
            kind=kind,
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
        Deletes the trigger on the gateway device.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The trigger name.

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
        client.triggers.delete(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            name="trigger1",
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


class AsyncTriggersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTriggersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTriggersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTriggersClient
        """
        return self._raw_client

    async def listbydataboxedgedevice(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        expand: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TriggerList:
        """
        Lists all the triggers configured in the device.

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

        expand : typing.Optional[str]
            Specify $filter='CustomContextTag eq <tag>' to filter on custom context tag property

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TriggerList
            List all the triggers configured in the device

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.triggers.listbydataboxedgedevice(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.listbydataboxedgedevice(
            subscription_id,
            resource_group_name,
            device_name,
            api_version=api_version,
            expand=expand,
            request_options=request_options,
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
    ) -> Trigger:
        """
        Get a specific trigger by name.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The trigger name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Trigger
            The trigger.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.triggers.get(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                name="trigger1",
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
        kind: TriggerKind,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Trigger:
        """
        Creates or updates a trigger.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            Creates or updates a trigger

        name_ : str
            The trigger name.

        api_version : str
            The API version.

        kind : TriggerKind
            Trigger Kind.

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
        Trigger
            Successfully created or updated the trigger.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TriggerKind

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.triggers.createorupdate(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                name_="trigger1",
                api_version="api-version",
                kind=TriggerKind.FILE_EVENT,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createorupdate(
            subscription_id,
            resource_group_name,
            device_name,
            name_,
            api_version=api_version,
            kind=kind,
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
        Deletes the trigger on the gateway device.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The trigger name.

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
            await client.triggers.delete(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                name="trigger1",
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
