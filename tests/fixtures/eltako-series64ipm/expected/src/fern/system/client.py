

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.infos_object import InfosObject
from ..types.product_object import ProductObject
from ..types.response_item import ResponseItem
from .raw_client import AsyncRawSystemClient, RawSystemClient
from .types.system_get_response import SystemGetResponse
from .types.system_put_response import SystemPutResponse


OMIT = typing.cast(typing.Any, ...)


class SystemClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSystemClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSystemClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSystemClient
        """
        return self._raw_client

    def get(self, *, request_options: typing.Optional[RequestOptions] = None) -> SystemGetResponse:
        """
        Get system information about the device.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemGetResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.system.get()
        """
        _response = self._raw_client.get(request_options=request_options)
        return _response.data

    def put(
        self,
        *,
        infos: typing.Optional[InfosObject] = OMIT,
        product: typing.Optional[ProductObject] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SystemPutResponse:
        """
        Changes all writeable fields of the system structure

        > Currently only the product.productName field is writeable. All other fields have to be added as well.

        Successful requests will return the same response as the `Get system information` request.

        Parameters
        ----------
        infos : typing.Optional[InfosObject]

        product : typing.Optional[ProductObject]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemPutResponse
            OK

        Examples
        --------
        from fern import FernApi, InfosObject, ManufacturerObject, ProductObject

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.system.put(
            infos=InfosObject(
                software_version="1.16.0-alpha.0",
            ),
            product=ProductObject(
                manufacturer=ManufacturerObject(
                    name="Eltako",
                    website="https://www.eltako.com/",
                ),
                product_guid="b7580625-4e9f-473b-afe4-29e0c073744a",
                product_name="EUD64-Kitchen",
                product_type="ELTAKO-EUD64NPN-IPM",
                serial_number="akpxrf9guk",
            ),
        )
        """
        _response = self._raw_client.put(infos=infos, product=product, request_options=request_options)
        return _response.data

    def delete(self, *, request_options: typing.Optional[RequestOptions] = None) -> ResponseItem:
        """
        Perform a factory reset.

        **This will delete all user defined data from the device and cannot be undone!**

        > A successful factory reset is indicated via beep signal (3x short and 3x long) after the device has rebooted. This procedure might take some time.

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
        client.system.delete()
        """
        _response = self._raw_client.delete(request_options=request_options)
        return _response.data


class AsyncSystemClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSystemClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSystemClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSystemClient
        """
        return self._raw_client

    async def get(self, *, request_options: typing.Optional[RequestOptions] = None) -> SystemGetResponse:
        """
        Get system information about the device.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemGetResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.system.get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get(request_options=request_options)
        return _response.data

    async def put(
        self,
        *,
        infos: typing.Optional[InfosObject] = OMIT,
        product: typing.Optional[ProductObject] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SystemPutResponse:
        """
        Changes all writeable fields of the system structure

        > Currently only the product.productName field is writeable. All other fields have to be added as well.

        Successful requests will return the same response as the `Get system information` request.

        Parameters
        ----------
        infos : typing.Optional[InfosObject]

        product : typing.Optional[ProductObject]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemPutResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, InfosObject, ManufacturerObject, ProductObject

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.system.put(
                infos=InfosObject(
                    software_version="1.16.0-alpha.0",
                ),
                product=ProductObject(
                    manufacturer=ManufacturerObject(
                        name="Eltako",
                        website="https://www.eltako.com/",
                    ),
                    product_guid="b7580625-4e9f-473b-afe4-29e0c073744a",
                    product_name="EUD64-Kitchen",
                    product_type="ELTAKO-EUD64NPN-IPM",
                    serial_number="akpxrf9guk",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put(infos=infos, product=product, request_options=request_options)
        return _response.data

    async def delete(self, *, request_options: typing.Optional[RequestOptions] = None) -> ResponseItem:
        """
        Perform a factory reset.

        **This will delete all user defined data from the device and cannot be undone!**

        > A successful factory reset is indicated via beep signal (3x short and 3x long) after the device has rebooted. This procedure might take some time.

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
            await client.system.delete()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(request_options=request_options)
        return _response.data
