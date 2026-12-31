

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.break_configurations_for_date import BreakConfigurationsForDate
from pydantic import ValidationError


class RawTimeBreaksConfigurationsForDatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_break_configurations_from_a_employee_in_a_date_range(
        self,
        *,
        start_at: typing.Optional[str] = None,
        end_at: typing.Optional[str] = None,
        employee_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[BreakConfigurationsForDate]]:
        """
        List all the posible break configurations to be used optionally in the break start

        Parameters
        ----------
        start_at : typing.Optional[str]

        end_at : typing.Optional[str]

        employee_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[BreakConfigurationsForDate]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/break_configurations_for_dates",
            method="GET",
            params={
                "start_at": start_at,
                "end_at": end_at,
                "employee_id": employee_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[BreakConfigurationsForDate],
                    parse_obj_as(
                        type_=typing.List[BreakConfigurationsForDate],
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


class AsyncRawTimeBreaksConfigurationsForDatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_break_configurations_from_a_employee_in_a_date_range(
        self,
        *,
        start_at: typing.Optional[str] = None,
        end_at: typing.Optional[str] = None,
        employee_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[BreakConfigurationsForDate]]:
        """
        List all the posible break configurations to be used optionally in the break start

        Parameters
        ----------
        start_at : typing.Optional[str]

        end_at : typing.Optional[str]

        employee_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[BreakConfigurationsForDate]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/break_configurations_for_dates",
            method="GET",
            params={
                "start_at": start_at,
                "end_at": end_at,
                "employee_id": employee_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[BreakConfigurationsForDate],
                    parse_obj_as(
                        type_=typing.List[BreakConfigurationsForDate],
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
