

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
from ..types.manifest import Manifest
from ..types.manifest_id import ManifestId
from .types.list_installed_manifests_response import ListInstalledManifestsResponse
from .types.put_manifest_payload_deployed_to_item import PutManifestPayloadDeployedToItem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawManifestsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_installed_manifests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListInstalledManifestsResponse]:
        """
        List Blueprint Manifests installed to the organization

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListInstalledManifestsResponse]
            Installed Blueprint Manifests in the organization
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/blueprint-manifest/manifests",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListInstalledManifestsResponse,
                    parse_obj_as(
                        type_=ListInstalledManifestsResponse,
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

    def get_manifest(
        self, manifest_id: ManifestId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Manifest]:
        """
        Get installed Manifest by ID

        Parameters
        ----------
        manifest_id : ManifestId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Manifest]
            Installed Blueprint Manifest in the Organization
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/manifests/{encode_path_param(manifest_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Manifest,
                    parse_obj_as(
                        type_=Manifest,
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

    def update_manifest(
        self,
        manifest_id: ManifestId,
        *,
        source_blueprint_name: typing.Optional[str] = OMIT,
        markdown: typing.Optional[str] = OMIT,
        ready_resources: typing.Optional[typing.Sequence[str]] = OMIT,
        deployed_to: typing.Optional[typing.Sequence[PutManifestPayloadDeployedToItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Manifest]:
        """
        Update an installed manifest

        Parameters
        ----------
        manifest_id : ManifestId

        source_blueprint_name : typing.Optional[str]
            Name of the source blueprint

        markdown : typing.Optional[str]
            Markdown content of the manifest

        ready_resources : typing.Optional[typing.Sequence[str]]
            Array of ids of resources selected to be ready by the user

        deployed_to : typing.Optional[typing.Sequence[PutManifestPayloadDeployedToItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Manifest]
            The updated Manifest
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/manifests/{encode_path_param(manifest_id)}",
            method="PUT",
            json={
                "source_blueprint_name": source_blueprint_name,
                "markdown": markdown,
                "ready_resources": ready_resources,
                "deployed_to": convert_and_respect_annotation_metadata(
                    object_=deployed_to, annotation=typing.Sequence[PutManifestPayloadDeployedToItem], direction="write"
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
                    Manifest,
                    parse_obj_as(
                        type_=Manifest,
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

    def delete_manifest(
        self, manifest_id: ManifestId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Manifest]:
        """
        Remove installed manifest from the org

        Note that this does not delete the installed resources of the Manifest!

        Parameters
        ----------
        manifest_id : ManifestId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Manifest]
            The deleted Manifest
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/manifests/{encode_path_param(manifest_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Manifest,
                    parse_obj_as(
                        type_=Manifest,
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


class AsyncRawManifestsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_installed_manifests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListInstalledManifestsResponse]:
        """
        List Blueprint Manifests installed to the organization

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListInstalledManifestsResponse]
            Installed Blueprint Manifests in the organization
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/blueprint-manifest/manifests",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListInstalledManifestsResponse,
                    parse_obj_as(
                        type_=ListInstalledManifestsResponse,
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

    async def get_manifest(
        self, manifest_id: ManifestId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Manifest]:
        """
        Get installed Manifest by ID

        Parameters
        ----------
        manifest_id : ManifestId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Manifest]
            Installed Blueprint Manifest in the Organization
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/manifests/{encode_path_param(manifest_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Manifest,
                    parse_obj_as(
                        type_=Manifest,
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

    async def update_manifest(
        self,
        manifest_id: ManifestId,
        *,
        source_blueprint_name: typing.Optional[str] = OMIT,
        markdown: typing.Optional[str] = OMIT,
        ready_resources: typing.Optional[typing.Sequence[str]] = OMIT,
        deployed_to: typing.Optional[typing.Sequence[PutManifestPayloadDeployedToItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Manifest]:
        """
        Update an installed manifest

        Parameters
        ----------
        manifest_id : ManifestId

        source_blueprint_name : typing.Optional[str]
            Name of the source blueprint

        markdown : typing.Optional[str]
            Markdown content of the manifest

        ready_resources : typing.Optional[typing.Sequence[str]]
            Array of ids of resources selected to be ready by the user

        deployed_to : typing.Optional[typing.Sequence[PutManifestPayloadDeployedToItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Manifest]
            The updated Manifest
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/manifests/{encode_path_param(manifest_id)}",
            method="PUT",
            json={
                "source_blueprint_name": source_blueprint_name,
                "markdown": markdown,
                "ready_resources": ready_resources,
                "deployed_to": convert_and_respect_annotation_metadata(
                    object_=deployed_to, annotation=typing.Sequence[PutManifestPayloadDeployedToItem], direction="write"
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
                    Manifest,
                    parse_obj_as(
                        type_=Manifest,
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

    async def delete_manifest(
        self, manifest_id: ManifestId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Manifest]:
        """
        Remove installed manifest from the org

        Note that this does not delete the installed resources of the Manifest!

        Parameters
        ----------
        manifest_id : ManifestId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Manifest]
            The deleted Manifest
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/blueprint-manifest/manifests/{encode_path_param(manifest_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Manifest,
                    parse_obj_as(
                        type_=Manifest,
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
