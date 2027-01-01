

import datetime as dt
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
from ..errors.gateway_timeout_error import GatewayTimeoutError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.not_implemented_error import NotImplementedError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..types.device import Device
from ..types.device_posture_attributes import DevicePostureAttributes
from ..types.device_routes import DeviceRoutes
from ..types.error import Error
from .types.batch_update_custom_device_posture_attributes_request_nodes_value_value import (
    BatchUpdateCustomDevicePostureAttributesRequestNodesValueValue,
)
from .types.get_device_request_fields import GetDeviceRequestFields
from .types.list_tailnet_devices_request_fields import ListTailnetDevicesRequestFields
from .types.list_tailnet_devices_response import ListTailnetDevicesResponse
from .types.set_custom_device_posture_attributes_request_value import SetCustomDevicePostureAttributesRequestValue
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDevicesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_tailnet_devices(
        self,
        tailnet: str,
        *,
        fields: typing.Optional[ListTailnetDevicesRequestFields] = None,
        field_value_filters: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListTailnetDevicesResponse]:
        """
        Lists the devices in a tailnet.

        OAuth Scope: `devices:core:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        fields : typing.Optional[ListTailnetDevicesRequestFields]
            Optionally controls whether the response returns **all** fields or only a predefined subset of fields.
            Currently, there are two supported options:

            - **`all`:** return all fields in the response
            - **`default`:** return the following fields
              - `addresses`
              - `id`
              - `nodeId`
              - `user`
              - `name`
              - `hostname`
              - `clientVersion`
              - `updateAvailable`
              - `os`
              - `created`
              - `connectedToControl`
              - `lastSeen`
              - `keyExpiryDisabled`
              - `expires`
              - `authorized`
              - `isExternal`
              - `machineKey`
              - `nodeKey`
              - `blocksIncomingConnections`
              - `tailnetLockKey`
              - `tailnetLockError`
              - `tags`
              - `isEphemeral`

            If the `fields` parameter is not supplied, then the default (limited fields) option is used.

        field_value_filters : typing.Optional[str]
            This endpoint supports server-side filtering of devices by specifying one
            or more filters in the form `<field>=<value>`. Fields must be a top-level
            device property - e.g. `isEphemeral`, `tags`, `hostname`, etc. Values are
            matched as _exact_ matches. Properties with simple types (strings, numbers,
            dates, etc) and lists are supported. Properties that are complex objects
            (e.g. `clientConnectivity`) are not supported. When multiple parameters are
            provided, the server performs a logical `AND` across all filter parameters
            before returning results. For example,
            `isEphemeral=true&tags=tag:prod&tags=tag:subnetrouter` would return devices
            where `isEphemeral` is `true` and `tags` contains both `tag:prod` and
            `tag:subnetrouter`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListTailnetDevicesResponse]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/devices",
            method="GET",
            params={
                "fields": fields,
                "<field>=<value> filters": field_value_filters,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListTailnetDevicesResponse,
                    parse_obj_as(
                        type_=ListTailnetDevicesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def batch_update_custom_device_posture_attributes(
        self,
        tailnet: str,
        *,
        nodes: typing.Optional[
            typing.Dict[
                str, typing.Dict[str, typing.Optional[BatchUpdateCustomDevicePostureAttributesRequestNodesValueValue]]
            ]
        ] = OMIT,
        comment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Optional[typing.Any]]:
        """
        Batch updates posture attributes across devices in a tailnet.

        This endpoint uses [JSON Merge Patch](https://datatracker.ietf.org/doc/html/rfc7396) semantics.
        Specifying `null` for an attribute will delete that attribute.

        Attributes must be in the `custom:` namespace.

        OAuth Scope: `devices:posture_attributes`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        nodes : typing.Optional[typing.Dict[str, typing.Dict[str, typing.Optional[BatchUpdateCustomDevicePostureAttributesRequestNodesValueValue]]]]
            A mapping of deviceId → posture attributes.

        comment : typing.Optional[str]
            An optional comment indicating why attributes are being set,
            which will be added to the audit log.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[typing.Any]]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/device-attributes",
            method="PATCH",
            json={
                "nodes": convert_and_respect_annotation_metadata(
                    object_=nodes,
                    annotation=typing.Dict[
                        str,
                        typing.Dict[
                            str, typing.Optional[BatchUpdateCustomDevicePostureAttributesRequestNodesValueValue]
                        ],
                    ],
                    direction="write",
                ),
                "comment": comment,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[typing.Any],
                    parse_obj_as(
                        type_=typing.Optional[typing.Any],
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_device(
        self,
        device_id: str,
        *,
        fields: typing.Optional[GetDeviceRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Device]:
        """
        Retrieve the details for the specified device.

        OAuth Scope: `devices:core:read`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        fields : typing.Optional[GetDeviceRequestFields]
            Optionally controls whether the response returns **all** fields or only a predefined subset of fields.
            Currently, there are two supported options:

            - **`all`:** return all fields in the response
            - **`default`:** return the following fields
              - `addresses`
              - `id`
              - `nodeId`
              - `user`
              - `name`
              - `hostname`
              - `clientVersion`
              - `updateAvailable`
              - `os`
              - `created`
              - `connectedToControl`
              - `lastSeen`
              - `keyExpiryDisabled`
              - `expires`
              - `authorized`
              - `isExternal`
              - `machineKey`
              - `nodeKey`
              - `blocksIncomingConnections`
              - `tailnetLockKey`
              - `tailnetLockError`
              - `tags`
              - `isEphemeral`

            If the `fields` parameter is not supplied, then the default (limited fields) option is used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Device]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}",
            method="GET",
            params={
                "fields": fields,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Device,
                    parse_obj_as(
                        type_=Device,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def delete_device(
        self, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes the device from its tailnet.
        The device must belong to the requesting user's tailnet.
        Deleting devices shared with the tailnet is not supported.

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def expire_device_key(
        self, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Mark a device's node key as expired.
        This will require the device to re-authenticate in order to connect to the tailnet.
        The device must belong to the requesting user's tailnet.

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/expire",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def list_device_routes(
        self, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeviceRoutes]:
        """
        Retrieve the list of subnet routes that a device is advertising,
        as well as those that are enabled for it.

        Routes must be both advertised and enabled for a device to act as a subnet router or exit node.
        If a device has advertised routes, they are not exposed to traffic until they are enabled.
        Conversely, if routes are enabled before they are advertised, they are not available for routing until the device in question has advertised them.

        Learn more about [subnet routers](/kb/1019/subnets) and [exit nodes](/kb/1103/exit-nodes).

        OAuth Scope: `devices:routes:read`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeviceRoutes]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/routes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeviceRoutes,
                    parse_obj_as(
                        type_=DeviceRoutes,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def set_device_routes(
        self,
        device_id: str,
        *,
        routes: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DeviceRoutes]:
        """
        Set a device's enabled subnet routes by replacing the existing list of subnet routes with the supplied parameters.
        [Advertised routes](/kb/1019/subnets#advertise-subnet-routes) cannot be set through the API, since they must be set directly on the device.

        Routes must be both advertised and enabled for a device to act as a subnet router or exit node.
        If a device has advertised routes, they are not exposed to traffic until they are enabled.
        Conversely, if routes are enabled before they are advertised, they are not available for routing until the device in question has advertised them.

        Learn more about [subnet routers](/kb/1019/subnets) and [exit nodes](/kb/1103/exit-nodes).

        OAuth Scope: `devices:routes`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        routes : typing.Optional[typing.Sequence[str]]
            The new list of enabled subnet routes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeviceRoutes]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/routes",
            method="POST",
            json={
                "routes": routes,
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
                    DeviceRoutes,
                    parse_obj_as(
                        type_=DeviceRoutes,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def authorize_device(
        self, device_id: str, *, authorized: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        This call marks a device as authorized or revokes its authorization for tailnets where device authorization is required,
        according to the authorized field in the payload.

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        authorized : bool
            - If `true`, authorize a new device or re-authorize a previously deauthorized device.
            - If `false`, deauthorize an authorized device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/authorized",
            method="POST",
            json={
                "authorized": authorized,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def set_device_name(
        self, device_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        When a device is added to a tailnet, its Tailscale [device name](https://tailscale.com/kb/1098/machine-names) (also sometimes referred to as machine name) is generated from its OS hostname.
        The device name is the canonical name for the device on your tailnet.

        Device name changes immediately get propogated through your tailnet, so be aware that any existing [Magic DNS](https://tailscale.com/kb/1081/magicdns) URLs using the old name will no longer work.

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        name : str
            The new name for the device.

            This can be provided as either the fully qualified domain name for the device (e.g. "nodename.your-domain.ts.net")
            or just the base name (e.g. "nodename").

            If `name` is unset or provided empty, the device's name is reset to be
            generated from its OS hostname.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/name",
            method="POST",
            json={
                "name": name,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def set_device_tags(
        self,
        device_id: str,
        *,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Tags let you assign an identity to a device that is separate from human users, and use that identity as part of an ACL to restrict access.
        Tags are similar to role accounts, but more flexible.

        Tags are created in the tailnet policy file by defining the tag and an owner of the tag.
        Once a device is tagged, the tag is the owner of that device.
        A single node can have multiple tags assigned.

        Consult the policy file for your tailnet in the [admin console](https://login.tailscale.com/admin/acls) for the list of tags that have been created for your tailnet.
        Learn more about [tags](https://tailscale.com/kb/1068/).

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        tags : typing.Optional[typing.Sequence[str]]
            The new list of tags for the device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/tags",
            method="POST",
            json={
                "tags": tags,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def update_device_key(
        self, device_id: str, *, key_expiry_disabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        When a device is added to a tailnet, its key expiry is set according to the tailnet's key expiry setting.
        If the key is not refreshed and expires, the device can no longer communicate with other devices in the tailnet.

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        key_expiry_disabled : bool
            - If `true`, disable the device's key expiry. The original key expiry time is still maintained. Upon re-enabling, the key will expire at that original time.
            - If `false`, enable the device's key expiry. Sets the key to expire at the original expiry time prior to disabling. The key may already have expired. In that case, the device must be re-authenticated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/key",
            method="POST",
            json={
                "keyExpiryDisabled": key_expiry_disabled,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def set_device_ip(
        self, device_id: str, *, ipv4: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        When a device is added to a tailnet, its Tailscale IPv4 address is set at random either from the CGNAT range,
        or a subset of the CGNAT range specified by an [ip pool](https://tailscale.com/kb/1304/ip-pool).
        This endpoint can be used to replace the existing IPv4 address with a specific value.

        This action will break any existing connections to this machine.
        You will need to reconnect to this machine using the new IP address.
        You may also need to flush your DNS cache.

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        ipv4 : str
            The new IPv4 address for the device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/ip",
            method="POST",
            json={
                "ipv4": ipv4,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_device_posture_attributes(
        self, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DevicePostureAttributes]:
        """
        Retrieve all posture attributes for the specified device.
        This returns a JSON object of all the key-value pairs of posture attributes for the device.

        OAuth Scope: `devices:posture_attributes:read`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DevicePostureAttributes]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/attributes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DevicePostureAttributes,
                    parse_obj_as(
                        type_=DevicePostureAttributes,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def set_custom_device_posture_attributes(
        self,
        device_id: str,
        attribute_key: str,
        *,
        value: typing.Optional[SetCustomDevicePostureAttributesRequestValue] = OMIT,
        expiry: typing.Optional[dt.datetime] = OMIT,
        comment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DevicePostureAttributes]:
        """
        Create or update a custom posture attribute on the specified device.
        User-managed attributes must be in the custom namespace,
        which is indicated by prefixing the attribute key with `custom:`.

        OAuth Scope: `devices:posture_attributes`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        attribute_key : str
            The name of the posture attribute to set.
            This must be prefixed with `custom`:

            Keys have a maximum length of 128 characters including the namespace,
            and can only contain letters, numbers, underscores, and colon.

            Keys are case-sensitive. Keys must be unique,
            but are checked for uniqueness in a case-insensitive manner.
            For example, `custom:MyAttribute` and `custom:myattribute` cannot both be set within a single tailnet.

            All values for a given key need to be of the same type,
            which is determined when the first value is written for a given key.
            For example, `custom:myattribute` cannot have a numeric value (`87`) for one node and a string value (`"78"`)
            for another node within the same tailnet.

        value : typing.Optional[SetCustomDevicePostureAttributesRequestValue]
            A value can be either a string, number or boolean.

            A string value can have a maximum length of 50 characters,
            and can only contain letters, numbers, underscores, and periods.

            A number value is an integer and must be a JSON safe number (up to 2^53 - 1).

        expiry : typing.Optional[dt.datetime]
            An optional expiry time for a given posture attribute. If set, Tailscale
            will automatically remove the attribute within a few minutes after the specified
            time.

        comment : typing.Optional[str]
            An optional comment indicating a reason why an attribute is set,
            which will be added to the audit log.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DevicePostureAttributes]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/attributes/{encode_path_param(attribute_key)}",
            method="POST",
            json={
                "value": convert_and_respect_annotation_metadata(
                    object_=value, annotation=SetCustomDevicePostureAttributesRequestValue, direction="write"
                ),
                "expiry": expiry,
                "comment": comment,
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
                    DevicePostureAttributes,
                    parse_obj_as(
                        type_=DevicePostureAttributes,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def delete_custom_device_posture_attributes(
        self, device_id: str, attribute_key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a posture attribute from the specified device.
        This is only applicable to user-managed posture attributes in the custom namespace,
        which is indicated by prefixing the attribute key with `custom:`.

        OAuth Scope: `devices:posture_attributes`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        attribute_key : str
            The name of the posture attribute to set.
            This must be prefixed with `custom`:

            Keys have a maximum length of 128 characters including the namespace,
            and can only contain letters, numbers, underscores, and colon.

            Keys are case-sensitive. Keys must be unique,
            but are checked for uniqueness in a case-insensitive manner.
            For example, `custom:MyAttribute` and `custom:myattribute` cannot both be set within a single tailnet.

            All values for a given key need to be of the same type,
            which is determined when the first value is written for a given key.
            For example, `custom:myattribute` cannot have a numeric value (`87`) for one node and a string value (`"78"`)
            for another node within the same tailnet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/attributes/{encode_path_param(attribute_key)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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


class AsyncRawDevicesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_tailnet_devices(
        self,
        tailnet: str,
        *,
        fields: typing.Optional[ListTailnetDevicesRequestFields] = None,
        field_value_filters: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListTailnetDevicesResponse]:
        """
        Lists the devices in a tailnet.

        OAuth Scope: `devices:core:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        fields : typing.Optional[ListTailnetDevicesRequestFields]
            Optionally controls whether the response returns **all** fields or only a predefined subset of fields.
            Currently, there are two supported options:

            - **`all`:** return all fields in the response
            - **`default`:** return the following fields
              - `addresses`
              - `id`
              - `nodeId`
              - `user`
              - `name`
              - `hostname`
              - `clientVersion`
              - `updateAvailable`
              - `os`
              - `created`
              - `connectedToControl`
              - `lastSeen`
              - `keyExpiryDisabled`
              - `expires`
              - `authorized`
              - `isExternal`
              - `machineKey`
              - `nodeKey`
              - `blocksIncomingConnections`
              - `tailnetLockKey`
              - `tailnetLockError`
              - `tags`
              - `isEphemeral`

            If the `fields` parameter is not supplied, then the default (limited fields) option is used.

        field_value_filters : typing.Optional[str]
            This endpoint supports server-side filtering of devices by specifying one
            or more filters in the form `<field>=<value>`. Fields must be a top-level
            device property - e.g. `isEphemeral`, `tags`, `hostname`, etc. Values are
            matched as _exact_ matches. Properties with simple types (strings, numbers,
            dates, etc) and lists are supported. Properties that are complex objects
            (e.g. `clientConnectivity`) are not supported. When multiple parameters are
            provided, the server performs a logical `AND` across all filter parameters
            before returning results. For example,
            `isEphemeral=true&tags=tag:prod&tags=tag:subnetrouter` would return devices
            where `isEphemeral` is `true` and `tags` contains both `tag:prod` and
            `tag:subnetrouter`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListTailnetDevicesResponse]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/devices",
            method="GET",
            params={
                "fields": fields,
                "<field>=<value> filters": field_value_filters,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListTailnetDevicesResponse,
                    parse_obj_as(
                        type_=ListTailnetDevicesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def batch_update_custom_device_posture_attributes(
        self,
        tailnet: str,
        *,
        nodes: typing.Optional[
            typing.Dict[
                str, typing.Dict[str, typing.Optional[BatchUpdateCustomDevicePostureAttributesRequestNodesValueValue]]
            ]
        ] = OMIT,
        comment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Optional[typing.Any]]:
        """
        Batch updates posture attributes across devices in a tailnet.

        This endpoint uses [JSON Merge Patch](https://datatracker.ietf.org/doc/html/rfc7396) semantics.
        Specifying `null` for an attribute will delete that attribute.

        Attributes must be in the `custom:` namespace.

        OAuth Scope: `devices:posture_attributes`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        nodes : typing.Optional[typing.Dict[str, typing.Dict[str, typing.Optional[BatchUpdateCustomDevicePostureAttributesRequestNodesValueValue]]]]
            A mapping of deviceId → posture attributes.

        comment : typing.Optional[str]
            An optional comment indicating why attributes are being set,
            which will be added to the audit log.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[typing.Any]]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/device-attributes",
            method="PATCH",
            json={
                "nodes": convert_and_respect_annotation_metadata(
                    object_=nodes,
                    annotation=typing.Dict[
                        str,
                        typing.Dict[
                            str, typing.Optional[BatchUpdateCustomDevicePostureAttributesRequestNodesValueValue]
                        ],
                    ],
                    direction="write",
                ),
                "comment": comment,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[typing.Any],
                    parse_obj_as(
                        type_=typing.Optional[typing.Any],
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_device(
        self,
        device_id: str,
        *,
        fields: typing.Optional[GetDeviceRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Device]:
        """
        Retrieve the details for the specified device.

        OAuth Scope: `devices:core:read`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        fields : typing.Optional[GetDeviceRequestFields]
            Optionally controls whether the response returns **all** fields or only a predefined subset of fields.
            Currently, there are two supported options:

            - **`all`:** return all fields in the response
            - **`default`:** return the following fields
              - `addresses`
              - `id`
              - `nodeId`
              - `user`
              - `name`
              - `hostname`
              - `clientVersion`
              - `updateAvailable`
              - `os`
              - `created`
              - `connectedToControl`
              - `lastSeen`
              - `keyExpiryDisabled`
              - `expires`
              - `authorized`
              - `isExternal`
              - `machineKey`
              - `nodeKey`
              - `blocksIncomingConnections`
              - `tailnetLockKey`
              - `tailnetLockError`
              - `tags`
              - `isEphemeral`

            If the `fields` parameter is not supplied, then the default (limited fields) option is used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Device]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}",
            method="GET",
            params={
                "fields": fields,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Device,
                    parse_obj_as(
                        type_=Device,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def delete_device(
        self, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes the device from its tailnet.
        The device must belong to the requesting user's tailnet.
        Deleting devices shared with the tailnet is not supported.

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def expire_device_key(
        self, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Mark a device's node key as expired.
        This will require the device to re-authenticate in order to connect to the tailnet.
        The device must belong to the requesting user's tailnet.

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/expire",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def list_device_routes(
        self, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeviceRoutes]:
        """
        Retrieve the list of subnet routes that a device is advertising,
        as well as those that are enabled for it.

        Routes must be both advertised and enabled for a device to act as a subnet router or exit node.
        If a device has advertised routes, they are not exposed to traffic until they are enabled.
        Conversely, if routes are enabled before they are advertised, they are not available for routing until the device in question has advertised them.

        Learn more about [subnet routers](/kb/1019/subnets) and [exit nodes](/kb/1103/exit-nodes).

        OAuth Scope: `devices:routes:read`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeviceRoutes]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/routes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeviceRoutes,
                    parse_obj_as(
                        type_=DeviceRoutes,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def set_device_routes(
        self,
        device_id: str,
        *,
        routes: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DeviceRoutes]:
        """
        Set a device's enabled subnet routes by replacing the existing list of subnet routes with the supplied parameters.
        [Advertised routes](/kb/1019/subnets#advertise-subnet-routes) cannot be set through the API, since they must be set directly on the device.

        Routes must be both advertised and enabled for a device to act as a subnet router or exit node.
        If a device has advertised routes, they are not exposed to traffic until they are enabled.
        Conversely, if routes are enabled before they are advertised, they are not available for routing until the device in question has advertised them.

        Learn more about [subnet routers](/kb/1019/subnets) and [exit nodes](/kb/1103/exit-nodes).

        OAuth Scope: `devices:routes`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        routes : typing.Optional[typing.Sequence[str]]
            The new list of enabled subnet routes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeviceRoutes]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/routes",
            method="POST",
            json={
                "routes": routes,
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
                    DeviceRoutes,
                    parse_obj_as(
                        type_=DeviceRoutes,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def authorize_device(
        self, device_id: str, *, authorized: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        This call marks a device as authorized or revokes its authorization for tailnets where device authorization is required,
        according to the authorized field in the payload.

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        authorized : bool
            - If `true`, authorize a new device or re-authorize a previously deauthorized device.
            - If `false`, deauthorize an authorized device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/authorized",
            method="POST",
            json={
                "authorized": authorized,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def set_device_name(
        self, device_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        When a device is added to a tailnet, its Tailscale [device name](https://tailscale.com/kb/1098/machine-names) (also sometimes referred to as machine name) is generated from its OS hostname.
        The device name is the canonical name for the device on your tailnet.

        Device name changes immediately get propogated through your tailnet, so be aware that any existing [Magic DNS](https://tailscale.com/kb/1081/magicdns) URLs using the old name will no longer work.

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        name : str
            The new name for the device.

            This can be provided as either the fully qualified domain name for the device (e.g. "nodename.your-domain.ts.net")
            or just the base name (e.g. "nodename").

            If `name` is unset or provided empty, the device's name is reset to be
            generated from its OS hostname.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/name",
            method="POST",
            json={
                "name": name,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def set_device_tags(
        self,
        device_id: str,
        *,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Tags let you assign an identity to a device that is separate from human users, and use that identity as part of an ACL to restrict access.
        Tags are similar to role accounts, but more flexible.

        Tags are created in the tailnet policy file by defining the tag and an owner of the tag.
        Once a device is tagged, the tag is the owner of that device.
        A single node can have multiple tags assigned.

        Consult the policy file for your tailnet in the [admin console](https://login.tailscale.com/admin/acls) for the list of tags that have been created for your tailnet.
        Learn more about [tags](https://tailscale.com/kb/1068/).

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        tags : typing.Optional[typing.Sequence[str]]
            The new list of tags for the device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/tags",
            method="POST",
            json={
                "tags": tags,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def update_device_key(
        self, device_id: str, *, key_expiry_disabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        When a device is added to a tailnet, its key expiry is set according to the tailnet's key expiry setting.
        If the key is not refreshed and expires, the device can no longer communicate with other devices in the tailnet.

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        key_expiry_disabled : bool
            - If `true`, disable the device's key expiry. The original key expiry time is still maintained. Upon re-enabling, the key will expire at that original time.
            - If `false`, enable the device's key expiry. Sets the key to expire at the original expiry time prior to disabling. The key may already have expired. In that case, the device must be re-authenticated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/key",
            method="POST",
            json={
                "keyExpiryDisabled": key_expiry_disabled,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def set_device_ip(
        self, device_id: str, *, ipv4: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        When a device is added to a tailnet, its Tailscale IPv4 address is set at random either from the CGNAT range,
        or a subset of the CGNAT range specified by an [ip pool](https://tailscale.com/kb/1304/ip-pool).
        This endpoint can be used to replace the existing IPv4 address with a specific value.

        This action will break any existing connections to this machine.
        You will need to reconnect to this machine using the new IP address.
        You may also need to flush your DNS cache.

        OAuth Scope: `devices:core`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        ipv4 : str
            The new IPv4 address for the device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/ip",
            method="POST",
            json={
                "ipv4": ipv4,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_device_posture_attributes(
        self, device_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DevicePostureAttributes]:
        """
        Retrieve all posture attributes for the specified device.
        This returns a JSON object of all the key-value pairs of posture attributes for the device.

        OAuth Scope: `devices:posture_attributes:read`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DevicePostureAttributes]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/attributes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DevicePostureAttributes,
                    parse_obj_as(
                        type_=DevicePostureAttributes,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def set_custom_device_posture_attributes(
        self,
        device_id: str,
        attribute_key: str,
        *,
        value: typing.Optional[SetCustomDevicePostureAttributesRequestValue] = OMIT,
        expiry: typing.Optional[dt.datetime] = OMIT,
        comment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DevicePostureAttributes]:
        """
        Create or update a custom posture attribute on the specified device.
        User-managed attributes must be in the custom namespace,
        which is indicated by prefixing the attribute key with `custom:`.

        OAuth Scope: `devices:posture_attributes`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        attribute_key : str
            The name of the posture attribute to set.
            This must be prefixed with `custom`:

            Keys have a maximum length of 128 characters including the namespace,
            and can only contain letters, numbers, underscores, and colon.

            Keys are case-sensitive. Keys must be unique,
            but are checked for uniqueness in a case-insensitive manner.
            For example, `custom:MyAttribute` and `custom:myattribute` cannot both be set within a single tailnet.

            All values for a given key need to be of the same type,
            which is determined when the first value is written for a given key.
            For example, `custom:myattribute` cannot have a numeric value (`87`) for one node and a string value (`"78"`)
            for another node within the same tailnet.

        value : typing.Optional[SetCustomDevicePostureAttributesRequestValue]
            A value can be either a string, number or boolean.

            A string value can have a maximum length of 50 characters,
            and can only contain letters, numbers, underscores, and periods.

            A number value is an integer and must be a JSON safe number (up to 2^53 - 1).

        expiry : typing.Optional[dt.datetime]
            An optional expiry time for a given posture attribute. If set, Tailscale
            will automatically remove the attribute within a few minutes after the specified
            time.

        comment : typing.Optional[str]
            An optional comment indicating a reason why an attribute is set,
            which will be added to the audit log.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DevicePostureAttributes]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/attributes/{encode_path_param(attribute_key)}",
            method="POST",
            json={
                "value": convert_and_respect_annotation_metadata(
                    object_=value, annotation=SetCustomDevicePostureAttributesRequestValue, direction="write"
                ),
                "expiry": expiry,
                "comment": comment,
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
                    DevicePostureAttributes,
                    parse_obj_as(
                        type_=DevicePostureAttributes,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def delete_custom_device_posture_attributes(
        self, device_id: str, attribute_key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a posture attribute from the specified device.
        This is only applicable to user-managed posture attributes in the custom namespace,
        which is indicated by prefixing the attribute key with `custom:`.

        OAuth Scope: `devices:posture_attributes`.

        Parameters
        ----------
        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        attribute_key : str
            The name of the posture attribute to set.
            This must be prefixed with `custom`:

            Keys have a maximum length of 128 characters including the namespace,
            and can only contain letters, numbers, underscores, and colon.

            Keys are case-sensitive. Keys must be unique,
            but are checked for uniqueness in a case-insensitive manner.
            For example, `custom:MyAttribute` and `custom:myattribute` cannot both be set within a single tailnet.

            All values for a given key need to be of the same type,
            which is determined when the first value is written for a given key.
            For example, `custom:myattribute` cannot have a numeric value (`87`) for one node and a string value (`"78"`)
            for another node within the same tailnet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"device/{encode_path_param(device_id)}/attributes/{encode_path_param(attribute_key)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 500:
                raise InternalServerError(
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
