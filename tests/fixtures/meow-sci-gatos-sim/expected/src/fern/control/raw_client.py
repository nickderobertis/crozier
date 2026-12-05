

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.gateway_timeout_error import GatewayTimeoutError
from ..errors.not_found_error import NotFoundError
from ..errors.not_implemented_error import NotImplementedError
from ..types.action_key import ActionKey
from ..types.error import Error
from .types.submit_command_response import SubmitCommandResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawControlClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def submit_command(
        self,
        *,
        vessel_id: str,
        action: ActionKey,
        ordinal: typing.Optional[int] = OMIT,
        value: typing.Optional[float] = OMIT,
        values: typing.Optional[typing.Sequence[float]] = OMIT,
        token: typing.Optional[str] = OMIT,
        aux: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SubmitCommandResponse]:
        """
        The single write endpoint for every action. The body is a `SimCommand`. The call is
        synchronous: it submits the command to the game-thread queue and waits for the outcome
        (subject to the configured command timeout). `debug.*` actions require the debug namespace to
        be enabled in config, else `403 EACCES`.

        Parameters
        ----------
        vessel_id : str
            Target vehicle id. `vessel` is accepted as an alias key.

        action : ActionKey

        ordinal : typing.Optional[int]
            Module instance index, or `-1` for a vessel-level action.

        value : typing.Optional[float]
            Scalar argument — a `0`/`1` flag, a `0..1` fraction, an unbounded number, or a trigger token (conventionally `1`).

        values : typing.Optional[typing.Sequence[float]]
            Vector argument (e.g. `attitude_target` quaternion `[x,y,z,w]`, `color` `[r,g,b]`, `teleport` `[x,y,z,vx,vy,vz]`, `impulse` `[x,y,z]`).

        token : typing.Optional[str]
            Symbolic-token argument (e.g. an `attitude_mode`/`attitude_frame` name, a `camera.focus`/`control_vessel` target id, the audio clip/channel target, or the `debug.impulse` frame keyword `cci`/`body` — omit for `cci`).

        aux : typing.Optional[str]
            Secondary symbolic argument — `audio.play` uses it for the caller-chosen channel `id=` (omit for an auto `#N` id); `debug.impulse` for the unit keyword `ns`/`dv` (omit for `ns`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SubmitCommandResponse]
            The command succeeded.
        """
        _response = self._client_wrapper.httpx_client.request(
            "command",
            method="POST",
            json={
                "vessel_id": vessel_id,
                "action": action,
                "ordinal": ordinal,
                "value": value,
                "values": values,
                "token": token,
                "aux": aux,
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
                    SubmitCommandResponse,
                    parse_obj_as(
                        type_=SubmitCommandResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 501:
                raise NotImplementedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 504:
                raise GatewayTimeoutError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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


class AsyncRawControlClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def submit_command(
        self,
        *,
        vessel_id: str,
        action: ActionKey,
        ordinal: typing.Optional[int] = OMIT,
        value: typing.Optional[float] = OMIT,
        values: typing.Optional[typing.Sequence[float]] = OMIT,
        token: typing.Optional[str] = OMIT,
        aux: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SubmitCommandResponse]:
        """
        The single write endpoint for every action. The body is a `SimCommand`. The call is
        synchronous: it submits the command to the game-thread queue and waits for the outcome
        (subject to the configured command timeout). `debug.*` actions require the debug namespace to
        be enabled in config, else `403 EACCES`.

        Parameters
        ----------
        vessel_id : str
            Target vehicle id. `vessel` is accepted as an alias key.

        action : ActionKey

        ordinal : typing.Optional[int]
            Module instance index, or `-1` for a vessel-level action.

        value : typing.Optional[float]
            Scalar argument — a `0`/`1` flag, a `0..1` fraction, an unbounded number, or a trigger token (conventionally `1`).

        values : typing.Optional[typing.Sequence[float]]
            Vector argument (e.g. `attitude_target` quaternion `[x,y,z,w]`, `color` `[r,g,b]`, `teleport` `[x,y,z,vx,vy,vz]`, `impulse` `[x,y,z]`).

        token : typing.Optional[str]
            Symbolic-token argument (e.g. an `attitude_mode`/`attitude_frame` name, a `camera.focus`/`control_vessel` target id, the audio clip/channel target, or the `debug.impulse` frame keyword `cci`/`body` — omit for `cci`).

        aux : typing.Optional[str]
            Secondary symbolic argument — `audio.play` uses it for the caller-chosen channel `id=` (omit for an auto `#N` id); `debug.impulse` for the unit keyword `ns`/`dv` (omit for `ns`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SubmitCommandResponse]
            The command succeeded.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "command",
            method="POST",
            json={
                "vessel_id": vessel_id,
                "action": action,
                "ordinal": ordinal,
                "value": value,
                "values": values,
                "token": token,
                "aux": aux,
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
                    SubmitCommandResponse,
                    parse_obj_as(
                        type_=SubmitCommandResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 501:
                raise NotImplementedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 504:
                raise GatewayTimeoutError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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
