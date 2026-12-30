

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.company_settings import CompanySettings
from pydantic import ValidationError


class RawSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_company_settings(
        self, *, origin_request_id: str, timestamp: dt.datetime, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CompanySettings]:
        """
        Acquisition of company settings, marketing settings and promo code for invitations.
        Marketing settings can be configured in [UDS Business](https://admin.uds.app/admin/options/loyalty-program/bonus).

        Parameters
        ----------
        origin_request_id : str
            Query identifier (UUID).

        timestamp : dt.datetime
            Timestamp in ISO8601 date format.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CompanySettings]
            Settings.
        """
        _response = self._client_wrapper.httpx_client.request(
            "settings",
            method="GET",
            headers={
                "X-Origin-Request-Id": str(origin_request_id) if origin_request_id is not None else None,
                "X-Timestamp": str(timestamp) if timestamp is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CompanySettings,
                    parse_obj_as(
                        type_=CompanySettings,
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


class AsyncRawSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_company_settings(
        self, *, origin_request_id: str, timestamp: dt.datetime, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CompanySettings]:
        """
        Acquisition of company settings, marketing settings and promo code for invitations.
        Marketing settings can be configured in [UDS Business](https://admin.uds.app/admin/options/loyalty-program/bonus).

        Parameters
        ----------
        origin_request_id : str
            Query identifier (UUID).

        timestamp : dt.datetime
            Timestamp in ISO8601 date format.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CompanySettings]
            Settings.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "settings",
            method="GET",
            headers={
                "X-Origin-Request-Id": str(origin_request_id) if origin_request_id is not None else None,
                "X-Timestamp": str(timestamp) if timestamp is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CompanySettings,
                    parse_obj_as(
                        type_=CompanySettings,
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
