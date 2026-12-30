

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.get_alert_market_configuration_alert_system_user_id_response import (
    GetAlertMarketConfigurationAlertSystemUserIdResponse,
)
from pydantic import ValidationError


class RawMarketClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def retrieve_market_data_configuration_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetAlertMarketConfigurationAlertSystemUserIdResponse]:
        """
        Retrieves default publishing information for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetAlertMarketConfigurationAlertSystemUserIdResponse]
            A JSON document that conforms to the market-data-configuration schema.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alert/market/configuration/{encode_path_param(alert_system)}/{encode_path_param(user_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAlertMarketConfigurationAlertSystemUserIdResponse,
                    parse_obj_as(
                        type_=GetAlertMarketConfigurationAlertSystemUserIdResponse,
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


class AsyncRawMarketClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def retrieve_market_data_configuration_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetAlertMarketConfigurationAlertSystemUserIdResponse]:
        """
        Retrieves default publishing information for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetAlertMarketConfigurationAlertSystemUserIdResponse]
            A JSON document that conforms to the market-data-configuration schema.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alert/market/configuration/{encode_path_param(alert_system)}/{encode_path_param(user_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAlertMarketConfigurationAlertSystemUserIdResponse,
                    parse_obj_as(
                        type_=GetAlertMarketConfigurationAlertSystemUserIdResponse,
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
