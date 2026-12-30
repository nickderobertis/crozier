

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.unauthorized_error import UnauthorizedError
from ..types.trigger import Trigger
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTriggersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def retrieve_an_alert_trigger_status(
        self, alert_id: str, trigger_date: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Trigger]]:
        """
        Retrieves a single alert trigger status.

        Parameters
        ----------
        alert_id : str
            The alert identifier

        trigger_date : str
            The timestamp of the alert trigger.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Trigger]]
            A JSON document containing an array of alert trigger status objects. The array will contain zero or one items.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alert/triggers/{encode_path_param(alert_id)}/{encode_path_param(trigger_date)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Trigger],
                    parse_obj_as(
                        type_=typing.List[Trigger],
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

    def updates_an_alert_trigger_statuses(
        self,
        alert_system: str,
        user_id: str,
        *,
        trigger_status: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Trigger]:
        """
        Updates specific alert trigger statuses.

        Parameters
        ----------
        alert_system : str
            The alert system.

        user_id : str
            The user id.

        trigger_status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Trigger]
            A JSON document, conforming to the alert trigger status.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alert/triggers/users/{encode_path_param(alert_system)}/{encode_path_param(user_id)}",
            method="PUT",
            json={
                "trigger_status": trigger_status,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Trigger,
                    parse_obj_as(
                        type_=Trigger,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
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

    def retrieve_alert_trigger_statuses(
        self,
        alert_system: str,
        user_id: str,
        *,
        trigger_date: typing.Optional[str] = None,
        trigger_status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Trigger]]:
        """
        Retrieves a list of alerts trigger statuses.

        Parameters
        ----------
        alert_system : str
            The alert system.

        user_id : str
            The user id.

        trigger_date : typing.Optional[str]
            Gets alert trigger statuses after this date

        trigger_status : typing.Optional[str]
            Gets triggers with this status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Trigger]]
            A JSON document containing an array of alert trigger statuses
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alert/triggers/users/{encode_path_param(alert_system)}/{encode_path_param(user_id)}",
            method="GET",
            params={
                "trigger_date": trigger_date,
                "trigger_status": trigger_status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Trigger],
                    parse_obj_as(
                        type_=typing.List[Trigger],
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


class AsyncRawTriggersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def retrieve_an_alert_trigger_status(
        self, alert_id: str, trigger_date: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Trigger]]:
        """
        Retrieves a single alert trigger status.

        Parameters
        ----------
        alert_id : str
            The alert identifier

        trigger_date : str
            The timestamp of the alert trigger.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Trigger]]
            A JSON document containing an array of alert trigger status objects. The array will contain zero or one items.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alert/triggers/{encode_path_param(alert_id)}/{encode_path_param(trigger_date)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Trigger],
                    parse_obj_as(
                        type_=typing.List[Trigger],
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

    async def updates_an_alert_trigger_statuses(
        self,
        alert_system: str,
        user_id: str,
        *,
        trigger_status: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Trigger]:
        """
        Updates specific alert trigger statuses.

        Parameters
        ----------
        alert_system : str
            The alert system.

        user_id : str
            The user id.

        trigger_status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Trigger]
            A JSON document, conforming to the alert trigger status.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alert/triggers/users/{encode_path_param(alert_system)}/{encode_path_param(user_id)}",
            method="PUT",
            json={
                "trigger_status": trigger_status,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Trigger,
                    parse_obj_as(
                        type_=Trigger,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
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

    async def retrieve_alert_trigger_statuses(
        self,
        alert_system: str,
        user_id: str,
        *,
        trigger_date: typing.Optional[str] = None,
        trigger_status: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Trigger]]:
        """
        Retrieves a list of alerts trigger statuses.

        Parameters
        ----------
        alert_system : str
            The alert system.

        user_id : str
            The user id.

        trigger_date : typing.Optional[str]
            Gets alert trigger statuses after this date

        trigger_status : typing.Optional[str]
            Gets triggers with this status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Trigger]]
            A JSON document containing an array of alert trigger statuses
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alert/triggers/users/{encode_path_param(alert_system)}/{encode_path_param(user_id)}",
            method="GET",
            params={
                "trigger_date": trigger_date,
                "trigger_status": trigger_status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Trigger],
                    parse_obj_as(
                        type_=typing.List[Trigger],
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
