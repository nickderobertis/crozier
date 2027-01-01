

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
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.discovery_policy import DiscoveryPolicy
from ..types.error import Error
from .types.delete_topologies_by_id_discovery_policy_exclusions_response import (
    DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse,
)
from .types.patch_topologies_by_id_discovery_policy_request_attachments_item import (
    PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem,
)
from .types.patch_topologies_by_id_discovery_policy_request_scope import PatchTopologiesByIdDiscoveryPolicyRequestScope
from .types.patch_topologies_by_id_discovery_policy_response import PatchTopologiesByIdDiscoveryPolicyResponse
from .types.post_topologies_by_id_discovery_policy_exclusions_response import (
    PostTopologiesByIdDiscoveryPolicyExclusionsResponse,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDiscoveryPolicyClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_topologies_by_id_discovery_policy(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DiscoveryPolicy]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DiscoveryPolicy]
            Discovery policy
        """
        _response = self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(id)}/discovery-policy",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiscoveryPolicy,
                    parse_obj_as(
                        type_=DiscoveryPolicy,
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

    def patch_topologies_by_id_discovery_policy(
        self,
        id_path_param: str,
        *,
        scope: PatchTopologiesByIdDiscoveryPolicyRequestScope,
        id: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem]] = OMIT,
        label: typing.Optional[str] = OMIT,
        suppressed_attachments: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PatchTopologiesByIdDiscoveryPolicyResponse]:
        """
        Parameters
        ----------
        id_path_param : str

        scope : PatchTopologiesByIdDiscoveryPolicyRequestScope

        id : typing.Optional[str]

        attachments : typing.Optional[typing.Sequence[PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem]]

        label : typing.Optional[str]

        suppressed_attachments : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PatchTopologiesByIdDiscoveryPolicyResponse]
            Effective policy after update
        """
        _response = self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(id_path_param)}/discovery-policy",
            method="PATCH",
            json={
                "scope": scope,
                "id": id,
                "attachments": convert_and_respect_annotation_metadata(
                    object_=attachments,
                    annotation=typing.Optional[
                        typing.Sequence[PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem]
                    ],
                    direction="write",
                ),
                "label": label,
                "suppressedAttachments": suppressed_attachments,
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
                    PatchTopologiesByIdDiscoveryPolicyResponse,
                    parse_obj_as(
                        type_=PatchTopologiesByIdDiscoveryPolicyResponse,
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
            if _response.status_code == 409:
                raise ConflictError(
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

    def post_topologies_by_id_discovery_policy_exclusions(
        self,
        id: str,
        *,
        mgmt_ip: typing.Optional[str] = OMIT,
        chassis_id: typing.Optional[str] = OMIT,
        sys_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostTopologiesByIdDiscoveryPolicyExclusionsResponse]:
        """
        Parameters
        ----------
        id : str

        mgmt_ip : typing.Optional[str]

        chassis_id : typing.Optional[str]

        sys_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostTopologiesByIdDiscoveryPolicyExclusionsResponse]
            Current exclusions
        """
        _response = self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(id)}/discovery-policy/exclusions",
            method="POST",
            json={
                "mgmtIp": mgmt_ip,
                "chassisId": chassis_id,
                "sysName": sys_name,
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
                    PostTopologiesByIdDiscoveryPolicyExclusionsResponse,
                    parse_obj_as(
                        type_=PostTopologiesByIdDiscoveryPolicyExclusionsResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_topologies_by_id_discovery_policy_exclusions(
        self,
        id: str,
        *,
        mgmt_ip: typing.Optional[str] = OMIT,
        chassis_id: typing.Optional[str] = OMIT,
        sys_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse]:
        """
        Parameters
        ----------
        id : str

        mgmt_ip : typing.Optional[str]

        chassis_id : typing.Optional[str]

        sys_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse]
            Current exclusions
        """
        _response = self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(id)}/discovery-policy/exclusions",
            method="DELETE",
            json={
                "mgmtIp": mgmt_ip,
                "chassisId": chassis_id,
                "sysName": sys_name,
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
                    DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse,
                    parse_obj_as(
                        type_=DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawDiscoveryPolicyClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_topologies_by_id_discovery_policy(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DiscoveryPolicy]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DiscoveryPolicy]
            Discovery policy
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(id)}/discovery-policy",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiscoveryPolicy,
                    parse_obj_as(
                        type_=DiscoveryPolicy,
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

    async def patch_topologies_by_id_discovery_policy(
        self,
        id_path_param: str,
        *,
        scope: PatchTopologiesByIdDiscoveryPolicyRequestScope,
        id: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem]] = OMIT,
        label: typing.Optional[str] = OMIT,
        suppressed_attachments: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PatchTopologiesByIdDiscoveryPolicyResponse]:
        """
        Parameters
        ----------
        id_path_param : str

        scope : PatchTopologiesByIdDiscoveryPolicyRequestScope

        id : typing.Optional[str]

        attachments : typing.Optional[typing.Sequence[PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem]]

        label : typing.Optional[str]

        suppressed_attachments : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PatchTopologiesByIdDiscoveryPolicyResponse]
            Effective policy after update
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(id_path_param)}/discovery-policy",
            method="PATCH",
            json={
                "scope": scope,
                "id": id,
                "attachments": convert_and_respect_annotation_metadata(
                    object_=attachments,
                    annotation=typing.Optional[
                        typing.Sequence[PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem]
                    ],
                    direction="write",
                ),
                "label": label,
                "suppressedAttachments": suppressed_attachments,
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
                    PatchTopologiesByIdDiscoveryPolicyResponse,
                    parse_obj_as(
                        type_=PatchTopologiesByIdDiscoveryPolicyResponse,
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
            if _response.status_code == 409:
                raise ConflictError(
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

    async def post_topologies_by_id_discovery_policy_exclusions(
        self,
        id: str,
        *,
        mgmt_ip: typing.Optional[str] = OMIT,
        chassis_id: typing.Optional[str] = OMIT,
        sys_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostTopologiesByIdDiscoveryPolicyExclusionsResponse]:
        """
        Parameters
        ----------
        id : str

        mgmt_ip : typing.Optional[str]

        chassis_id : typing.Optional[str]

        sys_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostTopologiesByIdDiscoveryPolicyExclusionsResponse]
            Current exclusions
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(id)}/discovery-policy/exclusions",
            method="POST",
            json={
                "mgmtIp": mgmt_ip,
                "chassisId": chassis_id,
                "sysName": sys_name,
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
                    PostTopologiesByIdDiscoveryPolicyExclusionsResponse,
                    parse_obj_as(
                        type_=PostTopologiesByIdDiscoveryPolicyExclusionsResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_topologies_by_id_discovery_policy_exclusions(
        self,
        id: str,
        *,
        mgmt_ip: typing.Optional[str] = OMIT,
        chassis_id: typing.Optional[str] = OMIT,
        sys_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse]:
        """
        Parameters
        ----------
        id : str

        mgmt_ip : typing.Optional[str]

        chassis_id : typing.Optional[str]

        sys_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse]
            Current exclusions
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"topologies/{encode_path_param(id)}/discovery-policy/exclusions",
            method="DELETE",
            json={
                "mgmtIp": mgmt_ip,
                "chassisId": chassis_id,
                "sysName": sys_name,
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
                    DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse,
                    parse_obj_as(
                        type_=DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
