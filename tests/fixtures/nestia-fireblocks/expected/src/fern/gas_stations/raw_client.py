

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.gas_station_properties_response import GasStationPropertiesResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawGasStationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_gas_station_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GasStationPropertiesResponse]:
        """
        Returns gas station settings and ETH balance.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GasStationPropertiesResponse]
            Gas Station properties
        """
        _response = self._client_wrapper.httpx_client.request(
            "gas_station",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GasStationPropertiesResponse,
                    parse_obj_as(
                        type_=GasStationPropertiesResponse,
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

    def get_gas_station_settings_by_asset(
        self, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GasStationPropertiesResponse]:
        """
        Returns gas station settings and balances for a requested asset.

        Parameters
        ----------
        asset_id : str
            The ID of the asset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GasStationPropertiesResponse]
            Gas Station properties
        """
        _response = self._client_wrapper.httpx_client.request(
            f"gas_station/{encode_path_param(asset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GasStationPropertiesResponse,
                    parse_obj_as(
                        type_=GasStationPropertiesResponse,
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

    def edit_gas_station_settings(
        self,
        *,
        gas_threshold: typing.Optional[str] = OMIT,
        gas_cap: typing.Optional[str] = OMIT,
        max_gas_price: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Configures gas station settings for ETH.

        Parameters
        ----------
        gas_threshold : typing.Optional[str]

        gas_cap : typing.Optional[str]

        max_gas_price : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "gas_station/configuration",
            method="PUT",
            json={
                "gasThreshold": gas_threshold,
                "gasCap": gas_cap,
                "maxGasPrice": max_gas_price,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def edit_gas_station_settings_for_an_asset(
        self,
        asset_id: str,
        *,
        gas_threshold: typing.Optional[str] = OMIT,
        gas_cap: typing.Optional[str] = OMIT,
        max_gas_price: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Configures gas station settings for a requested asset.

        Parameters
        ----------
        asset_id : str
            The ID of the asset

        gas_threshold : typing.Optional[str]

        gas_cap : typing.Optional[str]

        max_gas_price : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"gas_station/configuration/{encode_path_param(asset_id)}",
            method="PUT",
            json={
                "gasThreshold": gas_threshold,
                "gasCap": gas_cap,
                "maxGasPrice": max_gas_price,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawGasStationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_gas_station_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GasStationPropertiesResponse]:
        """
        Returns gas station settings and ETH balance.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GasStationPropertiesResponse]
            Gas Station properties
        """
        _response = await self._client_wrapper.httpx_client.request(
            "gas_station",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GasStationPropertiesResponse,
                    parse_obj_as(
                        type_=GasStationPropertiesResponse,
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

    async def get_gas_station_settings_by_asset(
        self, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GasStationPropertiesResponse]:
        """
        Returns gas station settings and balances for a requested asset.

        Parameters
        ----------
        asset_id : str
            The ID of the asset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GasStationPropertiesResponse]
            Gas Station properties
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"gas_station/{encode_path_param(asset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GasStationPropertiesResponse,
                    parse_obj_as(
                        type_=GasStationPropertiesResponse,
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

    async def edit_gas_station_settings(
        self,
        *,
        gas_threshold: typing.Optional[str] = OMIT,
        gas_cap: typing.Optional[str] = OMIT,
        max_gas_price: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Configures gas station settings for ETH.

        Parameters
        ----------
        gas_threshold : typing.Optional[str]

        gas_cap : typing.Optional[str]

        max_gas_price : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "gas_station/configuration",
            method="PUT",
            json={
                "gasThreshold": gas_threshold,
                "gasCap": gas_cap,
                "maxGasPrice": max_gas_price,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def edit_gas_station_settings_for_an_asset(
        self,
        asset_id: str,
        *,
        gas_threshold: typing.Optional[str] = OMIT,
        gas_cap: typing.Optional[str] = OMIT,
        max_gas_price: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Configures gas station settings for a requested asset.

        Parameters
        ----------
        asset_id : str
            The ID of the asset

        gas_threshold : typing.Optional[str]

        gas_cap : typing.Optional[str]

        max_gas_price : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"gas_station/configuration/{encode_path_param(asset_id)}",
            method="PUT",
            json={
                "gasThreshold": gas_threshold,
                "gasCap": gas_cap,
                "maxGasPrice": max_gas_price,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
