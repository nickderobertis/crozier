

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.certificate import Certificate
from ..types.firmware_update_response import FirmwareUpdateResponse
from ..types.response_item import ResponseItem
from .raw_client import AsyncRawUpdateServiceClient, RawUpdateServiceClient
from .types.update_config_get_response import UpdateConfigGetResponse


OMIT = typing.cast(typing.Any, ...)


class UpdateServiceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUpdateServiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUpdateServiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUpdateServiceClient
        """
        return self._raw_client

    def services_cert_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> Certificate:
        """
        Retrieve certificate signing request from device.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Certificate
            Accepted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.update_service.services_cert_get()
        """
        _response = self._raw_client.services_cert_get(request_options=request_options)
        return _response.data

    def services_cert_post(
        self, *, cert: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Add a new device certificate.

        Parameters
        ----------
        cert : typing.Optional[str]
            Certificate TODO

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
        client.update_service.services_cert_post(
            cert="example_cert_string",
        )
        """
        _response = self._raw_client.services_cert_post(cert=cert, request_options=request_options)
        return _response.data

    def update_config_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> UpdateConfigGetResponse:
        """
        This request is used to obtain the necessary information of the update configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateConfigGetResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.update_service.update_config_get()
        """
        _response = self._raw_client.update_config_get(request_options=request_options)
        return _response.data

    def update_config_put(self, *, request_options: typing.Optional[RequestOptions] = None) -> ResponseItem:
        """
        This request is used to update the necessary information of the update configuration.

        Parameters
        ----------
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
        client.update_service.update_config_put()
        """
        _response = self._raw_client.update_config_put(request_options=request_options)
        return _response.data

    def update_config_delete(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        This request is used to reset the update configuration.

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
        client.update_service.update_config_delete()
        """
        _response = self._raw_client.update_config_delete(request_options=request_options)
        return _response.data

    def update_firmware_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> FirmwareUpdateResponse:
        """
        This request is used to obtain the necessary information an update server requires to offer the binaries for the update.

        After obtaining meta data and the firmware binary image from the update server please continue with `Prepare an update` request.

        More details on the update steps including update server endpoints are available in the `Update Server API` documentation.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FirmwareUpdateResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.update_service.update_firmware_get()
        """
        _response = self._raw_client.update_firmware_get(request_options=request_options)
        return _response.data

    def update_firmware_post(
        self,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        This request is used to upload the binaries to perform an update of the SERIES 64-IPM firmware.
        Prior to this request, the SERIES 64-IPM device must be prepared via API: Prepare an update request

        The Content-Type must be set to `application/octet-stream`.
        > Chunked transfer encoding is currently not supported.


        Please select a file containing the binary data to update the SERIES 64-IPM from the update server.

        More details on the update steps including update server endpoints are available in the `Update Server API` documentation.

        Parameters
        ----------
        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            OK
        """
        _response = self._raw_client.update_firmware_post(request=request, request_options=request_options)
        return _response.data

    def update_prepare_post(
        self, *, metadata: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Prepares the update mechanism on the SERIES 64-IPM device.

        Contains a json string with meta information originating from the respective update server. This data is used on the SERIES 64-IPM to prepare the update mechanism.

        To obtain the meta data information from the respective update server, users must first provide the necessary update information from the SERIES 64-IPM device.
        This can be obtained via `Retrieve update information request`.

        More details on the update steps including update server endpoints are available in the `Update Server API` documentation.

        Parameters
        ----------
        metadata : typing.Optional[str]
            Metadata string returned by Update Server endpoint `{{updateServerURL}}/update`.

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
        client.update_service.update_prepare_post(
            metadata="verylongmetadatastring",
        )
        """
        _response = self._raw_client.update_prepare_post(metadata=metadata, request_options=request_options)
        return _response.data


class AsyncUpdateServiceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUpdateServiceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUpdateServiceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUpdateServiceClient
        """
        return self._raw_client

    async def services_cert_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> Certificate:
        """
        Retrieve certificate signing request from device.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Certificate
            Accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.update_service.services_cert_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.services_cert_get(request_options=request_options)
        return _response.data

    async def services_cert_post(
        self, *, cert: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Add a new device certificate.

        Parameters
        ----------
        cert : typing.Optional[str]
            Certificate TODO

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
            await client.update_service.services_cert_post(
                cert="example_cert_string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.services_cert_post(cert=cert, request_options=request_options)
        return _response.data

    async def update_config_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UpdateConfigGetResponse:
        """
        This request is used to obtain the necessary information of the update configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateConfigGetResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.update_service.update_config_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_config_get(request_options=request_options)
        return _response.data

    async def update_config_put(self, *, request_options: typing.Optional[RequestOptions] = None) -> ResponseItem:
        """
        This request is used to update the necessary information of the update configuration.

        Parameters
        ----------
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
            await client.update_service.update_config_put()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_config_put(request_options=request_options)
        return _response.data

    async def update_config_delete(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        This request is used to reset the update configuration.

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
            await client.update_service.update_config_delete()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_config_delete(request_options=request_options)
        return _response.data

    async def update_firmware_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FirmwareUpdateResponse:
        """
        This request is used to obtain the necessary information an update server requires to offer the binaries for the update.

        After obtaining meta data and the firmware binary image from the update server please continue with `Prepare an update` request.

        More details on the update steps including update server endpoints are available in the `Update Server API` documentation.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FirmwareUpdateResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.update_service.update_firmware_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_firmware_get(request_options=request_options)
        return _response.data

    async def update_firmware_post(
        self,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        This request is used to upload the binaries to perform an update of the SERIES 64-IPM firmware.
        Prior to this request, the SERIES 64-IPM device must be prepared via API: Prepare an update request

        The Content-Type must be set to `application/octet-stream`.
        > Chunked transfer encoding is currently not supported.


        Please select a file containing the binary data to update the SERIES 64-IPM from the update server.

        More details on the update steps including update server endpoints are available in the `Update Server API` documentation.

        Parameters
        ----------
        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            OK
        """
        _response = await self._raw_client.update_firmware_post(request=request, request_options=request_options)
        return _response.data

    async def update_prepare_post(
        self, *, metadata: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Prepares the update mechanism on the SERIES 64-IPM device.

        Contains a json string with meta information originating from the respective update server. This data is used on the SERIES 64-IPM to prepare the update mechanism.

        To obtain the meta data information from the respective update server, users must first provide the necessary update information from the SERIES 64-IPM device.
        This can be obtained via `Retrieve update information request`.

        More details on the update steps including update server endpoints are available in the `Update Server API` documentation.

        Parameters
        ----------
        metadata : typing.Optional[str]
            Metadata string returned by Update Server endpoint `{{updateServerURL}}/update`.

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
            await client.update_service.update_prepare_post(
                metadata="verylongmetadatastring",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_prepare_post(metadata=metadata, request_options=request_options)
        return _response.data
