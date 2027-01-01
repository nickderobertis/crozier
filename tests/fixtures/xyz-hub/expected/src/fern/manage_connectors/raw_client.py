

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
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.connector_config import ConnectorConfig
from ..types.connector_config_connection_settings import ConnectorConfigConnectionSettings
from ..types.connector_config_default_event_types_item import ConnectorConfigDefaultEventTypesItem
from ..types.connector_config_remote_function import ConnectorConfigRemoteFunction
from ..types.error import Error
from ..types.remote_function_config import RemoteFunctionConfig
from ..types.storage_capabilities import StorageCapabilities
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawManageConnectorsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_connectors(
        self,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ConnectorConfig]]:
        """
        Lists the connectors, which the current authenticated user has access to.

        Parameters
        ----------
        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Only query selected resources by id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ConnectorConfig]]
            The list of connectors
        """
        _response = self._client_wrapper.httpx_client.request(
            "connectors",
            method="GET",
            params={
                "id": id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ConnectorConfig],
                    parse_obj_as(
                        type_=typing.List[ConnectorConfig],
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def post_connector(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        skip_auto_disable: typing.Optional[bool] = OMIT,
        trusted: typing.Optional[bool] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        capabilities: typing.Optional[StorageCapabilities] = OMIT,
        remote_functions: typing.Optional[typing.Dict[str, RemoteFunctionConfig]] = OMIT,
        remote_function: typing.Optional[ConnectorConfigRemoteFunction] = OMIT,
        connection_settings: typing.Optional[ConnectorConfigConnectionSettings] = OMIT,
        default_event_types: typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]] = OMIT,
        contact_emails: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ConnectorConfig]:
        """
        Creates a new connector.

        Parameters
        ----------
        id : typing.Optional[str]
            The unique identifier of the connector.

        active : typing.Optional[bool]
            Whether this connector is activated. If this flag is set to false, no connector client will be available for it. That means no requests can be performed to the connector.

        skip_auto_disable : typing.Optional[bool]
            Whether to skip the automatic disabling of this connector even when being not healthy.

        trusted : typing.Optional[bool]
            Whether the connector is a trusted connector. Trusted connectors will receive more information than normal connectors.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Arbitrary parameters to be provided to the remote function with the event.

        capabilities : typing.Optional[StorageCapabilities]

        remote_functions : typing.Optional[typing.Dict[str, RemoteFunctionConfig]]
            A map with Cluster-IDs as keys (cluster-id-1 & cluster-id-1) and a 'RemoteFunctionConfig' as value.

        remote_function : typing.Optional[ConnectorConfigRemoteFunction]
            This property has been deprecated, please use remoteFunctions instead.

        connection_settings : typing.Optional[ConnectorConfigConnectionSettings]
            The connection and throttling settings.

        default_event_types : typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]]
            The default event types to register the connector for. Can be overridden in the space definition by the owner. The value of one individual array element is a composition of the event type and the phase, separated by a dot. For example \\"ModifySpaceEvent\\" as the event type plus "." plus "response" as phase.

        contact_emails : typing.Optional[typing.Sequence[str]]
            A list of email addresses of responsible owners for this connector. These email addresses will be used to send potential health warnings and other notifications.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ConnectorConfig]
            The connector
        """
        _response = self._client_wrapper.httpx_client.request(
            "connectors",
            method="POST",
            json={
                "id": id,
                "active": active,
                "skipAutoDisable": skip_auto_disable,
                "trusted": trusted,
                "params": params,
                "capabilities": convert_and_respect_annotation_metadata(
                    object_=capabilities, annotation=StorageCapabilities, direction="write"
                ),
                "remoteFunctions": convert_and_respect_annotation_metadata(
                    object_=remote_functions, annotation=typing.Dict[str, RemoteFunctionConfig], direction="write"
                ),
                "remoteFunction": convert_and_respect_annotation_metadata(
                    object_=remote_function, annotation=ConnectorConfigRemoteFunction, direction="write"
                ),
                "connectionSettings": convert_and_respect_annotation_metadata(
                    object_=connection_settings, annotation=ConnectorConfigConnectionSettings, direction="write"
                ),
                "defaultEventTypes": default_event_types,
                "contactEmails": contact_emails,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConnectorConfig,
                    parse_obj_as(
                        type_=ConnectorConfig,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_connector(
        self, connector_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ConnectorConfig]:
        """
        Returns the connector definition

        Parameters
        ----------
        connector_id : str
            The unique identifier of the connector.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ConnectorConfig]
            The connector
        """
        _response = self._client_wrapper.httpx_client.request(
            f"connectors/{encode_path_param(connector_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConnectorConfig,
                    parse_obj_as(
                        type_=ConnectorConfig,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_connector(
        self, connector_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ConnectorConfig]:
        """
        Deletes a connector configuration.

        Parameters
        ----------
        connector_id : str
            The unique identifier of the connector.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ConnectorConfig]
            The connector
        """
        _response = self._client_wrapper.httpx_client.request(
            f"connectors/{encode_path_param(connector_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConnectorConfig,
                    parse_obj_as(
                        type_=ConnectorConfig,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def patch_connector(
        self,
        connector_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        skip_auto_disable: typing.Optional[bool] = OMIT,
        trusted: typing.Optional[bool] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        capabilities: typing.Optional[StorageCapabilities] = OMIT,
        remote_functions: typing.Optional[typing.Dict[str, RemoteFunctionConfig]] = OMIT,
        remote_function: typing.Optional[ConnectorConfigRemoteFunction] = OMIT,
        connection_settings: typing.Optional[ConnectorConfigConnectionSettings] = OMIT,
        default_event_types: typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]] = OMIT,
        contact_emails: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ConnectorConfig]:
        """
        Updates a connector.

        Parameters
        ----------
        connector_id : str
            The unique identifier of the connector.

        id : typing.Optional[str]
            The unique identifier of the connector.

        active : typing.Optional[bool]
            Whether this connector is activated. If this flag is set to false, no connector client will be available for it. That means no requests can be performed to the connector.

        skip_auto_disable : typing.Optional[bool]
            Whether to skip the automatic disabling of this connector even when being not healthy.

        trusted : typing.Optional[bool]
            Whether the connector is a trusted connector. Trusted connectors will receive more information than normal connectors.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Arbitrary parameters to be provided to the remote function with the event.

        capabilities : typing.Optional[StorageCapabilities]

        remote_functions : typing.Optional[typing.Dict[str, RemoteFunctionConfig]]
            A map with Cluster-IDs as keys (cluster-id-1 & cluster-id-1) and a 'RemoteFunctionConfig' as value.

        remote_function : typing.Optional[ConnectorConfigRemoteFunction]
            This property has been deprecated, please use remoteFunctions instead.

        connection_settings : typing.Optional[ConnectorConfigConnectionSettings]
            The connection and throttling settings.

        default_event_types : typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]]
            The default event types to register the connector for. Can be overridden in the space definition by the owner. The value of one individual array element is a composition of the event type and the phase, separated by a dot. For example \\"ModifySpaceEvent\\" as the event type plus "." plus "response" as phase.

        contact_emails : typing.Optional[typing.Sequence[str]]
            A list of email addresses of responsible owners for this connector. These email addresses will be used to send potential health warnings and other notifications.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ConnectorConfig]
            The connector
        """
        _response = self._client_wrapper.httpx_client.request(
            f"connectors/{encode_path_param(connector_id)}",
            method="PATCH",
            json={
                "id": id,
                "active": active,
                "skipAutoDisable": skip_auto_disable,
                "trusted": trusted,
                "params": params,
                "capabilities": convert_and_respect_annotation_metadata(
                    object_=capabilities, annotation=StorageCapabilities, direction="write"
                ),
                "remoteFunctions": convert_and_respect_annotation_metadata(
                    object_=remote_functions, annotation=typing.Dict[str, RemoteFunctionConfig], direction="write"
                ),
                "remoteFunction": convert_and_respect_annotation_metadata(
                    object_=remote_function, annotation=ConnectorConfigRemoteFunction, direction="write"
                ),
                "connectionSettings": convert_and_respect_annotation_metadata(
                    object_=connection_settings, annotation=ConnectorConfigConnectionSettings, direction="write"
                ),
                "defaultEventTypes": default_event_types,
                "contactEmails": contact_emails,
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
                    ConnectorConfig,
                    parse_obj_as(
                        type_=ConnectorConfig,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawManageConnectorsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_connectors(
        self,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ConnectorConfig]]:
        """
        Lists the connectors, which the current authenticated user has access to.

        Parameters
        ----------
        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Only query selected resources by id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ConnectorConfig]]
            The list of connectors
        """
        _response = await self._client_wrapper.httpx_client.request(
            "connectors",
            method="GET",
            params={
                "id": id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ConnectorConfig],
                    parse_obj_as(
                        type_=typing.List[ConnectorConfig],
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def post_connector(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        skip_auto_disable: typing.Optional[bool] = OMIT,
        trusted: typing.Optional[bool] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        capabilities: typing.Optional[StorageCapabilities] = OMIT,
        remote_functions: typing.Optional[typing.Dict[str, RemoteFunctionConfig]] = OMIT,
        remote_function: typing.Optional[ConnectorConfigRemoteFunction] = OMIT,
        connection_settings: typing.Optional[ConnectorConfigConnectionSettings] = OMIT,
        default_event_types: typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]] = OMIT,
        contact_emails: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ConnectorConfig]:
        """
        Creates a new connector.

        Parameters
        ----------
        id : typing.Optional[str]
            The unique identifier of the connector.

        active : typing.Optional[bool]
            Whether this connector is activated. If this flag is set to false, no connector client will be available for it. That means no requests can be performed to the connector.

        skip_auto_disable : typing.Optional[bool]
            Whether to skip the automatic disabling of this connector even when being not healthy.

        trusted : typing.Optional[bool]
            Whether the connector is a trusted connector. Trusted connectors will receive more information than normal connectors.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Arbitrary parameters to be provided to the remote function with the event.

        capabilities : typing.Optional[StorageCapabilities]

        remote_functions : typing.Optional[typing.Dict[str, RemoteFunctionConfig]]
            A map with Cluster-IDs as keys (cluster-id-1 & cluster-id-1) and a 'RemoteFunctionConfig' as value.

        remote_function : typing.Optional[ConnectorConfigRemoteFunction]
            This property has been deprecated, please use remoteFunctions instead.

        connection_settings : typing.Optional[ConnectorConfigConnectionSettings]
            The connection and throttling settings.

        default_event_types : typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]]
            The default event types to register the connector for. Can be overridden in the space definition by the owner. The value of one individual array element is a composition of the event type and the phase, separated by a dot. For example \\"ModifySpaceEvent\\" as the event type plus "." plus "response" as phase.

        contact_emails : typing.Optional[typing.Sequence[str]]
            A list of email addresses of responsible owners for this connector. These email addresses will be used to send potential health warnings and other notifications.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ConnectorConfig]
            The connector
        """
        _response = await self._client_wrapper.httpx_client.request(
            "connectors",
            method="POST",
            json={
                "id": id,
                "active": active,
                "skipAutoDisable": skip_auto_disable,
                "trusted": trusted,
                "params": params,
                "capabilities": convert_and_respect_annotation_metadata(
                    object_=capabilities, annotation=StorageCapabilities, direction="write"
                ),
                "remoteFunctions": convert_and_respect_annotation_metadata(
                    object_=remote_functions, annotation=typing.Dict[str, RemoteFunctionConfig], direction="write"
                ),
                "remoteFunction": convert_and_respect_annotation_metadata(
                    object_=remote_function, annotation=ConnectorConfigRemoteFunction, direction="write"
                ),
                "connectionSettings": convert_and_respect_annotation_metadata(
                    object_=connection_settings, annotation=ConnectorConfigConnectionSettings, direction="write"
                ),
                "defaultEventTypes": default_event_types,
                "contactEmails": contact_emails,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConnectorConfig,
                    parse_obj_as(
                        type_=ConnectorConfig,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_connector(
        self, connector_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ConnectorConfig]:
        """
        Returns the connector definition

        Parameters
        ----------
        connector_id : str
            The unique identifier of the connector.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ConnectorConfig]
            The connector
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"connectors/{encode_path_param(connector_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConnectorConfig,
                    parse_obj_as(
                        type_=ConnectorConfig,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_connector(
        self, connector_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ConnectorConfig]:
        """
        Deletes a connector configuration.

        Parameters
        ----------
        connector_id : str
            The unique identifier of the connector.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ConnectorConfig]
            The connector
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"connectors/{encode_path_param(connector_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConnectorConfig,
                    parse_obj_as(
                        type_=ConnectorConfig,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def patch_connector(
        self,
        connector_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        active: typing.Optional[bool] = OMIT,
        skip_auto_disable: typing.Optional[bool] = OMIT,
        trusted: typing.Optional[bool] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        capabilities: typing.Optional[StorageCapabilities] = OMIT,
        remote_functions: typing.Optional[typing.Dict[str, RemoteFunctionConfig]] = OMIT,
        remote_function: typing.Optional[ConnectorConfigRemoteFunction] = OMIT,
        connection_settings: typing.Optional[ConnectorConfigConnectionSettings] = OMIT,
        default_event_types: typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]] = OMIT,
        contact_emails: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ConnectorConfig]:
        """
        Updates a connector.

        Parameters
        ----------
        connector_id : str
            The unique identifier of the connector.

        id : typing.Optional[str]
            The unique identifier of the connector.

        active : typing.Optional[bool]
            Whether this connector is activated. If this flag is set to false, no connector client will be available for it. That means no requests can be performed to the connector.

        skip_auto_disable : typing.Optional[bool]
            Whether to skip the automatic disabling of this connector even when being not healthy.

        trusted : typing.Optional[bool]
            Whether the connector is a trusted connector. Trusted connectors will receive more information than normal connectors.

        params : typing.Optional[typing.Dict[str, typing.Any]]
            Arbitrary parameters to be provided to the remote function with the event.

        capabilities : typing.Optional[StorageCapabilities]

        remote_functions : typing.Optional[typing.Dict[str, RemoteFunctionConfig]]
            A map with Cluster-IDs as keys (cluster-id-1 & cluster-id-1) and a 'RemoteFunctionConfig' as value.

        remote_function : typing.Optional[ConnectorConfigRemoteFunction]
            This property has been deprecated, please use remoteFunctions instead.

        connection_settings : typing.Optional[ConnectorConfigConnectionSettings]
            The connection and throttling settings.

        default_event_types : typing.Optional[typing.Sequence[ConnectorConfigDefaultEventTypesItem]]
            The default event types to register the connector for. Can be overridden in the space definition by the owner. The value of one individual array element is a composition of the event type and the phase, separated by a dot. For example \\"ModifySpaceEvent\\" as the event type plus "." plus "response" as phase.

        contact_emails : typing.Optional[typing.Sequence[str]]
            A list of email addresses of responsible owners for this connector. These email addresses will be used to send potential health warnings and other notifications.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ConnectorConfig]
            The connector
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"connectors/{encode_path_param(connector_id)}",
            method="PATCH",
            json={
                "id": id,
                "active": active,
                "skipAutoDisable": skip_auto_disable,
                "trusted": trusted,
                "params": params,
                "capabilities": convert_and_respect_annotation_metadata(
                    object_=capabilities, annotation=StorageCapabilities, direction="write"
                ),
                "remoteFunctions": convert_and_respect_annotation_metadata(
                    object_=remote_functions, annotation=typing.Dict[str, RemoteFunctionConfig], direction="write"
                ),
                "remoteFunction": convert_and_respect_annotation_metadata(
                    object_=remote_function, annotation=ConnectorConfigRemoteFunction, direction="write"
                ),
                "connectionSettings": convert_and_respect_annotation_metadata(
                    object_=connection_settings, annotation=ConnectorConfigConnectionSettings, direction="write"
                ),
                "defaultEventTypes": default_event_types,
                "contactEmails": contact_emails,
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
                    ConnectorConfig,
                    parse_obj_as(
                        type_=ConnectorConfig,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
