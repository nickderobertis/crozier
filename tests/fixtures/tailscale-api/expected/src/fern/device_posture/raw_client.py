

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
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..types.error import Error
from ..types.posture_integration import PostureIntegration
from ..types.posture_integration_provider import PostureIntegrationProvider
from ..types.posture_integration_status import PostureIntegrationStatus
from .types.get_posture_integrations_response import GetPostureIntegrationsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDevicePostureClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_posture_integrations(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetPostureIntegrationsResponse]:
        """
        List all of the posture integrations for a tailnet.

        OAuth Scope: `feature_settings:read`.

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
        HttpResponse[GetPostureIntegrationsResponse]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/posture/integrations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetPostureIntegrationsResponse,
                    parse_obj_as(
                        type_=GetPostureIntegrationsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_posture_integration(
        self,
        tailnet: str,
        *,
        provider: typing.Optional[PostureIntegrationProvider] = OMIT,
        cloud_id: typing.Optional[str] = OMIT,
        client_id: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        config_updated: typing.Optional[str] = OMIT,
        status: typing.Optional[PostureIntegrationStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostureIntegration]:
        """
        Create a posture integration, returning the resulting [PostureIntegration](#model/postureintegration).

        Must include `provider` and `clientSecret`.

        Currently, only one integration for each provider is supported.

        OAuth Scope: `feature_settings`.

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

        provider : typing.Optional[PostureIntegrationProvider]
            The device posture provider.

            Required on POST requests, ignored on PATCH requests.

        cloud_id : typing.Optional[str]
            Identifies which of the provider's clouds to integrate with.

            - For CrowdStrike Falcon, it will be one of `us-1`, `us-2`, `eu-1` or `us-gov`.
            - For Microsoft Intune, it will be one of `global` or `us-gov`.
            - For Jamf Pro, Kandji and Sentinel One, it is the FQDN of your subdomain, for example `mydomain.sentinelone.net`.
            - For Kolide, this is left blank.

        client_id : typing.Optional[str]
            Unique identifier for your client.

            - For Microsoft Intune, it will be your application's UUID.
            - For CrowdStrike Falcon and Jamf Pro, it will be your client id.
            - For Kandji, Kolide and Sentinel One, this is left blank.

        tenant_id : typing.Optional[str]
            The Microsoft Intune directory (tenant) ID. For other providers, this is left blank.

        client_secret : typing.Optional[str]
            The secret (auth key, token, etc.) used to authenticate with the provider.

            Required when creating a new integration, may be omitted when updating an existing integration, in which case we retain the existing password.

        id : typing.Optional[str]
            A unique identifier for the integration (generated by the system).

        config_updated : typing.Optional[str]
            Timestamp of the last time this configuration was updated, in RFC 3339 format.

        status : typing.Optional[PostureIntegrationStatus]
            Most recent status for this integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostureIntegration]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/posture/integrations",
            method="POST",
            json={
                "provider": provider,
                "cloudId": cloud_id,
                "clientId": client_id,
                "tenantId": tenant_id,
                "clientSecret": client_secret,
                "id": id,
                "configUpdated": config_updated,
                "status": convert_and_respect_annotation_metadata(
                    object_=status, annotation=PostureIntegrationStatus, direction="write"
                ),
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
                    PostureIntegration,
                    parse_obj_as(
                        type_=PostureIntegration,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_posture_integration(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PostureIntegration]:
        """
        Gets the posture integration identified by `{id}`.

        OAuth Scope: `feature_settings:read`.

        Parameters
        ----------
        id : str
            Unique identifier for a posture integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostureIntegration]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"posture/integrations/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostureIntegration,
                    parse_obj_as(
                        type_=PostureIntegration,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_posture_integration(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a specific posture integration.

        OAuth Scope: `feature_settings`.

        Parameters
        ----------
        id : str
            Unique identifier for a posture integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"posture/integrations/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def update_posture_integration(
        self,
        id_: str,
        *,
        provider: typing.Optional[PostureIntegrationProvider] = OMIT,
        cloud_id: typing.Optional[str] = OMIT,
        client_id: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        config_updated: typing.Optional[str] = OMIT,
        status: typing.Optional[PostureIntegrationStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostureIntegration]:
        """
        Updates the posture integration identified by `{id}`. You may omit the `clientSecret` from your request to retain the previously configured `clientSecret`.

        OAuth Scope: `feature_settings`.

        Parameters
        ----------
        id_ : str
            Unique identifier for a posture integration.

        provider : typing.Optional[PostureIntegrationProvider]
            The device posture provider.

            Required on POST requests, ignored on PATCH requests.

        cloud_id : typing.Optional[str]
            Identifies which of the provider's clouds to integrate with.

            - For CrowdStrike Falcon, it will be one of `us-1`, `us-2`, `eu-1` or `us-gov`.
            - For Microsoft Intune, it will be one of `global` or `us-gov`.
            - For Jamf Pro, Kandji and Sentinel One, it is the FQDN of your subdomain, for example `mydomain.sentinelone.net`.
            - For Kolide, this is left blank.

        client_id : typing.Optional[str]
            Unique identifier for your client.

            - For Microsoft Intune, it will be your application's UUID.
            - For CrowdStrike Falcon and Jamf Pro, it will be your client id.
            - For Kandji, Kolide and Sentinel One, this is left blank.

        tenant_id : typing.Optional[str]
            The Microsoft Intune directory (tenant) ID. For other providers, this is left blank.

        client_secret : typing.Optional[str]
            The secret (auth key, token, etc.) used to authenticate with the provider.

            Required when creating a new integration, may be omitted when updating an existing integration, in which case we retain the existing password.

        id : typing.Optional[str]
            A unique identifier for the integration (generated by the system).

        config_updated : typing.Optional[str]
            Timestamp of the last time this configuration was updated, in RFC 3339 format.

        status : typing.Optional[PostureIntegrationStatus]
            Most recent status for this integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostureIntegration]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"posture/integrations/{encode_path_param(id_)}",
            method="PATCH",
            json={
                "provider": provider,
                "cloudId": cloud_id,
                "clientId": client_id,
                "tenantId": tenant_id,
                "clientSecret": client_secret,
                "id": id,
                "configUpdated": config_updated,
                "status": convert_and_respect_annotation_metadata(
                    object_=status, annotation=PostureIntegrationStatus, direction="write"
                ),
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
                    PostureIntegration,
                    parse_obj_as(
                        type_=PostureIntegration,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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


class AsyncRawDevicePostureClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_posture_integrations(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetPostureIntegrationsResponse]:
        """
        List all of the posture integrations for a tailnet.

        OAuth Scope: `feature_settings:read`.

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
        AsyncHttpResponse[GetPostureIntegrationsResponse]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/posture/integrations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetPostureIntegrationsResponse,
                    parse_obj_as(
                        type_=GetPostureIntegrationsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_posture_integration(
        self,
        tailnet: str,
        *,
        provider: typing.Optional[PostureIntegrationProvider] = OMIT,
        cloud_id: typing.Optional[str] = OMIT,
        client_id: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        config_updated: typing.Optional[str] = OMIT,
        status: typing.Optional[PostureIntegrationStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostureIntegration]:
        """
        Create a posture integration, returning the resulting [PostureIntegration](#model/postureintegration).

        Must include `provider` and `clientSecret`.

        Currently, only one integration for each provider is supported.

        OAuth Scope: `feature_settings`.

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

        provider : typing.Optional[PostureIntegrationProvider]
            The device posture provider.

            Required on POST requests, ignored on PATCH requests.

        cloud_id : typing.Optional[str]
            Identifies which of the provider's clouds to integrate with.

            - For CrowdStrike Falcon, it will be one of `us-1`, `us-2`, `eu-1` or `us-gov`.
            - For Microsoft Intune, it will be one of `global` or `us-gov`.
            - For Jamf Pro, Kandji and Sentinel One, it is the FQDN of your subdomain, for example `mydomain.sentinelone.net`.
            - For Kolide, this is left blank.

        client_id : typing.Optional[str]
            Unique identifier for your client.

            - For Microsoft Intune, it will be your application's UUID.
            - For CrowdStrike Falcon and Jamf Pro, it will be your client id.
            - For Kandji, Kolide and Sentinel One, this is left blank.

        tenant_id : typing.Optional[str]
            The Microsoft Intune directory (tenant) ID. For other providers, this is left blank.

        client_secret : typing.Optional[str]
            The secret (auth key, token, etc.) used to authenticate with the provider.

            Required when creating a new integration, may be omitted when updating an existing integration, in which case we retain the existing password.

        id : typing.Optional[str]
            A unique identifier for the integration (generated by the system).

        config_updated : typing.Optional[str]
            Timestamp of the last time this configuration was updated, in RFC 3339 format.

        status : typing.Optional[PostureIntegrationStatus]
            Most recent status for this integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostureIntegration]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/posture/integrations",
            method="POST",
            json={
                "provider": provider,
                "cloudId": cloud_id,
                "clientId": client_id,
                "tenantId": tenant_id,
                "clientSecret": client_secret,
                "id": id,
                "configUpdated": config_updated,
                "status": convert_and_respect_annotation_metadata(
                    object_=status, annotation=PostureIntegrationStatus, direction="write"
                ),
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
                    PostureIntegration,
                    parse_obj_as(
                        type_=PostureIntegration,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_posture_integration(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PostureIntegration]:
        """
        Gets the posture integration identified by `{id}`.

        OAuth Scope: `feature_settings:read`.

        Parameters
        ----------
        id : str
            Unique identifier for a posture integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostureIntegration]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"posture/integrations/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostureIntegration,
                    parse_obj_as(
                        type_=PostureIntegration,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_posture_integration(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a specific posture integration.

        OAuth Scope: `feature_settings`.

        Parameters
        ----------
        id : str
            Unique identifier for a posture integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"posture/integrations/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def update_posture_integration(
        self,
        id_: str,
        *,
        provider: typing.Optional[PostureIntegrationProvider] = OMIT,
        cloud_id: typing.Optional[str] = OMIT,
        client_id: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        config_updated: typing.Optional[str] = OMIT,
        status: typing.Optional[PostureIntegrationStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostureIntegration]:
        """
        Updates the posture integration identified by `{id}`. You may omit the `clientSecret` from your request to retain the previously configured `clientSecret`.

        OAuth Scope: `feature_settings`.

        Parameters
        ----------
        id_ : str
            Unique identifier for a posture integration.

        provider : typing.Optional[PostureIntegrationProvider]
            The device posture provider.

            Required on POST requests, ignored on PATCH requests.

        cloud_id : typing.Optional[str]
            Identifies which of the provider's clouds to integrate with.

            - For CrowdStrike Falcon, it will be one of `us-1`, `us-2`, `eu-1` or `us-gov`.
            - For Microsoft Intune, it will be one of `global` or `us-gov`.
            - For Jamf Pro, Kandji and Sentinel One, it is the FQDN of your subdomain, for example `mydomain.sentinelone.net`.
            - For Kolide, this is left blank.

        client_id : typing.Optional[str]
            Unique identifier for your client.

            - For Microsoft Intune, it will be your application's UUID.
            - For CrowdStrike Falcon and Jamf Pro, it will be your client id.
            - For Kandji, Kolide and Sentinel One, this is left blank.

        tenant_id : typing.Optional[str]
            The Microsoft Intune directory (tenant) ID. For other providers, this is left blank.

        client_secret : typing.Optional[str]
            The secret (auth key, token, etc.) used to authenticate with the provider.

            Required when creating a new integration, may be omitted when updating an existing integration, in which case we retain the existing password.

        id : typing.Optional[str]
            A unique identifier for the integration (generated by the system).

        config_updated : typing.Optional[str]
            Timestamp of the last time this configuration was updated, in RFC 3339 format.

        status : typing.Optional[PostureIntegrationStatus]
            Most recent status for this integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostureIntegration]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"posture/integrations/{encode_path_param(id_)}",
            method="PATCH",
            json={
                "provider": provider,
                "cloudId": cloud_id,
                "clientId": client_id,
                "tenantId": tenant_id,
                "clientSecret": client_secret,
                "id": id,
                "configUpdated": config_updated,
                "status": convert_and_respect_annotation_metadata(
                    object_=status, annotation=PostureIntegrationStatus, direction="write"
                ),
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
                    PostureIntegration,
                    parse_obj_as(
                        type_=PostureIntegration,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
