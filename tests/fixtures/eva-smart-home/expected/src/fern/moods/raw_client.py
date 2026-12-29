

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.action_response import ActionResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMoodsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_mood(
        self,
        home_id: str,
        *,
        name: str,
        device_ids: typing.Sequence[str],
        mood_id: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        name : str

        device_ids : typing.Sequence[str]

        mood_id : typing.Optional[str]

        icon : typing.Optional[str]

        room_id : typing.Optional[str]

        group_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/moods",
            method="POST",
            json={
                "moodId": mood_id,
                "name": name,
                "icon": icon,
                "roomId": room_id,
                "deviceIds": device_ids,
                "groupIds": group_ids,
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
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def delete_mood(
        self, home_id: str, mood_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ActionResponse]:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id : str
            Eva mood identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/moods/{encode_path_param(mood_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def update_mood(
        self,
        home_id: str,
        mood_id_: str,
        *,
        name: str,
        device_ids: typing.Sequence[str],
        mood_id: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionResponse]:
        """
        Observed edit route used by the Eva app. Read the current home first,
        preserve the complete mood object, change only the intended fields,
        and send JSON with PATCH. A successful response is normally HTTP 202
        and may contain an actionId; it is asynchronous, so GET the home again
        before treating the edit as persisted. The body changes mood metadata
        and membership, while the observed value-persistence flow is to set
        live device attributes first and then send this complete mood object.
        A tested CTM Lyng dimmer retained its current on and dimLevel values on
        a later activation. The server-side snapshot format is not returned by
        this API and is not an official contract.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id_ : str
            Eva mood identifier.

        name : str

        device_ids : typing.Sequence[str]

        mood_id : typing.Optional[str]

        icon : typing.Optional[str]

        room_id : typing.Optional[str]

        group_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/moods/{encode_path_param(mood_id_)}",
            method="PATCH",
            json={
                "moodId": mood_id,
                "name": name,
                "icon": icon,
                "roomId": room_id,
                "deviceIds": device_ids,
                "groupIds": group_ids,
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
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def activate_mood(
        self, home_id: str, mood_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ActionResponse]:
        """
        Apply an existing saved mood. Activation is separate from editing:
        PATCH the mood first, verify it with GET /homes/{homeId}, then POST
        this route. The current integration exposes this operation as a Home
        Assistant scene.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id : str
            Eva mood identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/moods/{encode_path_param(mood_id)}/activate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def create_room_mood(
        self,
        home_id: str,
        room_id_: str,
        *,
        name: str,
        device_ids: typing.Sequence[str],
        mood_id: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        room_id_ : str
            Eva room identifier.

        name : str

        device_ids : typing.Sequence[str]

        mood_id : typing.Optional[str]

        icon : typing.Optional[str]

        room_id : typing.Optional[str]

        group_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/rooms/{encode_path_param(room_id_)}/moods",
            method="POST",
            json={
                "moodId": mood_id,
                "name": name,
                "icon": icon,
                "roomId": room_id,
                "deviceIds": device_ids,
                "groupIds": group_ids,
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
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    def remove_device_from_mood(
        self, home_id: str, mood_id: str, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id : str
            Eva mood identifier.

        device_id : str
            Eva device identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/moods/{encode_path_param(mood_id)}/devices/{encode_path_param(device_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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


class AsyncRawMoodsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_mood(
        self,
        home_id: str,
        *,
        name: str,
        device_ids: typing.Sequence[str],
        mood_id: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        name : str

        device_ids : typing.Sequence[str]

        mood_id : typing.Optional[str]

        icon : typing.Optional[str]

        room_id : typing.Optional[str]

        group_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/moods",
            method="POST",
            json={
                "moodId": mood_id,
                "name": name,
                "icon": icon,
                "roomId": room_id,
                "deviceIds": device_ids,
                "groupIds": group_ids,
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
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def delete_mood(
        self, home_id: str, mood_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id : str
            Eva mood identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/moods/{encode_path_param(mood_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def update_mood(
        self,
        home_id: str,
        mood_id_: str,
        *,
        name: str,
        device_ids: typing.Sequence[str],
        mood_id: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Observed edit route used by the Eva app. Read the current home first,
        preserve the complete mood object, change only the intended fields,
        and send JSON with PATCH. A successful response is normally HTTP 202
        and may contain an actionId; it is asynchronous, so GET the home again
        before treating the edit as persisted. The body changes mood metadata
        and membership, while the observed value-persistence flow is to set
        live device attributes first and then send this complete mood object.
        A tested CTM Lyng dimmer retained its current on and dimLevel values on
        a later activation. The server-side snapshot format is not returned by
        this API and is not an official contract.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id_ : str
            Eva mood identifier.

        name : str

        device_ids : typing.Sequence[str]

        mood_id : typing.Optional[str]

        icon : typing.Optional[str]

        room_id : typing.Optional[str]

        group_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/moods/{encode_path_param(mood_id_)}",
            method="PATCH",
            json={
                "moodId": mood_id,
                "name": name,
                "icon": icon,
                "roomId": room_id,
                "deviceIds": device_ids,
                "groupIds": group_ids,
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
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def activate_mood(
        self, home_id: str, mood_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Apply an existing saved mood. Activation is separate from editing:
        PATCH the mood first, verify it with GET /homes/{homeId}, then POST
        this route. The current integration exposes this operation as a Home
        Assistant scene.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id : str
            Eva mood identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/moods/{encode_path_param(mood_id)}/activate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def create_room_mood(
        self,
        home_id: str,
        room_id_: str,
        *,
        name: str,
        device_ids: typing.Sequence[str],
        mood_id: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        room_id: typing.Optional[str] = OMIT,
        group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        room_id_ : str
            Eva room identifier.

        name : str

        device_ids : typing.Sequence[str]

        mood_id : typing.Optional[str]

        icon : typing.Optional[str]

        room_id : typing.Optional[str]

        group_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/rooms/{encode_path_param(room_id_)}/moods",
            method="POST",
            json={
                "moodId": mood_id,
                "name": name,
                "icon": icon,
                "roomId": room_id,
                "deviceIds": device_ids,
                "groupIds": group_ids,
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
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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

    async def remove_device_from_mood(
        self, home_id: str, mood_id: str, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ActionResponse]:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        mood_id : str
            Eva mood identifier.

        device_id : str
            Eva device identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActionResponse]
            Accepted for asynchronous processing.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"homes/{encode_path_param(home_id)}/moods/{encode_path_param(mood_id)}/devices/{encode_path_param(device_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActionResponse,
                    parse_obj_as(
                        type_=ActionResponse,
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
