

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.characteristic import Characteristic
from ..types.characteristic_value import CharacteristicValue
from ..types.device_guid import DeviceGuid
from ..types.device_info import DeviceInfo
from ..types.display_name import DisplayName
from ..types.product_guid import ProductGuid
from ..types.response_item import ResponseItem
from .raw_client import AsyncRawDevicesClient, RawDevicesClient
from .types.devices_functions_id_get_response import DevicesFunctionsIdGetResponse
from .types.devices_id_get_response import DevicesIdGetResponse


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

    def get(
        self, *, connection: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DeviceInfo]:
        """
        Get a list of all available devices.

        A device is controlled by its characteristics. Each characteristic consists of an `identifier`, the current `value` and a corresponding `type`.

        Further information about how to request possible values (ranges), enum cases and more can be found in the `/products` endpoint description.

        ## Devices
        A device in the context of an SERIES 64-IPM is defined as a generic container of atomic characteristics tied to a product.
        It does not necessarily have to be attached to a physical device.
        Attachement to a physical device is always realized through the linkage to a service device.
        For more information about service devices please refer to the API: Services section.

        A device can be used to drive the automation system of the SERIES 64-IPM device.
        For more information please refer to the API: ELTAKO Basic Automation section.
        At the root level a device consists of three elements:
        - `deviceGuid` is used to globally identify the device.
        - `productGuid` describes the structure of a device along with the required characteristics. For more information please refer to the `/products` endpoint.
        - `displayName` MAY be used to identify the device with a human-readable string.

        Multiple automations or service devices MAY be related to a single device entity.
        In addition to these elements, a device consists of characteristics that are divided into the categories `Infos`, `Settings` and `Functions`.

        ### Characteristics
        A characteristic describes an atomic partial functionality of a device. Characteristics can be of type number (Integers or floating point numbers (signed and unsigned)) or enumeration.
        Booleans are represented as enumerations to ensure extensibility.
        Other characteristic types MAY be included in future versions of this API.
        In addition, each characteristic contains an identifier and a value field.
        The identifier field can be used in combination with the product database (please refer to the API: Products section of this documentation to obtain meta information such as valid ranges, unit description, default values or enumeration values).
        The value property contains the characteristic type specific value of the characteristic.
        It can be of type string for enumeration typed characteristics or number for number typed characteristics.

        #### Functions
        Function characteristics represent the core functionality of the device. They MAY be read only.

        #### Infos
        Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

        #### Settings
        Some devices can be configured.
        Setting characteristics configure the behavior of a device.
        They MUST always be editable.
        Possible options (like min and max values) appear in this list and can be altered.

        Parameters
        ----------
        connection : str
            The status of network connection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DeviceInfo]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.get(
            connection="connected",
        )
        """
        _response = self._raw_client.get(connection=connection, request_options=request_options)
        return _response.data

    def post_devices(
        self,
        *,
        product_guid: ProductGuid,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        display_name: typing.Optional[DisplayName] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeviceInfo:
        """
        Add a new device

        Parameters
        ----------
        product_guid : ProductGuid

        device_guid : typing.Optional[DeviceGuid]

        display_name : typing.Optional[DisplayName]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceInfo
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.post_devices(
            display_name="ELTAKO-W2T55E",
            product_guid="52d055e8-4bf4-4583-a9d8-5672bb36dbcf",
        )
        """
        _response = self._raw_client.post_devices(
            product_guid=product_guid,
            device_guid=device_guid,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data

    def delete_devices(self, *, request_options: typing.Optional[RequestOptions] = None) -> ResponseItem:
        """
        Delete all devices that are not linked to a service device.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.delete_devices()
        """
        _response = self._raw_client.delete_devices(request_options=request_options)
        return _response.data

    def id_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DevicesIdGetResponse:
        """
        Get a specific device by its `deviceGuid`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DevicesIdGetResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.id_get(
            device_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.id_get(device_guid, request_options=request_options)
        return _response.data

    def id_put(
        self,
        device_guid: str,
        *,
        device_info: typing.Optional[DeviceInfo] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update a device by its `deviceGuid`.

        For changing the properties of a device, all fields have to be provided.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        device_info : typing.Optional[DeviceInfo]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.id_put(
            device_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.id_put(device_guid, device_info=device_info, request_options=request_options)
        return _response.data

    def delete_devices_device_guid(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a device.
        This is only possible, if the device is not linked to a service device.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.delete_devices_device_guid(
            device_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.delete_devices_device_guid(device_guid, request_options=request_options)
        return _response.data

    def functions_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Characteristic]:
        """
        Get a list of all available device functions.

        See `/devices`endpoint for details on `infos`, `settings` and `functions`.

        These functions are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Characteristic]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.functions_get(
            device_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.functions_get(device_guid, request_options=request_options)
        return _response.data

    def functions_put(
        self,
        device_guid: str,
        *,
        request: typing.Sequence[Characteristic],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update all functions of a specific device by it's `deviceGuid`.

        All required function characteristics MUST be given for the entire device according to the provided productGuid specification found within the product database.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request : typing.Sequence[Characteristic]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        from fern import Characteristic, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.functions_put(
            device_guid="123e4567-e89b-12d3-a456-426614174000",
            request=[
                Characteristic(
                    identifier="targetPosition",
                    type="number",
                    value=0.0,
                )
            ],
        )
        """
        _response = self._raw_client.functions_put(device_guid, request=request, request_options=request_options)
        return _response.data

    def functions_id_get(
        self, device_guid: str, identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DevicesFunctionsIdGetResponse:
        """
        Get a specific device function by its `deviceGuid` and `identifier`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier : str
            An identifier used to identify a resource such as a characteristic.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DevicesFunctionsIdGetResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.functions_id_get(
            device_guid="123e4567-e89b-12d3-a456-426614174000",
            identifier="runtimeMode",
        )
        """
        _response = self._raw_client.functions_id_get(device_guid, identifier, request_options=request_options)
        return _response.data

    def functions_id_put(
        self,
        device_guid: str,
        identifier_: str,
        *,
        identifier: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        value: typing.Optional[CharacteristicValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update a specific device function by its `deviceGuid` and `identifier`.

        See `/devices`endpoint for details on `infos`, `settings` and `functions`.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier_ : str
            An identifier used to identify a resource such as a characteristic.

        identifier : typing.Optional[str]
            Unique identifier for the characteristic specified within the product database.

        type : typing.Optional[str]
            Discriminator to specify the Characteristic.

        value : typing.Optional[CharacteristicValue]
            Value of the characteristic

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.functions_id_put(
            device_guid="123e4567-e89b-12d3-a456-426614174000",
            identifier_="runtimeMode",
            identifier="targetPosition",
            type="number",
            value=45.0,
        )
        """
        _response = self._raw_client.functions_id_put(
            device_guid, identifier_, identifier=identifier, type=type, value=value, request_options=request_options
        )
        return _response.data

    def infos_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Characteristic]:
        """
        Get a list of all available device information.

        Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

        These information are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Characteristic]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.infos_get(
            device_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.infos_get(device_guid, request_options=request_options)
        return _response.data

    def infos_id_get(
        self, device_guid: str, identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Characteristic:
        """
        Get a specific device information by its `deviceGuid` and `identifier`.

        Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

        These information are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier : str
            An identifier used to identify a resource such as a characteristic.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Characteristic
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.infos_id_get(
            device_guid="123e4567-e89b-12d3-a456-426614174000",
            identifier="runtimeMode",
        )
        """
        _response = self._raw_client.infos_id_get(device_guid, identifier, request_options=request_options)
        return _response.data

    def settings_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Characteristic]:
        """
        Get a list of all available device settings.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        See `/devices` endpoint for details on `infos`, `settings` and `functions`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Characteristic]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.settings_get(
            device_guid="123e4567-e89b-12d3-a456-426614174000",
        )
        """
        _response = self._raw_client.settings_get(device_guid, request_options=request_options)
        return _response.data

    def settings_put(
        self,
        device_guid: str,
        *,
        request: typing.Sequence[Characteristic],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update all settings of a specific device by it's `deviceGuid`.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request : typing.Sequence[Characteristic]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        from fern import Characteristic, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.settings_put(
            device_guid="123e4567-e89b-12d3-a456-426614174000",
            request=[
                Characteristic(
                    identifier="runtimeMode",
                    type="enumeration",
                    value="manual",
                ),
                Characteristic(
                    identifier="runtime",
                    type="number",
                    value=16000.0,
                ),
                Characteristic(
                    identifier="offset",
                    type="number",
                    value=2000.0,
                ),
                Characteristic(
                    identifier="movementDirection",
                    type="enumeration",
                    value="asPrintedOnCase",
                ),
            ],
        )
        """
        _response = self._raw_client.settings_put(device_guid, request=request, request_options=request_options)
        return _response.data

    def settings_id_get(
        self, device_guid: str, identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Characteristic:
        """
        Get a specific device setting by its `deviceGuid` and `identifier`.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier : str
            An identifier used to identify a resource such as a characteristic.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Characteristic
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.settings_id_get(
            device_guid="123e4567-e89b-12d3-a456-426614174000",
            identifier="runtimeMode",
        )
        """
        _response = self._raw_client.settings_id_get(device_guid, identifier, request_options=request_options)
        return _response.data

    def settings_id_put(
        self,
        device_guid: str,
        identifier_: str,
        *,
        identifier: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        value: typing.Optional[CharacteristicValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update a specific device setting by its `deviceGuid` and `identifier`.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier_ : str
            An identifier used to identify a resource such as a characteristic.

        identifier : typing.Optional[str]
            Unique identifier for the characteristic specified within the product database.

        type : typing.Optional[str]
            Discriminator to specify the Characteristic.

        value : typing.Optional[CharacteristicValue]
            Value of the characteristic

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.devices.settings_id_put(
            device_guid="123e4567-e89b-12d3-a456-426614174000",
            identifier_="runtimeMode",
            identifier="offset",
            type="number",
            value=2000.0,
        )
        """
        _response = self._raw_client.settings_id_put(
            device_guid, identifier_, identifier=identifier, type=type, value=value, request_options=request_options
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

    async def get(
        self, *, connection: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DeviceInfo]:
        """
        Get a list of all available devices.

        A device is controlled by its characteristics. Each characteristic consists of an `identifier`, the current `value` and a corresponding `type`.

        Further information about how to request possible values (ranges), enum cases and more can be found in the `/products` endpoint description.

        ## Devices
        A device in the context of an SERIES 64-IPM is defined as a generic container of atomic characteristics tied to a product.
        It does not necessarily have to be attached to a physical device.
        Attachement to a physical device is always realized through the linkage to a service device.
        For more information about service devices please refer to the API: Services section.

        A device can be used to drive the automation system of the SERIES 64-IPM device.
        For more information please refer to the API: ELTAKO Basic Automation section.
        At the root level a device consists of three elements:
        - `deviceGuid` is used to globally identify the device.
        - `productGuid` describes the structure of a device along with the required characteristics. For more information please refer to the `/products` endpoint.
        - `displayName` MAY be used to identify the device with a human-readable string.

        Multiple automations or service devices MAY be related to a single device entity.
        In addition to these elements, a device consists of characteristics that are divided into the categories `Infos`, `Settings` and `Functions`.

        ### Characteristics
        A characteristic describes an atomic partial functionality of a device. Characteristics can be of type number (Integers or floating point numbers (signed and unsigned)) or enumeration.
        Booleans are represented as enumerations to ensure extensibility.
        Other characteristic types MAY be included in future versions of this API.
        In addition, each characteristic contains an identifier and a value field.
        The identifier field can be used in combination with the product database (please refer to the API: Products section of this documentation to obtain meta information such as valid ranges, unit description, default values or enumeration values).
        The value property contains the characteristic type specific value of the characteristic.
        It can be of type string for enumeration typed characteristics or number for number typed characteristics.

        #### Functions
        Function characteristics represent the core functionality of the device. They MAY be read only.

        #### Infos
        Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

        #### Settings
        Some devices can be configured.
        Setting characteristics configure the behavior of a device.
        They MUST always be editable.
        Possible options (like min and max values) appear in this list and can be altered.

        Parameters
        ----------
        connection : str
            The status of network connection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DeviceInfo]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.get(
                connection="connected",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(connection=connection, request_options=request_options)
        return _response.data

    async def post_devices(
        self,
        *,
        product_guid: ProductGuid,
        device_guid: typing.Optional[DeviceGuid] = OMIT,
        display_name: typing.Optional[DisplayName] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeviceInfo:
        """
        Add a new device

        Parameters
        ----------
        product_guid : ProductGuid

        device_guid : typing.Optional[DeviceGuid]

        display_name : typing.Optional[DisplayName]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceInfo
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.post_devices(
                display_name="ELTAKO-W2T55E",
                product_guid="52d055e8-4bf4-4583-a9d8-5672bb36dbcf",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_devices(
            product_guid=product_guid,
            device_guid=device_guid,
            display_name=display_name,
            request_options=request_options,
        )
        return _response.data

    async def delete_devices(self, *, request_options: typing.Optional[RequestOptions] = None) -> ResponseItem:
        """
        Delete all devices that are not linked to a service device.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.delete_devices()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_devices(request_options=request_options)
        return _response.data

    async def id_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DevicesIdGetResponse:
        """
        Get a specific device by its `deviceGuid`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DevicesIdGetResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.id_get(
                device_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.id_get(device_guid, request_options=request_options)
        return _response.data

    async def id_put(
        self,
        device_guid: str,
        *,
        device_info: typing.Optional[DeviceInfo] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update a device by its `deviceGuid`.

        For changing the properties of a device, all fields have to be provided.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        device_info : typing.Optional[DeviceInfo]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.id_put(
                device_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.id_put(device_guid, device_info=device_info, request_options=request_options)
        return _response.data

    async def delete_devices_device_guid(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a device.
        This is only possible, if the device is not linked to a service device.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.delete_devices_device_guid(
                device_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_devices_device_guid(device_guid, request_options=request_options)
        return _response.data

    async def functions_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Characteristic]:
        """
        Get a list of all available device functions.

        See `/devices`endpoint for details on `infos`, `settings` and `functions`.

        These functions are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Characteristic]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.functions_get(
                device_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.functions_get(device_guid, request_options=request_options)
        return _response.data

    async def functions_put(
        self,
        device_guid: str,
        *,
        request: typing.Sequence[Characteristic],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update all functions of a specific device by it's `deviceGuid`.

        All required function characteristics MUST be given for the entire device according to the provided productGuid specification found within the product database.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request : typing.Sequence[Characteristic]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Characteristic

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.functions_put(
                device_guid="123e4567-e89b-12d3-a456-426614174000",
                request=[
                    Characteristic(
                        identifier="targetPosition",
                        type="number",
                        value=0.0,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.functions_put(device_guid, request=request, request_options=request_options)
        return _response.data

    async def functions_id_get(
        self, device_guid: str, identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DevicesFunctionsIdGetResponse:
        """
        Get a specific device function by its `deviceGuid` and `identifier`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier : str
            An identifier used to identify a resource such as a characteristic.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DevicesFunctionsIdGetResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.functions_id_get(
                device_guid="123e4567-e89b-12d3-a456-426614174000",
                identifier="runtimeMode",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.functions_id_get(device_guid, identifier, request_options=request_options)
        return _response.data

    async def functions_id_put(
        self,
        device_guid: str,
        identifier_: str,
        *,
        identifier: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        value: typing.Optional[CharacteristicValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update a specific device function by its `deviceGuid` and `identifier`.

        See `/devices`endpoint for details on `infos`, `settings` and `functions`.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier_ : str
            An identifier used to identify a resource such as a characteristic.

        identifier : typing.Optional[str]
            Unique identifier for the characteristic specified within the product database.

        type : typing.Optional[str]
            Discriminator to specify the Characteristic.

        value : typing.Optional[CharacteristicValue]
            Value of the characteristic

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.functions_id_put(
                device_guid="123e4567-e89b-12d3-a456-426614174000",
                identifier_="runtimeMode",
                identifier="targetPosition",
                type="number",
                value=45.0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.functions_id_put(
            device_guid, identifier_, identifier=identifier, type=type, value=value, request_options=request_options
        )
        return _response.data

    async def infos_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Characteristic]:
        """
        Get a list of all available device information.

        Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

        These information are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Characteristic]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.infos_get(
                device_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.infos_get(device_guid, request_options=request_options)
        return _response.data

    async def infos_id_get(
        self, device_guid: str, identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Characteristic:
        """
        Get a specific device information by its `deviceGuid` and `identifier`.

        Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

        These information are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier : str
            An identifier used to identify a resource such as a characteristic.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Characteristic
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.infos_id_get(
                device_guid="123e4567-e89b-12d3-a456-426614174000",
                identifier="runtimeMode",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.infos_id_get(device_guid, identifier, request_options=request_options)
        return _response.data

    async def settings_get(
        self, device_guid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Characteristic]:
        """
        Get a list of all available device settings.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        See `/devices` endpoint for details on `infos`, `settings` and `functions`.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Characteristic]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.settings_get(
                device_guid="123e4567-e89b-12d3-a456-426614174000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.settings_get(device_guid, request_options=request_options)
        return _response.data

    async def settings_put(
        self,
        device_guid: str,
        *,
        request: typing.Sequence[Characteristic],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update all settings of a specific device by it's `deviceGuid`.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        request : typing.Sequence[Characteristic]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Characteristic

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.settings_put(
                device_guid="123e4567-e89b-12d3-a456-426614174000",
                request=[
                    Characteristic(
                        identifier="runtimeMode",
                        type="enumeration",
                        value="manual",
                    ),
                    Characteristic(
                        identifier="runtime",
                        type="number",
                        value=16000.0,
                    ),
                    Characteristic(
                        identifier="offset",
                        type="number",
                        value=2000.0,
                    ),
                    Characteristic(
                        identifier="movementDirection",
                        type="enumeration",
                        value="asPrintedOnCase",
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.settings_put(device_guid, request=request, request_options=request_options)
        return _response.data

    async def settings_id_get(
        self, device_guid: str, identifier: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Characteristic:
        """
        Get a specific device setting by its `deviceGuid` and `identifier`.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier : str
            An identifier used to identify a resource such as a characteristic.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Characteristic
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.settings_id_get(
                device_guid="123e4567-e89b-12d3-a456-426614174000",
                identifier="runtimeMode",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.settings_id_get(device_guid, identifier, request_options=request_options)
        return _response.data

    async def settings_id_put(
        self,
        device_guid: str,
        identifier_: str,
        *,
        identifier: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        value: typing.Optional[CharacteristicValue] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Update a specific device setting by its `deviceGuid` and `identifier`.

        Setting characteristics configure the behaviour of a device. They MUST always be editable.

        Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.

        Parameters
        ----------
        device_guid : str
            A globally unique identifier for a device managed by the SERIES 64-IPM device.

        identifier_ : str
            An identifier used to identify a resource such as a characteristic.

        identifier : typing.Optional[str]
            Unique identifier for the characteristic specified within the product database.

        type : typing.Optional[str]
            Discriminator to specify the Characteristic.

        value : typing.Optional[CharacteristicValue]
            Value of the characteristic

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.devices.settings_id_put(
                device_guid="123e4567-e89b-12d3-a456-426614174000",
                identifier_="runtimeMode",
                identifier="offset",
                type="number",
                value=2000.0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.settings_id_put(
            device_guid, identifier_, identifier=identifier, type=type, value=value, request_options=request_options
        )
        return _response.data
