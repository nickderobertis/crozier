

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
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.aws_account_permissions import AwsAccountPermissions
from ..types.cloud_account_provisioning_response import CloudAccountProvisioningResponse
from ..types.cloud_provider import CloudProvider
from ..types.conflict_error_body import ConflictErrorBody
from ..types.core_type_request import CoreTypeRequest
from ..types.core_type_request1 import CoreTypeRequest1
from ..types.htc_cloud_account import HtcCloudAccount
from ..types.htc_cloud_account_network_configuration import HtcCloudAccountNetworkConfiguration
from ..types.htc_region_configuration import HtcRegionConfiguration
from ..types.htc_rescale_workspace import HtcRescaleWorkspace
from ..types.region_provisioning_response import RegionProvisioningResponse
from ..types.rescale_region import RescaleRegion
from ..types.sce_configuration import SceConfiguration
from ..types.status1 import Status1
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawInfrastructureResourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_cloud_accounts_in_organization(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[HtcCloudAccount]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[HtcCloudAccount]]
            Retrieves all registered cloud accounts in an organization
        """
        _response = self._client_wrapper.httpx_client.request(
            "htc/infrastructure/cloud-accounts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[HtcCloudAccount],
                    parse_obj_as(
                        type_=typing.List[HtcCloudAccount],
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def register_cloud_account(
        self,
        *,
        cloud_account_id: str,
        csp: str,
        rescale_roles: AwsAccountPermissions,
        organization_code: typing.Optional[str] = None,
        htc_cloud_account_organization_code: typing.Optional[str] = OMIT,
        network: typing.Optional[HtcCloudAccountNetworkConfiguration] = OMIT,
        sce: typing.Optional[SceConfiguration] = OMIT,
        workspace_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HtcCloudAccount]:
        """
        Parameters
        ----------
        cloud_account_id : str
            AWS Account Id or GCP project name

        csp : str

        rescale_roles : AwsAccountPermissions

        organization_code : typing.Optional[str]

        htc_cloud_account_organization_code : typing.Optional[str]

        network : typing.Optional[HtcCloudAccountNetworkConfiguration]

        sce : typing.Optional[SceConfiguration]

        workspace_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HtcCloudAccount]
            Successfully registered external cloud account.
        """
        _response = self._client_wrapper.httpx_client.request(
            "htc/infrastructure/cloud-accounts",
            method="POST",
            params={
                "organizationCode": organization_code,
            },
            json={
                "cloudAccountId": cloud_account_id,
                "organizationCode": organization_code,
                "csp": csp,
                "network": convert_and_respect_annotation_metadata(
                    object_=network, annotation=HtcCloudAccountNetworkConfiguration, direction="write"
                ),
                "sce": sce,
                "workspaceIds": workspace_ids,
                "rescaleRoles": convert_and_respect_annotation_metadata(
                    object_=rescale_roles, annotation=AwsAccountPermissions, direction="write"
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
                    HtcCloudAccount,
                    parse_obj_as(
                        type_=HtcCloudAccount,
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
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConflictErrorBody,
                        parse_obj_as(
                            type_=ConflictErrorBody,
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

    def get_external_cloud_account_provisioning_configuration(
        self, *, csp: typing.Optional[CloudProvider] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CloudAccountProvisioningResponse]:
        """
        This endpoint returns an S3 URI to an object. This object contains the necessary configuration data, including infrastructure-as-code templates and instructions, for the customer to create and configure identity and access management roles within their cloud account, granting access to Rescale infrastructure provisioning services.

        Parameters
        ----------
        csp : typing.Optional[CloudProvider]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CloudAccountProvisioningResponse]
            Successfully retrieved configuration
        """
        _response = self._client_wrapper.httpx_client.request(
            "htc/infrastructure/cloud-accounts/permissions",
            method="GET",
            params={
                "csp": csp,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CloudAccountProvisioningResponse,
                    parse_obj_as(
                        type_=CloudAccountProvisioningResponse,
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def get_cloud_account(
        self, cloud_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[HtcCloudAccount]:
        """
        Parameters
        ----------
        cloud_account_id : str
            AWS Account ID or GCP Project Name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HtcCloudAccount]
            Retrieves a registered cloud account
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HtcCloudAccount,
                    parse_obj_as(
                        type_=HtcCloudAccount,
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
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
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

    def get_associated_workspaces_within_a_cloud_account(
        self, cloud_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[HtcRescaleWorkspace]]:
        """
        Parameters
        ----------
        cloud_account_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[HtcRescaleWorkspace]]
            Associated workspaces within a cloud account
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[HtcRescaleWorkspace],
                    parse_obj_as(
                        type_=typing.List[HtcRescaleWorkspace],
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def associate_a_rescale_workspace_with_cloud_account(
        self,
        cloud_account_id: str,
        *,
        workspace_id: str,
        org_code: str,
        cloud_account_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HtcRescaleWorkspace]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        org_code : str

        cloud_account_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HtcRescaleWorkspace]
            Successfully associated Rescale workspace with external cloud account.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces",
            method="POST",
            json={
                "workspaceId": workspace_id,
                "orgCode": org_code,
                "cloudAccountIds": cloud_account_ids,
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
                    HtcRescaleWorkspace,
                    parse_obj_as(
                        type_=HtcRescaleWorkspace,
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def get_a_single_associated_workspace(
        self, cloud_account_id: str, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[HtcRescaleWorkspace]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HtcRescaleWorkspace]
            Retrieved associated workspace successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces/{encode_path_param(workspace_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HtcRescaleWorkspace,
                    parse_obj_as(
                        type_=HtcRescaleWorkspace,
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def gets_configured_regions_for_a_workspace(
        self, cloud_account_id: str, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[HtcRegionConfiguration]]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[HtcRegionConfiguration]]
            Successfully retrieved regions for a workspace
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces/{encode_path_param(workspace_id)}/regions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[HtcRegionConfiguration],
                    parse_obj_as(
                        type_=typing.List[HtcRegionConfiguration],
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def provision_rsj_infrastructure_for_a_workspace_region(
        self,
        cloud_account_id: str,
        workspace_id: str,
        *,
        region: str,
        core_types: typing.Sequence[CoreTypeRequest1],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RegionProvisioningResponse]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        region : str

        core_types : typing.Sequence[CoreTypeRequest1]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RegionProvisioningResponse]
            Successfully dispatched region provisioning workflow
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces/{encode_path_param(workspace_id)}/regions",
            method="POST",
            json={
                "region": region,
                "coreTypes": convert_and_respect_annotation_metadata(
                    object_=core_types, annotation=typing.Sequence[CoreTypeRequest1], direction="write"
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
                    RegionProvisioningResponse,
                    parse_obj_as(
                        type_=RegionProvisioningResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def gets_a_single_configured_region_for_a_workspace(
        self,
        cloud_account_id: str,
        workspace_id: str,
        region: RescaleRegion,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HtcRegionConfiguration]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        region : RescaleRegion

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HtcRegionConfiguration]
            Retrieved a region configuration successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces/{encode_path_param(workspace_id)}/regions/{encode_path_param(region)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HtcRegionConfiguration,
                    parse_obj_as(
                        type_=HtcRegionConfiguration,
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def sets_the_status_for_a_configured_region_configuration_note_for_use_by_rescale_only(
        self,
        cloud_account_id: str,
        workspace_id: str,
        region: RescaleRegion,
        *,
        status: typing.Optional[Status1] = OMIT,
        core_types: typing.Optional[typing.Sequence[CoreTypeRequest]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HtcRegionConfiguration]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        region : RescaleRegion

        status : typing.Optional[Status1]

        core_types : typing.Optional[typing.Sequence[CoreTypeRequest]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HtcRegionConfiguration]
            Successfully updated the status for a region configuration
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces/{encode_path_param(workspace_id)}/regions/{encode_path_param(region)}",
            method="PATCH",
            json={
                "status": status,
                "coreTypes": convert_and_respect_annotation_metadata(
                    object_=core_types, annotation=typing.Sequence[CoreTypeRequest], direction="write"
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
                    HtcRegionConfiguration,
                    parse_obj_as(
                        type_=HtcRegionConfiguration,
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
            if _response.status_code == 403:
                raise ForbiddenError(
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


class AsyncRawInfrastructureResourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_cloud_accounts_in_organization(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[HtcCloudAccount]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[HtcCloudAccount]]
            Retrieves all registered cloud accounts in an organization
        """
        _response = await self._client_wrapper.httpx_client.request(
            "htc/infrastructure/cloud-accounts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[HtcCloudAccount],
                    parse_obj_as(
                        type_=typing.List[HtcCloudAccount],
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def register_cloud_account(
        self,
        *,
        cloud_account_id: str,
        csp: str,
        rescale_roles: AwsAccountPermissions,
        organization_code: typing.Optional[str] = None,
        htc_cloud_account_organization_code: typing.Optional[str] = OMIT,
        network: typing.Optional[HtcCloudAccountNetworkConfiguration] = OMIT,
        sce: typing.Optional[SceConfiguration] = OMIT,
        workspace_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HtcCloudAccount]:
        """
        Parameters
        ----------
        cloud_account_id : str
            AWS Account Id or GCP project name

        csp : str

        rescale_roles : AwsAccountPermissions

        organization_code : typing.Optional[str]

        htc_cloud_account_organization_code : typing.Optional[str]

        network : typing.Optional[HtcCloudAccountNetworkConfiguration]

        sce : typing.Optional[SceConfiguration]

        workspace_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HtcCloudAccount]
            Successfully registered external cloud account.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "htc/infrastructure/cloud-accounts",
            method="POST",
            params={
                "organizationCode": organization_code,
            },
            json={
                "cloudAccountId": cloud_account_id,
                "organizationCode": organization_code,
                "csp": csp,
                "network": convert_and_respect_annotation_metadata(
                    object_=network, annotation=HtcCloudAccountNetworkConfiguration, direction="write"
                ),
                "sce": sce,
                "workspaceIds": workspace_ids,
                "rescaleRoles": convert_and_respect_annotation_metadata(
                    object_=rescale_roles, annotation=AwsAccountPermissions, direction="write"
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
                    HtcCloudAccount,
                    parse_obj_as(
                        type_=HtcCloudAccount,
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
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConflictErrorBody,
                        parse_obj_as(
                            type_=ConflictErrorBody,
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

    async def get_external_cloud_account_provisioning_configuration(
        self, *, csp: typing.Optional[CloudProvider] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CloudAccountProvisioningResponse]:
        """
        This endpoint returns an S3 URI to an object. This object contains the necessary configuration data, including infrastructure-as-code templates and instructions, for the customer to create and configure identity and access management roles within their cloud account, granting access to Rescale infrastructure provisioning services.

        Parameters
        ----------
        csp : typing.Optional[CloudProvider]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CloudAccountProvisioningResponse]
            Successfully retrieved configuration
        """
        _response = await self._client_wrapper.httpx_client.request(
            "htc/infrastructure/cloud-accounts/permissions",
            method="GET",
            params={
                "csp": csp,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CloudAccountProvisioningResponse,
                    parse_obj_as(
                        type_=CloudAccountProvisioningResponse,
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def get_cloud_account(
        self, cloud_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HtcCloudAccount]:
        """
        Parameters
        ----------
        cloud_account_id : str
            AWS Account ID or GCP Project Name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HtcCloudAccount]
            Retrieves a registered cloud account
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HtcCloudAccount,
                    parse_obj_as(
                        type_=HtcCloudAccount,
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
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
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

    async def get_associated_workspaces_within_a_cloud_account(
        self, cloud_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[HtcRescaleWorkspace]]:
        """
        Parameters
        ----------
        cloud_account_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[HtcRescaleWorkspace]]
            Associated workspaces within a cloud account
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[HtcRescaleWorkspace],
                    parse_obj_as(
                        type_=typing.List[HtcRescaleWorkspace],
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def associate_a_rescale_workspace_with_cloud_account(
        self,
        cloud_account_id: str,
        *,
        workspace_id: str,
        org_code: str,
        cloud_account_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HtcRescaleWorkspace]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        org_code : str

        cloud_account_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HtcRescaleWorkspace]
            Successfully associated Rescale workspace with external cloud account.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces",
            method="POST",
            json={
                "workspaceId": workspace_id,
                "orgCode": org_code,
                "cloudAccountIds": cloud_account_ids,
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
                    HtcRescaleWorkspace,
                    parse_obj_as(
                        type_=HtcRescaleWorkspace,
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def get_a_single_associated_workspace(
        self, cloud_account_id: str, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HtcRescaleWorkspace]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HtcRescaleWorkspace]
            Retrieved associated workspace successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces/{encode_path_param(workspace_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HtcRescaleWorkspace,
                    parse_obj_as(
                        type_=HtcRescaleWorkspace,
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def gets_configured_regions_for_a_workspace(
        self, cloud_account_id: str, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[HtcRegionConfiguration]]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[HtcRegionConfiguration]]
            Successfully retrieved regions for a workspace
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces/{encode_path_param(workspace_id)}/regions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[HtcRegionConfiguration],
                    parse_obj_as(
                        type_=typing.List[HtcRegionConfiguration],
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def provision_rsj_infrastructure_for_a_workspace_region(
        self,
        cloud_account_id: str,
        workspace_id: str,
        *,
        region: str,
        core_types: typing.Sequence[CoreTypeRequest1],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RegionProvisioningResponse]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        region : str

        core_types : typing.Sequence[CoreTypeRequest1]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RegionProvisioningResponse]
            Successfully dispatched region provisioning workflow
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces/{encode_path_param(workspace_id)}/regions",
            method="POST",
            json={
                "region": region,
                "coreTypes": convert_and_respect_annotation_metadata(
                    object_=core_types, annotation=typing.Sequence[CoreTypeRequest1], direction="write"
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
                    RegionProvisioningResponse,
                    parse_obj_as(
                        type_=RegionProvisioningResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def gets_a_single_configured_region_for_a_workspace(
        self,
        cloud_account_id: str,
        workspace_id: str,
        region: RescaleRegion,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HtcRegionConfiguration]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        region : RescaleRegion

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HtcRegionConfiguration]
            Retrieved a region configuration successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces/{encode_path_param(workspace_id)}/regions/{encode_path_param(region)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HtcRegionConfiguration,
                    parse_obj_as(
                        type_=HtcRegionConfiguration,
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def sets_the_status_for_a_configured_region_configuration_note_for_use_by_rescale_only(
        self,
        cloud_account_id: str,
        workspace_id: str,
        region: RescaleRegion,
        *,
        status: typing.Optional[Status1] = OMIT,
        core_types: typing.Optional[typing.Sequence[CoreTypeRequest]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HtcRegionConfiguration]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        region : RescaleRegion

        status : typing.Optional[Status1]

        core_types : typing.Optional[typing.Sequence[CoreTypeRequest]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HtcRegionConfiguration]
            Successfully updated the status for a region configuration
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/infrastructure/cloud-accounts/{encode_path_param(cloud_account_id)}/workspaces/{encode_path_param(workspace_id)}/regions/{encode_path_param(region)}",
            method="PATCH",
            json={
                "status": status,
                "coreTypes": convert_and_respect_annotation_metadata(
                    object_=core_types, annotation=typing.Sequence[CoreTypeRequest], direction="write"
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
                    HtcRegionConfiguration,
                    parse_obj_as(
                        type_=HtcRegionConfiguration,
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
            if _response.status_code == 403:
                raise ForbiddenError(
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
