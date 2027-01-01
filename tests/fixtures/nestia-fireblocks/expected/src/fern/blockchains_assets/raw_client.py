

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.asset_type_response import AssetTypeResponse
from ..types.estimated_network_fee_response import EstimatedNetworkFeeResponse
from ..types.validate_address_response import ValidateAddressResponse
from pydantic import ValidationError


class RawBlockchainsAssetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_all_asset_types_supported_by_fireblocks(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AssetTypeResponse]]:
        """
        Returns all asset types supported by Fireblocks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AssetTypeResponse]]
            A Transaction object
        """
        _response = self._client_wrapper.httpx_client.request(
            "supported_assets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetTypeResponse],
                    parse_obj_as(
                        type_=typing.List[AssetTypeResponse],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def estimate_the_required_fee_for_an_asset(
        self, *, asset_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EstimatedNetworkFeeResponse]:
        """
        Gets the estimated required fee for an asset. For UTXO based assets, the response will contain the suggested fee per byte, for ETH/ETC based assets, the suggested gas price, and for XRP/XLM, the transaction fee.

        Parameters
        ----------
        asset_id : str
            The asset for which to estimate the fee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EstimatedNetworkFeeResponse]
            Estimated fees response
        """
        _response = self._client_wrapper.httpx_client.request(
            "estimate_network_fee",
            method="GET",
            params={
                "assetId": asset_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EstimatedNetworkFeeResponse,
                    parse_obj_as(
                        type_=EstimatedNetworkFeeResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def validate_destination_address(
        self, asset_id: str, address: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ValidateAddressResponse]:
        """
        Checks if an address is valid (for XRP, DOT, XLM, and EOS).

        Parameters
        ----------
        asset_id : str
            The asset of the address

        address : str
            The address to validate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ValidateAddressResponse]
            An Transaction object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"transactions/validate_address/{encode_path_param(asset_id)}/{encode_path_param(address)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ValidateAddressResponse,
                    parse_obj_as(
                        type_=ValidateAddressResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawBlockchainsAssetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_all_asset_types_supported_by_fireblocks(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AssetTypeResponse]]:
        """
        Returns all asset types supported by Fireblocks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AssetTypeResponse]]
            A Transaction object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "supported_assets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetTypeResponse],
                    parse_obj_as(
                        type_=typing.List[AssetTypeResponse],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def estimate_the_required_fee_for_an_asset(
        self, *, asset_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EstimatedNetworkFeeResponse]:
        """
        Gets the estimated required fee for an asset. For UTXO based assets, the response will contain the suggested fee per byte, for ETH/ETC based assets, the suggested gas price, and for XRP/XLM, the transaction fee.

        Parameters
        ----------
        asset_id : str
            The asset for which to estimate the fee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EstimatedNetworkFeeResponse]
            Estimated fees response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "estimate_network_fee",
            method="GET",
            params={
                "assetId": asset_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EstimatedNetworkFeeResponse,
                    parse_obj_as(
                        type_=EstimatedNetworkFeeResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def validate_destination_address(
        self, asset_id: str, address: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ValidateAddressResponse]:
        """
        Checks if an address is valid (for XRP, DOT, XLM, and EOS).

        Parameters
        ----------
        asset_id : str
            The asset of the address

        address : str
            The address to validate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ValidateAddressResponse]
            An Transaction object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"transactions/validate_address/{encode_path_param(asset_id)}/{encode_path_param(address)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ValidateAddressResponse,
                    parse_obj_as(
                        type_=ValidateAddressResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
