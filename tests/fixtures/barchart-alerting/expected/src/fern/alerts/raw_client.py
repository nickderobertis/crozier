

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.alert import Alert
from ..types.internal_server_error_body import InternalServerErrorBody
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from .types.post_alerts_request_conditions_item import PostAlertsRequestConditionsItem
from .types.post_alerts_request_publishers_item import PostAlertsRequestPublishersItem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAlertsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_alert(
        self,
        *,
        user_id: str,
        alert_system: str,
        conditions: typing.Sequence[PostAlertsRequestConditionsItem],
        name: typing.Optional[str] = OMIT,
        alert_behavior: typing.Optional[str] = OMIT,
        alert_type: typing.Optional[str] = OMIT,
        user_notes: typing.Optional[str] = OMIT,
        publishers: typing.Optional[typing.Sequence[PostAlertsRequestPublishersItem]] = OMIT,
        schedules: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Alert]:
        """
        Creates a new alert.

        Parameters
        ----------
        user_id : str

        alert_system : str

        conditions : typing.Sequence[PostAlertsRequestConditionsItem]

        name : typing.Optional[str]

        alert_behavior : typing.Optional[str]

        alert_type : typing.Optional[str]

        user_notes : typing.Optional[str]

        publishers : typing.Optional[typing.Sequence[PostAlertsRequestPublishersItem]]

        schedules : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Alert]
            A JSON document, conforming to the alert schema, representing the newly created alert.
        """
        _response = self._client_wrapper.httpx_client.request(
            "alerts",
            method="POST",
            json={
                "name": name,
                "user_id": user_id,
                "alert_behavior": alert_behavior,
                "alert_system": alert_system,
                "alert_type": alert_type,
                "user_notes": user_notes,
                "conditions": convert_and_respect_annotation_metadata(
                    object_=conditions, annotation=typing.Sequence[PostAlertsRequestConditionsItem], direction="write"
                ),
                "publishers": convert_and_respect_annotation_metadata(
                    object_=publishers, annotation=typing.Sequence[PostAlertsRequestPublishersItem], direction="write"
                ),
                "schedules": schedules,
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
                    Alert,
                    parse_obj_as(
                        type_=Alert,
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
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def retrieve_alert(
        self, alert_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Alert]:
        """
        Retrieves an existing alert.

        Parameters
        ----------
        alert_id : str
            The UUID for the alert.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Alert]
            A JSON document, conforming to the alert schema, representing requested alert.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alerts/{encode_path_param(alert_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Alert,
                    parse_obj_as(
                        type_=Alert,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def start_stop_alert(
        self,
        alert_id_path_param: str,
        *,
        alert_id: typing.Optional[str] = OMIT,
        alert_state: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Alert]:
        """
        Starts or stops an alert.

        Parameters
        ----------
        alert_id_path_param : str
            The UUID for the alert

        alert_id : typing.Optional[str]

        alert_state : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Alert]
            A JSON document, conforming to the alert schema. The response will not be returned until the alert has started (or stopped).
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alerts/{encode_path_param(alert_id_path_param)}",
            method="PUT",
            json={
                "alert_id": alert_id,
                "alert_state": alert_state,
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
                    Alert,
                    parse_obj_as(
                        type_=Alert,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def delete_alert(
        self, alert_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Alert]:
        """
        Deletes an existing alert, stopping it, if necessary.

        Parameters
        ----------
        alert_id : str
            The UUID for the alert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Alert]
            A JSON document, conforming to the alert schema, representing the deleted alert.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alerts/{encode_path_param(alert_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Alert,
                    parse_obj_as(
                        type_=Alert,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def retrieve_alerts_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Alert]]:
        """
        Retrieves all alerts for a single user.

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
        HttpResponse[typing.List[Alert]]
            A JSON document, containing an array of alert objects.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alerts/users/{encode_path_param(alert_system)}/{encode_path_param(user_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Alert],
                    parse_obj_as(
                        type_=typing.List[Alert],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def start_stop_multiple_alerts_for_user(
        self,
        alert_system: str,
        user_id_path_param: str,
        *,
        alert_id: typing.Optional[str] = OMIT,
        alert_state: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Alert]]:
        """
        Starts or stops an zero to many alerts for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id_path_param : str
            The unique identifier of the user (in the :alert_system)

        alert_id : typing.Optional[str]

        alert_state : typing.Optional[str]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Alert]]
            A JSON document, containing an array of alert objects.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alerts/users/{encode_path_param(alert_system)}/{encode_path_param(user_id_path_param)}",
            method="PUT",
            json={
                "alert_id": alert_id,
                "alert_state": alert_state,
                "user_id": user_id,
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
                    typing.List[Alert],
                    parse_obj_as(
                        type_=typing.List[Alert],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def retrieve_alerts_by_remote_system_key(
        self,
        alert_system: str,
        user_id: str,
        alert_system_key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Alert]]:
        """
        Retrieves all alerts, for a single user, which have a specific "alert_system_key" property value.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        alert_system_key : str
            The key (specified by the remote system at creation) to match

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Alert]]
            A JSON document, containing an array of alert objects.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alerts/users/{encode_path_param(alert_system)}/{encode_path_param(user_id)}/{encode_path_param(alert_system_key)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Alert],
                    parse_obj_as(
                        type_=typing.List[Alert],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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


class AsyncRawAlertsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_alert(
        self,
        *,
        user_id: str,
        alert_system: str,
        conditions: typing.Sequence[PostAlertsRequestConditionsItem],
        name: typing.Optional[str] = OMIT,
        alert_behavior: typing.Optional[str] = OMIT,
        alert_type: typing.Optional[str] = OMIT,
        user_notes: typing.Optional[str] = OMIT,
        publishers: typing.Optional[typing.Sequence[PostAlertsRequestPublishersItem]] = OMIT,
        schedules: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Alert]:
        """
        Creates a new alert.

        Parameters
        ----------
        user_id : str

        alert_system : str

        conditions : typing.Sequence[PostAlertsRequestConditionsItem]

        name : typing.Optional[str]

        alert_behavior : typing.Optional[str]

        alert_type : typing.Optional[str]

        user_notes : typing.Optional[str]

        publishers : typing.Optional[typing.Sequence[PostAlertsRequestPublishersItem]]

        schedules : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Alert]
            A JSON document, conforming to the alert schema, representing the newly created alert.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "alerts",
            method="POST",
            json={
                "name": name,
                "user_id": user_id,
                "alert_behavior": alert_behavior,
                "alert_system": alert_system,
                "alert_type": alert_type,
                "user_notes": user_notes,
                "conditions": convert_and_respect_annotation_metadata(
                    object_=conditions, annotation=typing.Sequence[PostAlertsRequestConditionsItem], direction="write"
                ),
                "publishers": convert_and_respect_annotation_metadata(
                    object_=publishers, annotation=typing.Sequence[PostAlertsRequestPublishersItem], direction="write"
                ),
                "schedules": schedules,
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
                    Alert,
                    parse_obj_as(
                        type_=Alert,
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
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def retrieve_alert(
        self, alert_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Alert]:
        """
        Retrieves an existing alert.

        Parameters
        ----------
        alert_id : str
            The UUID for the alert.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Alert]
            A JSON document, conforming to the alert schema, representing requested alert.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alerts/{encode_path_param(alert_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Alert,
                    parse_obj_as(
                        type_=Alert,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def start_stop_alert(
        self,
        alert_id_path_param: str,
        *,
        alert_id: typing.Optional[str] = OMIT,
        alert_state: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Alert]:
        """
        Starts or stops an alert.

        Parameters
        ----------
        alert_id_path_param : str
            The UUID for the alert

        alert_id : typing.Optional[str]

        alert_state : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Alert]
            A JSON document, conforming to the alert schema. The response will not be returned until the alert has started (or stopped).
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alerts/{encode_path_param(alert_id_path_param)}",
            method="PUT",
            json={
                "alert_id": alert_id,
                "alert_state": alert_state,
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
                    Alert,
                    parse_obj_as(
                        type_=Alert,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def delete_alert(
        self, alert_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Alert]:
        """
        Deletes an existing alert, stopping it, if necessary.

        Parameters
        ----------
        alert_id : str
            The UUID for the alert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Alert]
            A JSON document, conforming to the alert schema, representing the deleted alert.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alerts/{encode_path_param(alert_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Alert,
                    parse_obj_as(
                        type_=Alert,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def retrieve_alerts_for_user(
        self, alert_system: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Alert]]:
        """
        Retrieves all alerts for a single user.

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
        AsyncHttpResponse[typing.List[Alert]]
            A JSON document, containing an array of alert objects.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alerts/users/{encode_path_param(alert_system)}/{encode_path_param(user_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Alert],
                    parse_obj_as(
                        type_=typing.List[Alert],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def start_stop_multiple_alerts_for_user(
        self,
        alert_system: str,
        user_id_path_param: str,
        *,
        alert_id: typing.Optional[str] = OMIT,
        alert_state: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Alert]]:
        """
        Starts or stops an zero to many alerts for a single user.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id_path_param : str
            The unique identifier of the user (in the :alert_system)

        alert_id : typing.Optional[str]

        alert_state : typing.Optional[str]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Alert]]
            A JSON document, containing an array of alert objects.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alerts/users/{encode_path_param(alert_system)}/{encode_path_param(user_id_path_param)}",
            method="PUT",
            json={
                "alert_id": alert_id,
                "alert_state": alert_state,
                "user_id": user_id,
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
                    typing.List[Alert],
                    parse_obj_as(
                        type_=typing.List[Alert],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def retrieve_alerts_by_remote_system_key(
        self,
        alert_system: str,
        user_id: str,
        alert_system_key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Alert]]:
        """
        Retrieves all alerts, for a single user, which have a specific "alert_system_key" property value.

        Parameters
        ----------
        alert_system : str
            The name of the user's system (e.g. "barchart.com" or "grains.com")

        user_id : str
            The unique identifier of the user (in the :alert_system)

        alert_system_key : str
            The key (specified by the remote system at creation) to match

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Alert]]
            A JSON document, containing an array of alert objects.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alerts/users/{encode_path_param(alert_system)}/{encode_path_param(user_id)}/{encode_path_param(alert_system_key)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Alert],
                    parse_obj_as(
                        type_=typing.List[Alert],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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
