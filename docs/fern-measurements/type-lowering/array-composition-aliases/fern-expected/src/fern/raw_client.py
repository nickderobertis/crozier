

import typing
from json.decoder import JSONDecodeError

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
from .core.serialization import convert_and_respect_annotation_metadata
from .types.boundary_ring import BoundaryRing
from .types.links import Links
from .types.route_line import RouteLine
from .types.sketch_line import SketchLine
from .types.trail import Trail
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_trail(
        self,
        *,
        route: RouteLine,
        boundary: typing.Optional[BoundaryRing] = OMIT,
        sketch: typing.Optional[SketchLine] = OMIT,
        links: typing.Optional[Links] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Trail]:
        """
        Parameters
        ----------
        route : RouteLine

        boundary : typing.Optional[BoundaryRing]

        sketch : typing.Optional[SketchLine]

        links : typing.Optional[Links]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Trail]
            The stored trail.
        """
        _response = self._client_wrapper.httpx_client.request(
            "trails",
            method="POST",
            json={
                "route": route,
                "boundary": boundary,
                "sketch": sketch,
                "links": convert_and_respect_annotation_metadata(object_=links, annotation=Links, direction="write"),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Trail,
                    parse_obj_as(
                        type_=Trail,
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


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_trail(
        self,
        *,
        route: RouteLine,
        boundary: typing.Optional[BoundaryRing] = OMIT,
        sketch: typing.Optional[SketchLine] = OMIT,
        links: typing.Optional[Links] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Trail]:
        """
        Parameters
        ----------
        route : RouteLine

        boundary : typing.Optional[BoundaryRing]

        sketch : typing.Optional[SketchLine]

        links : typing.Optional[Links]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Trail]
            The stored trail.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "trails",
            method="POST",
            json={
                "route": route,
                "boundary": boundary,
                "sketch": sketch,
                "links": convert_and_respect_annotation_metadata(object_=links, annotation=Links, direction="write"),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Trail,
                    parse_obj_as(
                        type_=Trail,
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
