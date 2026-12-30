

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.device_configuration import DeviceConfiguration
from ..types.device_details import DeviceDetails
from ..types.device_details_lens import DeviceDetailsLens
from ..types.device_focus_read import DeviceFocusRead
from ..types.device_focus_update import DeviceFocusUpdate
from ..types.device_limits import DeviceLimits
from ..types.device_nuc import DeviceNuc
from ..types.digital_output import DigitalOutput
from ..types.digital_output_state import DigitalOutputState
from .raw_client import AsyncRawDeviceClient, RawDeviceClient


OMIT = typing.cast(typing.Any, ...)


class DeviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDeviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDeviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDeviceClient
        """
        return self._raw_client

    def get_device_details(self, *, request_options: typing.Optional[RequestOptions] = None) -> DeviceDetails:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceDetails
            Device configuration

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.device.get_device_details()
        """
        _response = self._raw_client.get_device_details(request_options=request_options)
        return _response.data

    def post_device_details(
        self,
        *,
        label: typing.Optional[str] = OMIT,
        display: typing.Optional[bool] = OMIT,
        product: typing.Optional[str] = OMIT,
        serial: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        lens: typing.Optional[DeviceDetailsLens] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        label : typing.Optional[str]

        display : typing.Optional[bool]

        product : typing.Optional[str]

        serial : typing.Optional[str]

        version : typing.Optional[str]

        lens : typing.Optional[DeviceDetailsLens]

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
        client.device.post_device_details()
        """
        _response = self._raw_client.post_device_details(
            label=label,
            display=display,
            product=product,
            serial=serial,
            version=version,
            lens=lens,
            request_options=request_options,
        )
        return _response.data

    def get_device_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceConfiguration:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceConfiguration
            Device configuration

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.device.get_device_configuration()
        """
        _response = self._raw_client.get_device_configuration(request_options=request_options)
        return _response.data

    def post_device_configuration(
        self,
        *,
        palette: typing.Optional[str] = OMIT,
        range: typing.Optional[str] = OMIT,
        mode: typing.Optional[str] = OMIT,
        colorization_mode: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        palette : typing.Optional[str]

        range : typing.Optional[str]

        mode : typing.Optional[str]

        colorization_mode : typing.Optional[str]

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
        client.device.post_device_configuration()
        """
        _response = self._raw_client.post_device_configuration(
            palette=palette,
            range=range,
            mode=mode,
            colorization_mode=colorization_mode,
            request_options=request_options,
        )
        return _response.data

    def get_device_limits(self, *, request_options: typing.Optional[RequestOptions] = None) -> DeviceLimits:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceLimits
            device limits

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.device.get_device_limits()
        """
        _response = self._raw_client.get_device_limits(request_options=request_options)
        return _response.data

    def get_device_nuc(self, *, request_options: typing.Optional[RequestOptions] = None) -> DeviceNuc:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceNuc
            Non Uniform Correction details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.device.get_device_nuc()
        """
        _response = self._raw_client.get_device_nuc(request_options=request_options)
        return _response.data

    def post_device_nuc(
        self,
        *,
        triggered: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        interval: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        triggered : typing.Optional[bool]
            Set this to true to trigger NUC

        active : typing.Optional[bool]

        interval : typing.Optional[int]
            Time between NUC in seconds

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
        client.device.post_device_nuc()
        """
        _response = self._raw_client.post_device_nuc(
            triggered=triggered, active=active, interval=interval, request_options=request_options
        )
        return _response.data

    def get_device_focus(self, *, request_options: typing.Optional[RequestOptions] = None) -> DeviceFocusRead:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceFocusRead
            Non Uniform Correction details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.device.get_device_focus()
        """
        _response = self._raw_client.get_device_focus(request_options=request_options)
        return _response.data

    def post_device_focus(
        self, *, request: DeviceFocusUpdate, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceFocusRead:
        """
        Parameters
        ----------
        request : DeviceFocusUpdate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceFocusRead
            Device focus positions, distance and area after focus

        Examples
        --------
        from fern import DeviceFocusUpdateAutofocus, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.device.post_device_focus(
            request=DeviceFocusUpdateAutofocus(),
        )
        """
        _response = self._raw_client.post_device_focus(request=request, request_options=request_options)
        return _response.data

    def get_device_io_outputs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DigitalOutput]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DigitalOutput]
            Read all outputs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.device.get_device_io_outputs()
        """
        _response = self._raw_client.get_device_io_outputs(request_options=request_options)
        return _response.data

    def get_device_io_outputs_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DigitalOutput:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DigitalOutput
            Read digital output with given id

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.device.get_device_io_outputs_id(
            id="id",
        )
        """
        _response = self._raw_client.get_device_io_outputs_id(id, request_options=request_options)
        return _response.data

    def post_device_io_outputs_id(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        state: typing.Optional[DigitalOutputState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        state : typing.Optional[DigitalOutputState]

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
        client.device.post_device_io_outputs_id(
            id_="id",
        )
        """
        _response = self._raw_client.post_device_io_outputs_id(id_, id=id, state=state, request_options=request_options)
        return _response.data

    def post_device_pts_pan(
        self, *, pan: typing.Optional[float] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        pan : typing.Optional[float]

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
        client.device.post_device_pts_pan()
        """
        _response = self._raw_client.post_device_pts_pan(pan=pan, request_options=request_options)
        return _response.data

    def post_device_pts_tilt(
        self, *, tilt: typing.Optional[float] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        tilt : typing.Optional[float]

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
        client.device.post_device_pts_tilt()
        """
        _response = self._raw_client.post_device_pts_tilt(tilt=tilt, request_options=request_options)
        return _response.data

    def post_device_pts_stop(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.device.post_device_pts_stop()
        """
        _response = self._raw_client.post_device_pts_stop(request_options=request_options)
        return _response.data


class AsyncDeviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDeviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDeviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDeviceClient
        """
        return self._raw_client

    async def get_device_details(self, *, request_options: typing.Optional[RequestOptions] = None) -> DeviceDetails:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceDetails
            Device configuration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.device.get_device_details()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_device_details(request_options=request_options)
        return _response.data

    async def post_device_details(
        self,
        *,
        label: typing.Optional[str] = OMIT,
        display: typing.Optional[bool] = OMIT,
        product: typing.Optional[str] = OMIT,
        serial: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        lens: typing.Optional[DeviceDetailsLens] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        label : typing.Optional[str]

        display : typing.Optional[bool]

        product : typing.Optional[str]

        serial : typing.Optional[str]

        version : typing.Optional[str]

        lens : typing.Optional[DeviceDetailsLens]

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
            await client.device.post_device_details()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_device_details(
            label=label,
            display=display,
            product=product,
            serial=serial,
            version=version,
            lens=lens,
            request_options=request_options,
        )
        return _response.data

    async def get_device_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceConfiguration:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceConfiguration
            Device configuration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.device.get_device_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_device_configuration(request_options=request_options)
        return _response.data

    async def post_device_configuration(
        self,
        *,
        palette: typing.Optional[str] = OMIT,
        range: typing.Optional[str] = OMIT,
        mode: typing.Optional[str] = OMIT,
        colorization_mode: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        palette : typing.Optional[str]

        range : typing.Optional[str]

        mode : typing.Optional[str]

        colorization_mode : typing.Optional[str]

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
            await client.device.post_device_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_device_configuration(
            palette=palette,
            range=range,
            mode=mode,
            colorization_mode=colorization_mode,
            request_options=request_options,
        )
        return _response.data

    async def get_device_limits(self, *, request_options: typing.Optional[RequestOptions] = None) -> DeviceLimits:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceLimits
            device limits

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.device.get_device_limits()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_device_limits(request_options=request_options)
        return _response.data

    async def get_device_nuc(self, *, request_options: typing.Optional[RequestOptions] = None) -> DeviceNuc:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceNuc
            Non Uniform Correction details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.device.get_device_nuc()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_device_nuc(request_options=request_options)
        return _response.data

    async def post_device_nuc(
        self,
        *,
        triggered: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        interval: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        triggered : typing.Optional[bool]
            Set this to true to trigger NUC

        active : typing.Optional[bool]

        interval : typing.Optional[int]
            Time between NUC in seconds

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
            await client.device.post_device_nuc()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_device_nuc(
            triggered=triggered, active=active, interval=interval, request_options=request_options
        )
        return _response.data

    async def get_device_focus(self, *, request_options: typing.Optional[RequestOptions] = None) -> DeviceFocusRead:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceFocusRead
            Non Uniform Correction details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.device.get_device_focus()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_device_focus(request_options=request_options)
        return _response.data

    async def post_device_focus(
        self, *, request: DeviceFocusUpdate, request_options: typing.Optional[RequestOptions] = None
    ) -> DeviceFocusRead:
        """
        Parameters
        ----------
        request : DeviceFocusUpdate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeviceFocusRead
            Device focus positions, distance and area after focus

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DeviceFocusUpdateAutofocus

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.device.post_device_focus(
                request=DeviceFocusUpdateAutofocus(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_device_focus(request=request, request_options=request_options)
        return _response.data

    async def get_device_io_outputs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DigitalOutput]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DigitalOutput]
            Read all outputs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.device.get_device_io_outputs()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_device_io_outputs(request_options=request_options)
        return _response.data

    async def get_device_io_outputs_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DigitalOutput:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DigitalOutput
            Read digital output with given id

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.device.get_device_io_outputs_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_device_io_outputs_id(id, request_options=request_options)
        return _response.data

    async def post_device_io_outputs_id(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        state: typing.Optional[DigitalOutputState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]

        state : typing.Optional[DigitalOutputState]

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
            await client.device.post_device_io_outputs_id(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_device_io_outputs_id(
            id_, id=id, state=state, request_options=request_options
        )
        return _response.data

    async def post_device_pts_pan(
        self, *, pan: typing.Optional[float] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        pan : typing.Optional[float]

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
            await client.device.post_device_pts_pan()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_device_pts_pan(pan=pan, request_options=request_options)
        return _response.data

    async def post_device_pts_tilt(
        self, *, tilt: typing.Optional[float] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        tilt : typing.Optional[float]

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
            await client.device.post_device_pts_tilt()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_device_pts_tilt(tilt=tilt, request_options=request_options)
        return _response.data

    async def post_device_pts_stop(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.device.post_device_pts_stop()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_device_pts_stop(request_options=request_options)
        return _response.data
