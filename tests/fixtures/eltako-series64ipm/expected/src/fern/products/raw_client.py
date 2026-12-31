

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.unauthorized_error import UnauthorizedError
from ..types.products import Products
from ..types.response_item import ResponseItem
from pydantic import ValidationError


class RawProductsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Products]:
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
        HttpResponse[Products]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "products",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Products,
                    parse_obj_as(
                        type_=Products,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawProductsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get(self, *, request_options: typing.Optional[RequestOptions] = None) -> AsyncHttpResponse[Products]:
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
        AsyncHttpResponse[Products]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "products",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Products,
                    parse_obj_as(
                        type_=Products,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseItem,
                        parse_obj_as(
                            type_=ResponseItem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
