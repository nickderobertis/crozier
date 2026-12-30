

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.data_box_edge_device import DataBoxEdgeDevice
from ..types.data_box_edge_device_extended_info import DataBoxEdgeDeviceExtendedInfo
from ..types.data_box_edge_device_list import DataBoxEdgeDeviceList
from ..types.data_box_edge_device_properties import DataBoxEdgeDeviceProperties
from ..types.network_settings import NetworkSettings
from ..types.raw_certificate_data import RawCertificateData
from ..types.security_settings_properties import SecuritySettingsProperties
from ..types.sku import Sku
from ..types.update_summary import UpdateSummary
from ..types.upload_certificate_response import UploadCertificateResponse
from .raw_client import AsyncRawDevicesClient, RawDevicesClient


OMIT = typing.cast(typing.Any, ...)


class DevicesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDevicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDevicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDevicesClient
        """
        return self._raw_client

    def listbysubscription(
        self,
        subscription_id: str,
        *,
        api_version: str,
        expand: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataBoxEdgeDeviceList:
        """
        Gets all the data box edge/gateway devices in a subscription.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        api_version : str
            The API version.

        expand : typing.Optional[str]
            Specify $expand=details to populate additional fields related to the resource or Specify $skipToken=<token> to populate the next page in the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataBoxEdgeDeviceList
            The collection of data box edge/gateway devices.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.listbysubscription(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            api_version="api-version",
        )
        """
        _response = self._raw_client.listbysubscription(
            subscription_id, api_version=api_version, expand=expand, request_options=request_options
        )
        return _response.data

    def listbyresourcegroup(
        self,
        subscription_id: str,
        resource_group_name: str,
        *,
        api_version: str,
        expand: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataBoxEdgeDeviceList:
        """
        Gets all the data box edge/gateway devices in a resource group.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        api_version : str
            The API version.

        expand : typing.Optional[str]
            Specify $expand=details to populate additional fields related to the resource or Specify $skipToken=<token> to populate the next page in the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataBoxEdgeDeviceList
            The collection of data box edge/gateway devices.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.listbyresourcegroup(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            api_version="api-version",
        )
        """
        _response = self._raw_client.listbyresourcegroup(
            subscription_id,
            resource_group_name,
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
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataBoxEdgeDevice:
        """
        Gets the properties of the data box edge/gateway device.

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
        DataBoxEdgeDevice
            The data box edge/gateway device.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.get(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
        )
        """
        _response = self._raw_client.get(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    def createorupdate(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        location: str,
        etag: typing.Optional[str] = OMIT,
        properties: typing.Optional[DataBoxEdgeDeviceProperties] = OMIT,
        sku: typing.Optional[Sku] = OMIT,
        tags: typing.Optional[typing.Dict[str, str]] = OMIT,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataBoxEdgeDevice:
        """
        Creates or updates a Data Box Edge/Gateway resource.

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

        location : str
            The location of the device. This is a supported and registered Azure geographical region (for example, West US, East US, or Southeast Asia). The geographical region of a device cannot be changed once it is created, but if an identical geographical region is specified on update, the request will succeed.

        etag : typing.Optional[str]
            The etag for the devices.

        properties : typing.Optional[DataBoxEdgeDeviceProperties]

        sku : typing.Optional[Sku]

        tags : typing.Optional[typing.Dict[str, str]]
            The list of tags that describe the device. These tags can be used to view and group this device (across resource groups).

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
        DataBoxEdgeDevice
            Successfully created or updated the resource.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.createorupdate(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
            location="location",
        )
        """
        _response = self._raw_client.createorupdate(
            subscription_id,
            resource_group_name,
            device_name,
            api_version=api_version,
            location=location,
            etag=etag,
            properties=properties,
            sku=sku,
            tags=tags,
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
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes the data box edge/gateway device.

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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.delete(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
        )
        """
        _response = self._raw_client.delete(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    def update(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        tags: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataBoxEdgeDevice:
        """
        Modifies a Data Box Edge/Gateway resource.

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

        tags : typing.Optional[typing.Dict[str, str]]
            The tags attached to the Data Box Edge/Gateway resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataBoxEdgeDevice
            Successfully updated the resource.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.update(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
        )
        """
        _response = self._raw_client.update(
            subscription_id,
            resource_group_name,
            device_name,
            api_version=api_version,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    def downloadupdates(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.downloadupdates(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
        )
        """
        _response = self._raw_client.downloadupdates(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    def getextendedinformation(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataBoxEdgeDeviceExtendedInfo:
        """
        Gets additional information for the specified data box edge/gateway device.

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
        DataBoxEdgeDeviceExtendedInfo
            The additional information.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.getextendedinformation(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
        )
        """
        _response = self._raw_client.getextendedinformation(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    def installupdates(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.installupdates(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
        )
        """
        _response = self._raw_client.installupdates(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    def getnetworksettings(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NetworkSettings:
        """
        Gets the network settings of the specified data box edge/gateway device.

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
        NetworkSettings
            The device network settings.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.getnetworksettings(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
        )
        """
        _response = self._raw_client.getnetworksettings(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    def scanforupdates(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.scanforupdates(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
        )
        """
        _response = self._raw_client.scanforupdates(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    def createorupdatesecuritysettings(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        properties: SecuritySettingsProperties,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates the security settings on a data box edge/gateway device.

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

        properties : SecuritySettingsProperties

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
        None

        Examples
        --------
        from fern import (
            AsymmetricEncryptedSecret,
            AsymmetricEncryptedSecretEncryptionAlgorithm,
            FernApi,
            SecuritySettingsProperties,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.createorupdatesecuritysettings(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
            properties=SecuritySettingsProperties(
                device_admin_password=AsymmetricEncryptedSecret(
                    encryption_algorithm=AsymmetricEncryptedSecretEncryptionAlgorithm.NONE,
                    value="value",
                ),
            ),
        )
        """
        _response = self._raw_client.createorupdatesecuritysettings(
            subscription_id,
            resource_group_name,
            device_name,
            api_version=api_version,
            properties=properties,
            id=id,
            name=name,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def getupdatesummary(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateSummary:
        """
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
        UpdateSummary
            The update summary.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.getupdatesummary(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
        )
        """
        _response = self._raw_client.getupdatesummary(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    def uploadcertificate(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        properties: RawCertificateData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadCertificateResponse:
        """
        Uploads registration certificate for the device.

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

        properties : RawCertificateData

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadCertificateResponse
            Successfully uploaded the registration certificate.

        Examples
        --------
        from fern import FernApi, RawCertificateData

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.devices.uploadcertificate(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            api_version="api-version",
            properties=RawCertificateData(
                certificate="certificate",
            ),
        )
        """
        _response = self._raw_client.uploadcertificate(
            subscription_id,
            resource_group_name,
            device_name,
            api_version=api_version,
            properties=properties,
            request_options=request_options,
        )
        return _response.data


class AsyncDevicesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDevicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDevicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDevicesClient
        """
        return self._raw_client

    async def listbysubscription(
        self,
        subscription_id: str,
        *,
        api_version: str,
        expand: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataBoxEdgeDeviceList:
        """
        Gets all the data box edge/gateway devices in a subscription.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        api_version : str
            The API version.

        expand : typing.Optional[str]
            Specify $expand=details to populate additional fields related to the resource or Specify $skipToken=<token> to populate the next page in the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataBoxEdgeDeviceList
            The collection of data box edge/gateway devices.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.listbysubscription(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.listbysubscription(
            subscription_id, api_version=api_version, expand=expand, request_options=request_options
        )
        return _response.data

    async def listbyresourcegroup(
        self,
        subscription_id: str,
        resource_group_name: str,
        *,
        api_version: str,
        expand: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataBoxEdgeDeviceList:
        """
        Gets all the data box edge/gateway devices in a resource group.

        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        api_version : str
            The API version.

        expand : typing.Optional[str]
            Specify $expand=details to populate additional fields related to the resource or Specify $skipToken=<token> to populate the next page in the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataBoxEdgeDeviceList
            The collection of data box edge/gateway devices.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.listbyresourcegroup(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.listbyresourcegroup(
            subscription_id,
            resource_group_name,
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
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataBoxEdgeDevice:
        """
        Gets the properties of the data box edge/gateway device.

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
        DataBoxEdgeDevice
            The data box edge/gateway device.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.get(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    async def createorupdate(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        location: str,
        etag: typing.Optional[str] = OMIT,
        properties: typing.Optional[DataBoxEdgeDeviceProperties] = OMIT,
        sku: typing.Optional[Sku] = OMIT,
        tags: typing.Optional[typing.Dict[str, str]] = OMIT,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataBoxEdgeDevice:
        """
        Creates or updates a Data Box Edge/Gateway resource.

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

        location : str
            The location of the device. This is a supported and registered Azure geographical region (for example, West US, East US, or Southeast Asia). The geographical region of a device cannot be changed once it is created, but if an identical geographical region is specified on update, the request will succeed.

        etag : typing.Optional[str]
            The etag for the devices.

        properties : typing.Optional[DataBoxEdgeDeviceProperties]

        sku : typing.Optional[Sku]

        tags : typing.Optional[typing.Dict[str, str]]
            The list of tags that describe the device. These tags can be used to view and group this device (across resource groups).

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
        DataBoxEdgeDevice
            Successfully created or updated the resource.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.createorupdate(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
                location="location",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createorupdate(
            subscription_id,
            resource_group_name,
            device_name,
            api_version=api_version,
            location=location,
            etag=etag,
            properties=properties,
            sku=sku,
            tags=tags,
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
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes the data box edge/gateway device.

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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.delete(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    async def update(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        tags: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataBoxEdgeDevice:
        """
        Modifies a Data Box Edge/Gateway resource.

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

        tags : typing.Optional[typing.Dict[str, str]]
            The tags attached to the Data Box Edge/Gateway resource.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataBoxEdgeDevice
            Successfully updated the resource.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.update(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(
            subscription_id,
            resource_group_name,
            device_name,
            api_version=api_version,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    async def downloadupdates(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.downloadupdates(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.downloadupdates(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    async def getextendedinformation(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataBoxEdgeDeviceExtendedInfo:
        """
        Gets additional information for the specified data box edge/gateway device.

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
        DataBoxEdgeDeviceExtendedInfo
            The additional information.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.getextendedinformation(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getextendedinformation(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    async def installupdates(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.installupdates(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.installupdates(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    async def getnetworksettings(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NetworkSettings:
        """
        Gets the network settings of the specified data box edge/gateway device.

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
        NetworkSettings
            The device network settings.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.getnetworksettings(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getnetworksettings(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    async def scanforupdates(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.scanforupdates(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.scanforupdates(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    async def createorupdatesecuritysettings(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        properties: SecuritySettingsProperties,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates the security settings on a data box edge/gateway device.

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

        properties : SecuritySettingsProperties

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
        None

        Examples
        --------
        import asyncio

        from fern import (
            AsymmetricEncryptedSecret,
            AsymmetricEncryptedSecretEncryptionAlgorithm,
            AsyncFernApi,
            SecuritySettingsProperties,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.createorupdatesecuritysettings(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
                properties=SecuritySettingsProperties(
                    device_admin_password=AsymmetricEncryptedSecret(
                        encryption_algorithm=AsymmetricEncryptedSecretEncryptionAlgorithm.NONE,
                        value="value",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createorupdatesecuritysettings(
            subscription_id,
            resource_group_name,
            device_name,
            api_version=api_version,
            properties=properties,
            id=id,
            name=name,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def getupdatesummary(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateSummary:
        """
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
        UpdateSummary
            The update summary.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.getupdatesummary(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getupdatesummary(
            subscription_id, resource_group_name, device_name, api_version=api_version, request_options=request_options
        )
        return _response.data

    async def uploadcertificate(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        *,
        api_version: str,
        properties: RawCertificateData,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadCertificateResponse:
        """
        Uploads registration certificate for the device.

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

        properties : RawCertificateData

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadCertificateResponse
            Successfully uploaded the registration certificate.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RawCertificateData

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.devices.uploadcertificate(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                api_version="api-version",
                properties=RawCertificateData(
                    certificate="certificate",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.uploadcertificate(
            subscription_id,
            resource_group_name,
            device_name,
            api_version=api_version,
            properties=properties,
            request_options=request_options,
        )
        return _response.data
