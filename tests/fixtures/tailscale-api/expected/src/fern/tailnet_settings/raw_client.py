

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
from ..errors.not_found_error import NotFoundError
from ..types.error import Error
from ..types.tailnet_settings import TailnetSettings
from ..types.tailnet_settings_users_role_allowed_to_join_external_tailnets import (
    TailnetSettingsUsersRoleAllowedToJoinExternalTailnets,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTailnetSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_tailnet_settings(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TailnetSettings]:
        """
        Retrieve the settings for a specific tailnet.

        OAuth Scope: `feature_settings:read` - required to view all settings except those governed by the below scopes.

        OAuth Scope: `logs:network:read` - required to view the `networkFlowLoggingOn` setting.

        OAuth Scope: `networking_settings:read` - required to view the `httpsCertificates` setting.

        OAuth Scope: `policy_file:read` - required to view the `aclsExternallyManagedOn` & `aclsExternalLink` settings.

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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TailnetSettings]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/settings",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TailnetSettings,
                    parse_obj_as(
                        type_=TailnetSettings,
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

    def update_tailnet_settings(
        self,
        tailnet: str,
        *,
        acls_externally_managed_on: typing.Optional[bool] = OMIT,
        acls_external_link: typing.Optional[str] = OMIT,
        devices_approval_on: typing.Optional[bool] = OMIT,
        devices_auto_updates_on: typing.Optional[bool] = OMIT,
        devices_key_duration_days: typing.Optional[int] = OMIT,
        users_approval_on: typing.Optional[bool] = OMIT,
        users_role_allowed_to_join_external_tailnets: typing.Optional[
            TailnetSettingsUsersRoleAllowedToJoinExternalTailnets
        ] = OMIT,
        network_flow_logging_on: typing.Optional[bool] = OMIT,
        regional_routing_on: typing.Optional[bool] = OMIT,
        posture_identity_collection_on: typing.Optional[bool] = OMIT,
        https_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TailnetSettings]:
        """
        Update the settings for a specific tailnet.

        OAuth Scope: `feature_settings` - required to update all settings except those governed by the below scopes.

        OAuth Scope: `logs:network` - required to update the `networkFlowLoggingOn` setting.

        OAuth Scope: `networking_settings` - required to update the `httpsCertificates` setting.

        OAuth Scope: `policy_file` - required to update the `aclsExternallyManagedOn` & `aclsExternalLink` settings.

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

        acls_externally_managed_on : typing.Optional[bool]
            Prevents users from editing policies in the admin console to avoid conflicts with external management workflows like GitOps or Terraform.

        acls_external_link : typing.Optional[str]
            Link to the external tailnet policy definition or management solution for this tailnet.

        devices_approval_on : typing.Optional[bool]
            Whether [device approval](/kb/1099/device-approval) is enabled for the tailnet.

        devices_auto_updates_on : typing.Optional[bool]
            Whether [auto updates](/kb/1067/update#auto-updates) are enabled for devices that belong to this tailnet.

        devices_key_duration_days : typing.Optional[int]
            The [key expiry](/kb/1028/key-expiry) duration for devices on this tailnet.

        users_approval_on : typing.Optional[bool]
            Whether [user approval](/kb/1239/user-approval) is enabled for this tailnet.

        users_role_allowed_to_join_external_tailnets : typing.Optional[TailnetSettingsUsersRoleAllowedToJoinExternalTailnets]
            Which user roles are allowed to [join external tailnets](/kb/1271/invite-any-user).

        network_flow_logging_on : typing.Optional[bool]
            Whether [network flog logs](/kb/1219/network-flow-logs) are enabled for the tailnet.

        regional_routing_on : typing.Optional[bool]
            Whether [regional routing](/kb/1115/high-availability#regional-routing) is enabled for the tailnet.

        posture_identity_collection_on : typing.Optional[bool]
            Whether [identity collection](/kb/1326/device-identity) is enabled for [device posture](/kb/1288/device-posture) integrations for the tailnet.

        https_enabled : typing.Optional[bool]
            Whether provisioning of [HTTPS certificates](/kb/1153/enabling-https) is enabled for this tailnet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TailnetSettings]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/settings",
            method="PATCH",
            json={
                "aclsExternallyManagedOn": acls_externally_managed_on,
                "aclsExternalLink": acls_external_link,
                "devicesApprovalOn": devices_approval_on,
                "devicesAutoUpdatesOn": devices_auto_updates_on,
                "devicesKeyDurationDays": devices_key_duration_days,
                "usersApprovalOn": users_approval_on,
                "usersRoleAllowedToJoinExternalTailnets": users_role_allowed_to_join_external_tailnets,
                "networkFlowLoggingOn": network_flow_logging_on,
                "regionalRoutingOn": regional_routing_on,
                "postureIdentityCollectionOn": posture_identity_collection_on,
                "httpsEnabled": https_enabled,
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
                    TailnetSettings,
                    parse_obj_as(
                        type_=TailnetSettings,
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


class AsyncRawTailnetSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_tailnet_settings(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TailnetSettings]:
        """
        Retrieve the settings for a specific tailnet.

        OAuth Scope: `feature_settings:read` - required to view all settings except those governed by the below scopes.

        OAuth Scope: `logs:network:read` - required to view the `networkFlowLoggingOn` setting.

        OAuth Scope: `networking_settings:read` - required to view the `httpsCertificates` setting.

        OAuth Scope: `policy_file:read` - required to view the `aclsExternallyManagedOn` & `aclsExternalLink` settings.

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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TailnetSettings]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/settings",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TailnetSettings,
                    parse_obj_as(
                        type_=TailnetSettings,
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

    async def update_tailnet_settings(
        self,
        tailnet: str,
        *,
        acls_externally_managed_on: typing.Optional[bool] = OMIT,
        acls_external_link: typing.Optional[str] = OMIT,
        devices_approval_on: typing.Optional[bool] = OMIT,
        devices_auto_updates_on: typing.Optional[bool] = OMIT,
        devices_key_duration_days: typing.Optional[int] = OMIT,
        users_approval_on: typing.Optional[bool] = OMIT,
        users_role_allowed_to_join_external_tailnets: typing.Optional[
            TailnetSettingsUsersRoleAllowedToJoinExternalTailnets
        ] = OMIT,
        network_flow_logging_on: typing.Optional[bool] = OMIT,
        regional_routing_on: typing.Optional[bool] = OMIT,
        posture_identity_collection_on: typing.Optional[bool] = OMIT,
        https_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TailnetSettings]:
        """
        Update the settings for a specific tailnet.

        OAuth Scope: `feature_settings` - required to update all settings except those governed by the below scopes.

        OAuth Scope: `logs:network` - required to update the `networkFlowLoggingOn` setting.

        OAuth Scope: `networking_settings` - required to update the `httpsCertificates` setting.

        OAuth Scope: `policy_file` - required to update the `aclsExternallyManagedOn` & `aclsExternalLink` settings.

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

        acls_externally_managed_on : typing.Optional[bool]
            Prevents users from editing policies in the admin console to avoid conflicts with external management workflows like GitOps or Terraform.

        acls_external_link : typing.Optional[str]
            Link to the external tailnet policy definition or management solution for this tailnet.

        devices_approval_on : typing.Optional[bool]
            Whether [device approval](/kb/1099/device-approval) is enabled for the tailnet.

        devices_auto_updates_on : typing.Optional[bool]
            Whether [auto updates](/kb/1067/update#auto-updates) are enabled for devices that belong to this tailnet.

        devices_key_duration_days : typing.Optional[int]
            The [key expiry](/kb/1028/key-expiry) duration for devices on this tailnet.

        users_approval_on : typing.Optional[bool]
            Whether [user approval](/kb/1239/user-approval) is enabled for this tailnet.

        users_role_allowed_to_join_external_tailnets : typing.Optional[TailnetSettingsUsersRoleAllowedToJoinExternalTailnets]
            Which user roles are allowed to [join external tailnets](/kb/1271/invite-any-user).

        network_flow_logging_on : typing.Optional[bool]
            Whether [network flog logs](/kb/1219/network-flow-logs) are enabled for the tailnet.

        regional_routing_on : typing.Optional[bool]
            Whether [regional routing](/kb/1115/high-availability#regional-routing) is enabled for the tailnet.

        posture_identity_collection_on : typing.Optional[bool]
            Whether [identity collection](/kb/1326/device-identity) is enabled for [device posture](/kb/1288/device-posture) integrations for the tailnet.

        https_enabled : typing.Optional[bool]
            Whether provisioning of [HTTPS certificates](/kb/1153/enabling-https) is enabled for this tailnet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TailnetSettings]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/settings",
            method="PATCH",
            json={
                "aclsExternallyManagedOn": acls_externally_managed_on,
                "aclsExternalLink": acls_external_link,
                "devicesApprovalOn": devices_approval_on,
                "devicesAutoUpdatesOn": devices_auto_updates_on,
                "devicesKeyDurationDays": devices_key_duration_days,
                "usersApprovalOn": users_approval_on,
                "usersRoleAllowedToJoinExternalTailnets": users_role_allowed_to_join_external_tailnets,
                "networkFlowLoggingOn": network_flow_logging_on,
                "regionalRoutingOn": regional_routing_on,
                "postureIdentityCollectionOn": posture_identity_collection_on,
                "httpsEnabled": https_enabled,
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
                    TailnetSettings,
                    parse_obj_as(
                        type_=TailnetSettings,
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
