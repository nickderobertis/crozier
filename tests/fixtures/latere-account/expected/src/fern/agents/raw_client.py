

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.applied_agent import AppliedAgent
from ..types.error import Error
from pydantic import ValidationError


class RawAgentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def apply_managed_agent(
        self,
        id: str,
        *,
        latere_time_zone: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AppliedAgent]:
        """
        Makes the caller's copy of the managed agent `id` exist in the context the token names and carry the live version, then answers it. The copy is an agent of the Agents API named `id`, which a product then starts sessions of with `POST /v1/agents/sessions` and `"agent": id`. A missing copy is created, and a copy the platform manages is brought to the live version; an agent of that name the caller made themselves is never changed. The platform applies the copy with the caller's own token, so the Agents API decides it as the caller. A session keeps the version it started with. In the caller's personal context the apply also gives the person, once, the Always on item Tidy memory, which tidies their memory at night in the time zone `Latere-Time-Zone` names; a person who deletes it is not given it again. The body is empty.

        Parameters
        ----------
        id : str
            The managed agent's id, which is also the copy's name, such as `latere-chat`.

        latere_time_zone : typing.Optional[str]
            The person's time zone, an IANA name such as `Europe/Berlin`, which the Always on items Latere gives them run in. Absent, or a name that is not one, is UTC. An item given in UTC because the call that gave it named no zone moves to the zone a later call names, unless the person changed it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AppliedAgent]
            The copy, at the live version.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/account/agents/{encode_path_param(id)}",
            method="PUT",
            headers={
                "Latere-Time-Zone": str(latere_time_zone) if latere_time_zone is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AppliedAgent,
                    parse_obj_as(
                        type_=AppliedAgent,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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


class AsyncRawAgentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def apply_managed_agent(
        self,
        id: str,
        *,
        latere_time_zone: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AppliedAgent]:
        """
        Makes the caller's copy of the managed agent `id` exist in the context the token names and carry the live version, then answers it. The copy is an agent of the Agents API named `id`, which a product then starts sessions of with `POST /v1/agents/sessions` and `"agent": id`. A missing copy is created, and a copy the platform manages is brought to the live version; an agent of that name the caller made themselves is never changed. The platform applies the copy with the caller's own token, so the Agents API decides it as the caller. A session keeps the version it started with. In the caller's personal context the apply also gives the person, once, the Always on item Tidy memory, which tidies their memory at night in the time zone `Latere-Time-Zone` names; a person who deletes it is not given it again. The body is empty.

        Parameters
        ----------
        id : str
            The managed agent's id, which is also the copy's name, such as `latere-chat`.

        latere_time_zone : typing.Optional[str]
            The person's time zone, an IANA name such as `Europe/Berlin`, which the Always on items Latere gives them run in. Absent, or a name that is not one, is UTC. An item given in UTC because the call that gave it named no zone moves to the zone a later call names, unless the person changed it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AppliedAgent]
            The copy, at the live version.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/account/agents/{encode_path_param(id)}",
            method="PUT",
            headers={
                "Latere-Time-Zone": str(latere_time_zone) if latere_time_zone is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AppliedAgent,
                    parse_obj_as(
                        type_=AppliedAgent,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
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
