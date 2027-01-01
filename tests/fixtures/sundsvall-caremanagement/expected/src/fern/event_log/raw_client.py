

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..types.bad_request_error_body import BadRequestErrorBody
from ..types.errand_event_count import ErrandEventCount
from ..types.errand_event_entry import ErrandEventEntry
from ..types.problem import Problem
from pydantic import ValidationError


class RawEventLogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list5(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        action: typing.Optional[str] = None,
        actor: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        include_reads: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ErrandEventEntry]]:
        """
        Optionally filter by action (READ/CREATE/UPDATE/DELETE), actor (the X-Sent-By value, e.g. an AD account) and source (HTTP access log or EVENT change log). Set includeReads=false for a clean 'what changed' timeline without the read noise.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        action : typing.Optional[str]

        actor : typing.Optional[str]

        source : typing.Optional[str]

        include_reads : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ErrandEventEntry]]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/events",
            method="GET",
            params={
                "action": action,
                "actor": actor,
                "source": source,
                "includeReads": include_reads,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ErrandEventEntry],
                    parse_obj_as(
                        type_=typing.List[ErrandEventEntry],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def count1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        action: typing.Optional[str] = None,
        actor: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        include_reads: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ErrandEventCount]:
        """
        Honours the same filters as the list. With the defaults this is the total event count; set includeReads=false for the 'what changed' count without the read noise. Not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        action : typing.Optional[str]

        actor : typing.Optional[str]

        source : typing.Optional[str]

        include_reads : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ErrandEventCount]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/events/count",
            method="GET",
            params={
                "action": action,
                "actor": actor,
                "source": source,
                "includeReads": include_reads,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ErrandEventCount,
                    parse_obj_as(
                        type_=ErrandEventCount,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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


class AsyncRawEventLogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list5(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        action: typing.Optional[str] = None,
        actor: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        include_reads: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ErrandEventEntry]]:
        """
        Optionally filter by action (READ/CREATE/UPDATE/DELETE), actor (the X-Sent-By value, e.g. an AD account) and source (HTTP access log or EVENT change log). Set includeReads=false for a clean 'what changed' timeline without the read noise.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        action : typing.Optional[str]

        actor : typing.Optional[str]

        source : typing.Optional[str]

        include_reads : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ErrandEventEntry]]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/events",
            method="GET",
            params={
                "action": action,
                "actor": actor,
                "source": source,
                "includeReads": include_reads,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ErrandEventEntry],
                    parse_obj_as(
                        type_=typing.List[ErrandEventEntry],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def count1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        action: typing.Optional[str] = None,
        actor: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        include_reads: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ErrandEventCount]:
        """
        Honours the same filters as the list. With the defaults this is the total event count; set includeReads=false for the 'what changed' count without the read noise. Not recorded in the event log.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        action : typing.Optional[str]

        actor : typing.Optional[str]

        source : typing.Optional[str]

        include_reads : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ErrandEventCount]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/events/count",
            method="GET",
            params={
                "action": action,
                "actor": actor,
                "source": source,
                "includeReads": include_reads,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ErrandEventCount,
                    parse_obj_as(
                        type_=ErrandEventCount,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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
