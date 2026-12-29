

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.role import Role
from ..types.role_kind import RoleKind
from ..types.role_list import RoleList
from .raw_client import AsyncRawRolesClient, RawRolesClient


OMIT = typing.cast(typing.Any, ...)


class RolesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRolesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRolesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRolesClient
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
    ) -> RoleList:
        """
        Lists all the roles configured in a data box edge/gateway device.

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
        RoleList
            List of all the roles configured in the device.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.roles.listbydataboxedgedevice(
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
    ) -> Role:
        """
        Gets a specific role by name.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The role name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Role
            The role with the specified name in the given device.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.roles.get(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            name="IoTRole1",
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
        kind: RoleKind,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Role:
        """
        Create or update a role.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name_ : str
            The role name.

        api_version : str
            The API version.

        kind : RoleKind
            Role type.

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
        Role
            Successfully created or updated the role.

        Examples
        --------
        from fern import FernApi, RoleKind

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.roles.createorupdate(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            name_="IoTRole1",
            api_version="api-version",
            kind=RoleKind.IOT,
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
        Deletes the role on the data box edge device.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The role name.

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
        client.roles.delete(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            name="IoTRole1",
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


class AsyncRolesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRolesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRolesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRolesClient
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
    ) -> RoleList:
        """
        Lists all the roles configured in a data box edge/gateway device.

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
        RoleList
            List of all the roles configured in the device.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.roles.listbydataboxedgedevice(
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
    ) -> Role:
        """
        Gets a specific role by name.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The role name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Role
            The role with the specified name in the given device.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.roles.get(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                name="IoTRole1",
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
        kind: RoleKind,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Role:
        """
        Create or update a role.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name_ : str
            The role name.

        api_version : str
            The API version.

        kind : RoleKind
            Role type.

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
        Role
            Successfully created or updated the role.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RoleKind

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.roles.createorupdate(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                name_="IoTRole1",
                api_version="api-version",
                kind=RoleKind.IOT,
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
        Deletes the role on the data box edge device.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The role name.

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
            await client.roles.delete(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                name="IoTRole1",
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
