

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.products import Products
from .raw_client import AsyncRawProductsClient, RawProductsClient


class ProductsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProductsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProductsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProductsClient
        """
        return self._raw_client

    def get(self, *, request_options: typing.Optional[RequestOptions] = None) -> Products:
        """
        Get structured meta data of all products that are supported on the SERIES 64-IPM.

        The retrieved data as well as the schema of the open source product database are versioned using the [Semantic Versioning scheme](https://semver.org/).

        ### Products DB

        The product database contains smart home products along with meta-data used to describe a product in conjunction with the SERIES 64-IPM REST API.
        This section includes all necessary information from the product database required to work with the SERIES 64-IPM device.
        Therefore it contains all necessary meta data around the devices, e.g. what the valid ranges of a characteristic are and what characteristics a certain product consist of.

        #### FeatureObject Schema

        Features are the grouped functions of a product.
        They are defined by a unique, readable name that describes a specific combination of characteristics providing a specific functionality of the product.

        #### CharacteristicObject Schema

        Characteristics are atomic data values that provide functionality in conjunction with other characteristics of a feature.
        They can be categorized into three groups.

        **Infos** are characteristics holding non editable meta-data.

        **Settings** are characteristics that can configure a specific product.

        **Functions** are characteristics that contain the core functionality of a product.

        Dependent on the type of a characteristic the characteristicObject can contain additional fields.

        Each enum object is always specified by their string representation (key) and the corresponding numeric value (index).
        Clients MUST provide the string representation (key) of a characteristic within a REST API request.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Products
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.products.get()
        """
        _response = self._raw_client.get(request_options=request_options)
        return _response.data


class AsyncProductsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProductsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProductsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProductsClient
        """
        return self._raw_client

    async def get(self, *, request_options: typing.Optional[RequestOptions] = None) -> Products:
        """
        Get structured meta data of all products that are supported on the SERIES 64-IPM.

        The retrieved data as well as the schema of the open source product database are versioned using the [Semantic Versioning scheme](https://semver.org/).

        ### Products DB

        The product database contains smart home products along with meta-data used to describe a product in conjunction with the SERIES 64-IPM REST API.
        This section includes all necessary information from the product database required to work with the SERIES 64-IPM device.
        Therefore it contains all necessary meta data around the devices, e.g. what the valid ranges of a characteristic are and what characteristics a certain product consist of.

        #### FeatureObject Schema

        Features are the grouped functions of a product.
        They are defined by a unique, readable name that describes a specific combination of characteristics providing a specific functionality of the product.

        #### CharacteristicObject Schema

        Characteristics are atomic data values that provide functionality in conjunction with other characteristics of a feature.
        They can be categorized into three groups.

        **Infos** are characteristics holding non editable meta-data.

        **Settings** are characteristics that can configure a specific product.

        **Functions** are characteristics that contain the core functionality of a product.

        Dependent on the type of a characteristic the characteristicObject can contain additional fields.

        Each enum object is always specified by their string representation (key) and the corresponding numeric value (index).
        Clients MUST provide the string representation (key) of a characteristic within a REST API request.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Products
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.products.get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get(request_options=request_options)
        return _response.data
