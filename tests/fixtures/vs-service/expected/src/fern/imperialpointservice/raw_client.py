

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
from ..types.imperialpoint_v1imperial_point import ImperialpointV1ImperialPoint
from ..types.imperialpoint_v1list_points_response import ImperialpointV1ListPointsResponse
from .types.imperial_point_service_update_point_request_bi_rate_per_hour import (
    ImperialPointServiceUpdatePointRequestBiRatePerHour,
)
from .types.imperialpoint_v1create_point_request_bi_rate_per_hour import ImperialpointV1CreatePointRequestBiRatePerHour
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawImperialpointserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def listpoints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ImperialpointV1ListPointsResponse]:
        """
        List all imperial points.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ImperialpointV1ListPointsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/imperial-points",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ImperialpointV1ListPointsResponse,
                    parse_obj_as(
                        type_=ImperialpointV1ListPointsResponse,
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

    def createpoint(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        bi_rate_per_hour: typing.Optional[ImperialpointV1CreatePointRequestBiRatePerHour] = OMIT,
        tree_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ImperialpointV1ImperialPoint]:
        """
        Create a new imperial point. Requires imperialpoint:write scope.

         Errors:
           - INVALID_ARGUMENT (400): missing name
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        bi_rate_per_hour : typing.Optional[ImperialpointV1CreatePointRequestBiRatePerHour]

        tree_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ImperialpointV1ImperialPoint]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/imperial-points",
            method="POST",
            json={
                "name": name,
                "description": description,
                "bi_rate_per_hour": convert_and_respect_annotation_metadata(
                    object_=bi_rate_per_hour,
                    annotation=ImperialpointV1CreatePointRequestBiRatePerHour,
                    direction="write",
                ),
                "tree_id": tree_id,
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
                    ImperialpointV1ImperialPoint,
                    parse_obj_as(
                        type_=ImperialpointV1ImperialPoint,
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

    def getpoint(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ImperialpointV1ImperialPoint]:
        """
        Get an imperial point by ID.

         Errors:
           - NOT_FOUND (404): point not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ImperialpointV1ImperialPoint]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/imperial-points/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ImperialpointV1ImperialPoint,
                    parse_obj_as(
                        type_=ImperialpointV1ImperialPoint,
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

    def updatepoint(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        bi_rate_per_hour: typing.Optional[ImperialPointServiceUpdatePointRequestBiRatePerHour] = OMIT,
        tree_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ImperialpointV1ImperialPoint]:
        """
        Update an imperial point config (name, description, bi_rate, tree_id).
         Requires imperialpoint:write scope.

         Errors:
           - NOT_FOUND (404): point not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        bi_rate_per_hour : typing.Optional[ImperialPointServiceUpdatePointRequestBiRatePerHour]

        tree_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ImperialpointV1ImperialPoint]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/imperial-points/{encode_path_param(id)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "bi_rate_per_hour": convert_and_respect_annotation_metadata(
                    object_=bi_rate_per_hour,
                    annotation=ImperialPointServiceUpdatePointRequestBiRatePerHour,
                    direction="write",
                ),
                "tree_id": tree_id,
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
                    ImperialpointV1ImperialPoint,
                    parse_obj_as(
                        type_=ImperialpointV1ImperialPoint,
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

    def releasecontrol(
        self, point_id_path_param: str, *, point_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ImperialpointV1ImperialPoint]:
        """
        Release control of an imperial point. Rolls back the last purchased node.
         Requires imperialpoint:write scope.

         Errors:
           - NOT_FOUND (404): point not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        point_id_path_param : str

        point_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ImperialpointV1ImperialPoint]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/imperial-points/{encode_path_param(point_id_path_param)}:release-control",
            method="POST",
            json={
                "point_id": point_id,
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
                    ImperialpointV1ImperialPoint,
                    parse_obj_as(
                        type_=ImperialpointV1ImperialPoint,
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

    def setcontrol(
        self,
        point_id_path_param: str,
        *,
        point_id: str,
        settlement_id: str,
        side: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ImperialpointV1ImperialPoint]:
        """
        Set which settlement controls an imperial point.
         If the point was previously controlled by the opposite side, the last
         purchased node in the point's tree is rolled back (no БИ refund).
         Requires imperialpoint:write scope.

         Errors:
           - NOT_FOUND (404): point or settlement not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - FAILED_PRECONDITION (412): side already controls 2 points
           - INTERNAL (500): database failure

        Parameters
        ----------
        point_id_path_param : str

        point_id : str

        settlement_id : str

        side : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ImperialpointV1ImperialPoint]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/imperial-points/{encode_path_param(point_id_path_param)}:set-control",
            method="POST",
            json={
                "point_id": point_id,
                "settlement_id": settlement_id,
                "side": side,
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
                    ImperialpointV1ImperialPoint,
                    parse_obj_as(
                        type_=ImperialpointV1ImperialPoint,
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


class AsyncRawImperialpointserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def listpoints(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ImperialpointV1ListPointsResponse]:
        """
        List all imperial points.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ImperialpointV1ListPointsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/imperial-points",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ImperialpointV1ListPointsResponse,
                    parse_obj_as(
                        type_=ImperialpointV1ListPointsResponse,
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

    async def createpoint(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        bi_rate_per_hour: typing.Optional[ImperialpointV1CreatePointRequestBiRatePerHour] = OMIT,
        tree_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ImperialpointV1ImperialPoint]:
        """
        Create a new imperial point. Requires imperialpoint:write scope.

         Errors:
           - INVALID_ARGUMENT (400): missing name
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        bi_rate_per_hour : typing.Optional[ImperialpointV1CreatePointRequestBiRatePerHour]

        tree_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ImperialpointV1ImperialPoint]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/imperial-points",
            method="POST",
            json={
                "name": name,
                "description": description,
                "bi_rate_per_hour": convert_and_respect_annotation_metadata(
                    object_=bi_rate_per_hour,
                    annotation=ImperialpointV1CreatePointRequestBiRatePerHour,
                    direction="write",
                ),
                "tree_id": tree_id,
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
                    ImperialpointV1ImperialPoint,
                    parse_obj_as(
                        type_=ImperialpointV1ImperialPoint,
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

    async def getpoint(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ImperialpointV1ImperialPoint]:
        """
        Get an imperial point by ID.

         Errors:
           - NOT_FOUND (404): point not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ImperialpointV1ImperialPoint]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/imperial-points/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ImperialpointV1ImperialPoint,
                    parse_obj_as(
                        type_=ImperialpointV1ImperialPoint,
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

    async def updatepoint(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        bi_rate_per_hour: typing.Optional[ImperialPointServiceUpdatePointRequestBiRatePerHour] = OMIT,
        tree_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ImperialpointV1ImperialPoint]:
        """
        Update an imperial point config (name, description, bi_rate, tree_id).
         Requires imperialpoint:write scope.

         Errors:
           - NOT_FOUND (404): point not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        bi_rate_per_hour : typing.Optional[ImperialPointServiceUpdatePointRequestBiRatePerHour]

        tree_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ImperialpointV1ImperialPoint]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/imperial-points/{encode_path_param(id)}",
            method="PATCH",
            json={
                "name": name,
                "description": description,
                "bi_rate_per_hour": convert_and_respect_annotation_metadata(
                    object_=bi_rate_per_hour,
                    annotation=ImperialPointServiceUpdatePointRequestBiRatePerHour,
                    direction="write",
                ),
                "tree_id": tree_id,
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
                    ImperialpointV1ImperialPoint,
                    parse_obj_as(
                        type_=ImperialpointV1ImperialPoint,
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

    async def releasecontrol(
        self, point_id_path_param: str, *, point_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ImperialpointV1ImperialPoint]:
        """
        Release control of an imperial point. Rolls back the last purchased node.
         Requires imperialpoint:write scope.

         Errors:
           - NOT_FOUND (404): point not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - INTERNAL (500): database failure

        Parameters
        ----------
        point_id_path_param : str

        point_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ImperialpointV1ImperialPoint]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/imperial-points/{encode_path_param(point_id_path_param)}:release-control",
            method="POST",
            json={
                "point_id": point_id,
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
                    ImperialpointV1ImperialPoint,
                    parse_obj_as(
                        type_=ImperialpointV1ImperialPoint,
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

    async def setcontrol(
        self,
        point_id_path_param: str,
        *,
        point_id: str,
        settlement_id: str,
        side: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ImperialpointV1ImperialPoint]:
        """
        Set which settlement controls an imperial point.
         If the point was previously controlled by the opposite side, the last
         purchased node in the point's tree is rolled back (no БИ refund).
         Requires imperialpoint:write scope.

         Errors:
           - NOT_FOUND (404): point or settlement not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): requires imperialpoint:write scope
           - FAILED_PRECONDITION (412): side already controls 2 points
           - INTERNAL (500): database failure

        Parameters
        ----------
        point_id_path_param : str

        point_id : str

        settlement_id : str

        side : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ImperialpointV1ImperialPoint]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/imperial-points/{encode_path_param(point_id_path_param)}:set-control",
            method="POST",
            json={
                "point_id": point_id,
                "settlement_id": settlement_id,
                "side": side,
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
                    ImperialpointV1ImperialPoint,
                    parse_obj_as(
                        type_=ImperialpointV1ImperialPoint,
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
