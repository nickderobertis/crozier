

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.internal_server_error import InternalServerError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.dfsp import Dfsp
from ..types.dfsp_update import DfspUpdate
from ..types.dfsps_connectivity_status_response import DfspsConnectivityStatusResponse
from ..types.object_created_response import ObjectCreatedResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDfspConfigClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_dfs_ps(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[typing.List[Dfsp]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Dfsp]]
            List of DFSPs
        """
        _response = self._client_wrapper.httpx_client.request(
            "dfsps",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Dfsp],
                    parse_obj_as(
                        type_=typing.List[Dfsp],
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

    def create_dfsp(
        self,
        *,
        dfsp_id: str,
        name: str,
        monetary_zone_id: typing.Optional[str] = OMIT,
        fxp_currencies: typing.Optional[typing.Sequence[str]] = OMIT,
        is_proxy: typing.Optional[bool] = OMIT,
        security_group: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ObjectCreatedResponse]:
        """
        Creates an entry to store DFSP related info

        Returns the newly created object's id

        Parameters
        ----------
        dfsp_id : str
            DFSP identifier on Hub

        name : str
            Informal name

        monetary_zone_id : typing.Optional[str]
            The monetary Zone

        fxp_currencies : typing.Optional[typing.Sequence[str]]
            List of FX currencies

        is_proxy : typing.Optional[bool]
            Proxy flag

        security_group : typing.Optional[str]
            OAuth role/group owner

        email : typing.Optional[str]
            DFSP operator email address for sending invitation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ObjectCreatedResponse]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            "dfsps",
            method="POST",
            json={
                "dfspId": dfsp_id,
                "name": name,
                "monetaryZoneId": monetary_zone_id,
                "fxpCurrencies": fxp_currencies,
                "isProxy": is_proxy,
                "securityGroup": security_group,
                "email": email,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObjectCreatedResponse,
                    parse_obj_as(
                        type_=ObjectCreatedResponse,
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

    def handle_get_dfsps_states_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DfspsConnectivityStatusResponse]:
        """
        Returns connectivity status including ping status and state status information for all DFSPs.
        Combines data from dfsps table (pingStatus, lastUpdatedPingStatusAt) with dfsp_states_status table.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DfspsConnectivityStatusResponse]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            "dfsps/states-status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DfspsConnectivityStatusResponse,
                    parse_obj_as(
                        type_=DfspsConnectivityStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def update_dfsp(
        self,
        dfsp_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        monetary_zone_id: typing.Optional[str] = OMIT,
        is_proxy: typing.Optional[bool] = OMIT,
        security_group: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DfspUpdate]:
        """
        Updates DFSP related info

        Parameters
        ----------
        dfsp_id : str
            ID of dfsp

        name : typing.Optional[str]
            Informal name

        monetary_zone_id : typing.Optional[str]
            The monetary Zone

        is_proxy : typing.Optional[bool]
            Proxy flag

        security_group : typing.Optional[str]
            DFSP Security group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DfspUpdate]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}",
            method="PUT",
            json={
                "name": name,
                "monetaryZoneId": monetary_zone_id,
                "isProxy": is_proxy,
                "securityGroup": security_group,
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
                    DfspUpdate,
                    parse_obj_as(
                        type_=DfspUpdate,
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


class AsyncRawDfspConfigClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_dfs_ps(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Dfsp]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Dfsp]]
            List of DFSPs
        """
        _response = await self._client_wrapper.httpx_client.request(
            "dfsps",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Dfsp],
                    parse_obj_as(
                        type_=typing.List[Dfsp],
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

    async def create_dfsp(
        self,
        *,
        dfsp_id: str,
        name: str,
        monetary_zone_id: typing.Optional[str] = OMIT,
        fxp_currencies: typing.Optional[typing.Sequence[str]] = OMIT,
        is_proxy: typing.Optional[bool] = OMIT,
        security_group: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ObjectCreatedResponse]:
        """
        Creates an entry to store DFSP related info

        Returns the newly created object's id

        Parameters
        ----------
        dfsp_id : str
            DFSP identifier on Hub

        name : str
            Informal name

        monetary_zone_id : typing.Optional[str]
            The monetary Zone

        fxp_currencies : typing.Optional[typing.Sequence[str]]
            List of FX currencies

        is_proxy : typing.Optional[bool]
            Proxy flag

        security_group : typing.Optional[str]
            OAuth role/group owner

        email : typing.Optional[str]
            DFSP operator email address for sending invitation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ObjectCreatedResponse]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            "dfsps",
            method="POST",
            json={
                "dfspId": dfsp_id,
                "name": name,
                "monetaryZoneId": monetary_zone_id,
                "fxpCurrencies": fxp_currencies,
                "isProxy": is_proxy,
                "securityGroup": security_group,
                "email": email,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObjectCreatedResponse,
                    parse_obj_as(
                        type_=ObjectCreatedResponse,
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

    async def handle_get_dfsps_states_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DfspsConnectivityStatusResponse]:
        """
        Returns connectivity status including ping status and state status information for all DFSPs.
        Combines data from dfsps table (pingStatus, lastUpdatedPingStatusAt) with dfsp_states_status table.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DfspsConnectivityStatusResponse]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            "dfsps/states-status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DfspsConnectivityStatusResponse,
                    parse_obj_as(
                        type_=DfspsConnectivityStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def update_dfsp(
        self,
        dfsp_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        monetary_zone_id: typing.Optional[str] = OMIT,
        is_proxy: typing.Optional[bool] = OMIT,
        security_group: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DfspUpdate]:
        """
        Updates DFSP related info

        Parameters
        ----------
        dfsp_id : str
            ID of dfsp

        name : typing.Optional[str]
            Informal name

        monetary_zone_id : typing.Optional[str]
            The monetary Zone

        is_proxy : typing.Optional[bool]
            Proxy flag

        security_group : typing.Optional[str]
            DFSP Security group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DfspUpdate]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}",
            method="PUT",
            json={
                "name": name,
                "monetaryZoneId": monetary_zone_id,
                "isProxy": is_proxy,
                "securityGroup": security_group,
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
                    DfspUpdate,
                    parse_obj_as(
                        type_=DfspUpdate,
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
