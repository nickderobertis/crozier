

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
from ..types.action import Action
from ..types.bundle import Bundle
from ..types.bundle_list_response import BundleListResponse
from ..types.bundle_output import BundleOutput
from ..types.bundle_schema_version import BundleSchemaVersion
from ..types.claim import Claim
from ..types.credential import Credential
from ..types.definition import Definition
from ..types.error import Error
from ..types.image import Image
from ..types.invocation_image import InvocationImage
from ..types.maintainer import Maintainer
from ..types.parameter import Parameter
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBundlesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_bundles(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        keyword: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BundleListResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        keyword : typing.Optional[str]
            Filter bundles by keyword

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BundleListResponse]
            List of bundles
        """
        _response = self._client_wrapper.httpx_client.request(
            "bundles",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "keyword": keyword,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BundleListResponse,
                    parse_obj_as(
                        type_=BundleListResponse,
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

    def create_bundle(
        self,
        *,
        schema_version: BundleSchemaVersion,
        name: str,
        version: str,
        invocation_images: typing.Sequence[InvocationImage],
        description: typing.Optional[str] = OMIT,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        maintainers: typing.Optional[typing.Sequence[Maintainer]] = OMIT,
        license: typing.Optional[str] = OMIT,
        images: typing.Optional[typing.Dict[str, Image]] = OMIT,
        credentials: typing.Optional[typing.Dict[str, Credential]] = OMIT,
        parameters: typing.Optional[typing.Dict[str, Parameter]] = OMIT,
        definitions: typing.Optional[typing.Dict[str, Definition]] = OMIT,
        outputs: typing.Optional[typing.Dict[str, BundleOutput]] = OMIT,
        actions: typing.Optional[typing.Dict[str, Action]] = OMIT,
        required_extensions: typing.Optional[typing.Sequence[str]] = OMIT,
        custom: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Bundle]:
        """
        Parameters
        ----------
        schema_version : BundleSchemaVersion
            The version of the CNAB specification

        name : str
            The name of this bundle

        version : str
            A SemVer2 version for this bundle

        invocation_images : typing.Sequence[InvocationImage]
            The array of invocation image definitions

        description : typing.Optional[str]
            A description of this bundle, intended for users

        keywords : typing.Optional[typing.Sequence[str]]
            A list of keywords describing the bundle

        maintainers : typing.Optional[typing.Sequence[Maintainer]]
            A list of parties responsible for this bundle

        license : typing.Optional[str]
            The SPDX license code or proprietary license name

        images : typing.Optional[typing.Dict[str, Image]]
            Images used by this bundle

        credentials : typing.Optional[typing.Dict[str, Credential]]
            Credentials to be injected into the invocation image

        parameters : typing.Optional[typing.Dict[str, Parameter]]
            Parameters that can be injected into the invocation image

        definitions : typing.Optional[typing.Dict[str, Definition]]
            JSON Schema definitions for parameters and outputs

        outputs : typing.Optional[typing.Dict[str, BundleOutput]]
            Values produced by executing the invocation image

        actions : typing.Optional[typing.Dict[str, Action]]
            Custom actions that can be triggered on this bundle

        required_extensions : typing.Optional[typing.Sequence[str]]
            Extensions required for this bundle

        custom : typing.Optional[typing.Dict[str, typing.Any]]
            Reserved for custom extensions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Bundle]
            Bundle created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "bundles",
            method="POST",
            json={
                "schemaVersion": schema_version,
                "name": name,
                "version": version,
                "description": description,
                "keywords": keywords,
                "maintainers": convert_and_respect_annotation_metadata(
                    object_=maintainers, annotation=typing.Sequence[Maintainer], direction="write"
                ),
                "license": license,
                "invocationImages": convert_and_respect_annotation_metadata(
                    object_=invocation_images, annotation=typing.Sequence[InvocationImage], direction="write"
                ),
                "images": convert_and_respect_annotation_metadata(
                    object_=images, annotation=typing.Dict[str, Image], direction="write"
                ),
                "credentials": convert_and_respect_annotation_metadata(
                    object_=credentials, annotation=typing.Dict[str, Credential], direction="write"
                ),
                "parameters": convert_and_respect_annotation_metadata(
                    object_=parameters, annotation=typing.Dict[str, Parameter], direction="write"
                ),
                "definitions": convert_and_respect_annotation_metadata(
                    object_=definitions, annotation=typing.Dict[str, Definition], direction="write"
                ),
                "outputs": convert_and_respect_annotation_metadata(
                    object_=outputs, annotation=typing.Dict[str, BundleOutput], direction="write"
                ),
                "actions": convert_and_respect_annotation_metadata(
                    object_=actions, annotation=typing.Dict[str, Action], direction="write"
                ),
                "requiredExtensions": required_extensions,
                "custom": custom,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Bundle,
                    parse_obj_as(
                        type_=Bundle,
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

    def get_bundle(
        self,
        name: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Bundle]:
        """
        Parameters
        ----------
        name : str
            Bundle name

        version : typing.Optional[str]
            Specific version to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Bundle]
            Bundle details
        """
        _response = self._client_wrapper.httpx_client.request(
            f"bundles/{encode_path_param(name)}",
            method="GET",
            params={
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Bundle,
                    parse_obj_as(
                        type_=Bundle,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_bundle(
        self,
        name_: str,
        *,
        schema_version: BundleSchemaVersion,
        name: str,
        version: str,
        invocation_images: typing.Sequence[InvocationImage],
        description: typing.Optional[str] = OMIT,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        maintainers: typing.Optional[typing.Sequence[Maintainer]] = OMIT,
        license: typing.Optional[str] = OMIT,
        images: typing.Optional[typing.Dict[str, Image]] = OMIT,
        credentials: typing.Optional[typing.Dict[str, Credential]] = OMIT,
        parameters: typing.Optional[typing.Dict[str, Parameter]] = OMIT,
        definitions: typing.Optional[typing.Dict[str, Definition]] = OMIT,
        outputs: typing.Optional[typing.Dict[str, BundleOutput]] = OMIT,
        actions: typing.Optional[typing.Dict[str, Action]] = OMIT,
        required_extensions: typing.Optional[typing.Sequence[str]] = OMIT,
        custom: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Bundle]:
        """
        Parameters
        ----------
        name_ : str
            Bundle name

        schema_version : BundleSchemaVersion
            The version of the CNAB specification

        name : str
            The name of this bundle

        version : str
            A SemVer2 version for this bundle

        invocation_images : typing.Sequence[InvocationImage]
            The array of invocation image definitions

        description : typing.Optional[str]
            A description of this bundle, intended for users

        keywords : typing.Optional[typing.Sequence[str]]
            A list of keywords describing the bundle

        maintainers : typing.Optional[typing.Sequence[Maintainer]]
            A list of parties responsible for this bundle

        license : typing.Optional[str]
            The SPDX license code or proprietary license name

        images : typing.Optional[typing.Dict[str, Image]]
            Images used by this bundle

        credentials : typing.Optional[typing.Dict[str, Credential]]
            Credentials to be injected into the invocation image

        parameters : typing.Optional[typing.Dict[str, Parameter]]
            Parameters that can be injected into the invocation image

        definitions : typing.Optional[typing.Dict[str, Definition]]
            JSON Schema definitions for parameters and outputs

        outputs : typing.Optional[typing.Dict[str, BundleOutput]]
            Values produced by executing the invocation image

        actions : typing.Optional[typing.Dict[str, Action]]
            Custom actions that can be triggered on this bundle

        required_extensions : typing.Optional[typing.Sequence[str]]
            Extensions required for this bundle

        custom : typing.Optional[typing.Dict[str, typing.Any]]
            Reserved for custom extensions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Bundle]
            Bundle updated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"bundles/{encode_path_param(name_)}",
            method="PUT",
            json={
                "schemaVersion": schema_version,
                "name": name,
                "version": version,
                "description": description,
                "keywords": keywords,
                "maintainers": convert_and_respect_annotation_metadata(
                    object_=maintainers, annotation=typing.Sequence[Maintainer], direction="write"
                ),
                "license": license,
                "invocationImages": convert_and_respect_annotation_metadata(
                    object_=invocation_images, annotation=typing.Sequence[InvocationImage], direction="write"
                ),
                "images": convert_and_respect_annotation_metadata(
                    object_=images, annotation=typing.Dict[str, Image], direction="write"
                ),
                "credentials": convert_and_respect_annotation_metadata(
                    object_=credentials, annotation=typing.Dict[str, Credential], direction="write"
                ),
                "parameters": convert_and_respect_annotation_metadata(
                    object_=parameters, annotation=typing.Dict[str, Parameter], direction="write"
                ),
                "definitions": convert_and_respect_annotation_metadata(
                    object_=definitions, annotation=typing.Dict[str, Definition], direction="write"
                ),
                "outputs": convert_and_respect_annotation_metadata(
                    object_=outputs, annotation=typing.Dict[str, BundleOutput], direction="write"
                ),
                "actions": convert_and_respect_annotation_metadata(
                    object_=actions, annotation=typing.Dict[str, Action], direction="write"
                ),
                "requiredExtensions": required_extensions,
                "custom": custom,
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
                    Bundle,
                    parse_obj_as(
                        type_=Bundle,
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

    def delete_bundle(
        self,
        name: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str
            Bundle name

        version : typing.Optional[str]
            Specific version to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"bundles/{encode_path_param(name)}",
            method="DELETE",
            params={
                "version": version,
            },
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def execute_bundle_action(
        self,
        name: str,
        action: str,
        *,
        parameters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credentials: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Claim]:
        """
        Parameters
        ----------
        name : str
            Bundle name

        action : str
            Action to execute (install, upgrade, uninstall, or custom action)

        parameters : typing.Optional[typing.Dict[str, typing.Any]]
            Parameter values for the action

        credentials : typing.Optional[typing.Dict[str, str]]
            Credential values for the action

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Claim]
            Action accepted for execution
        """
        _response = self._client_wrapper.httpx_client.request(
            f"bundles/{encode_path_param(name)}/actions/{encode_path_param(action)}",
            method="POST",
            json={
                "parameters": parameters,
                "credentials": credentials,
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
                    Claim,
                    parse_obj_as(
                        type_=Claim,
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


class AsyncRawBundlesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_bundles(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        keyword: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BundleListResponse]:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        keyword : typing.Optional[str]
            Filter bundles by keyword

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BundleListResponse]
            List of bundles
        """
        _response = await self._client_wrapper.httpx_client.request(
            "bundles",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "keyword": keyword,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BundleListResponse,
                    parse_obj_as(
                        type_=BundleListResponse,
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

    async def create_bundle(
        self,
        *,
        schema_version: BundleSchemaVersion,
        name: str,
        version: str,
        invocation_images: typing.Sequence[InvocationImage],
        description: typing.Optional[str] = OMIT,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        maintainers: typing.Optional[typing.Sequence[Maintainer]] = OMIT,
        license: typing.Optional[str] = OMIT,
        images: typing.Optional[typing.Dict[str, Image]] = OMIT,
        credentials: typing.Optional[typing.Dict[str, Credential]] = OMIT,
        parameters: typing.Optional[typing.Dict[str, Parameter]] = OMIT,
        definitions: typing.Optional[typing.Dict[str, Definition]] = OMIT,
        outputs: typing.Optional[typing.Dict[str, BundleOutput]] = OMIT,
        actions: typing.Optional[typing.Dict[str, Action]] = OMIT,
        required_extensions: typing.Optional[typing.Sequence[str]] = OMIT,
        custom: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Bundle]:
        """
        Parameters
        ----------
        schema_version : BundleSchemaVersion
            The version of the CNAB specification

        name : str
            The name of this bundle

        version : str
            A SemVer2 version for this bundle

        invocation_images : typing.Sequence[InvocationImage]
            The array of invocation image definitions

        description : typing.Optional[str]
            A description of this bundle, intended for users

        keywords : typing.Optional[typing.Sequence[str]]
            A list of keywords describing the bundle

        maintainers : typing.Optional[typing.Sequence[Maintainer]]
            A list of parties responsible for this bundle

        license : typing.Optional[str]
            The SPDX license code or proprietary license name

        images : typing.Optional[typing.Dict[str, Image]]
            Images used by this bundle

        credentials : typing.Optional[typing.Dict[str, Credential]]
            Credentials to be injected into the invocation image

        parameters : typing.Optional[typing.Dict[str, Parameter]]
            Parameters that can be injected into the invocation image

        definitions : typing.Optional[typing.Dict[str, Definition]]
            JSON Schema definitions for parameters and outputs

        outputs : typing.Optional[typing.Dict[str, BundleOutput]]
            Values produced by executing the invocation image

        actions : typing.Optional[typing.Dict[str, Action]]
            Custom actions that can be triggered on this bundle

        required_extensions : typing.Optional[typing.Sequence[str]]
            Extensions required for this bundle

        custom : typing.Optional[typing.Dict[str, typing.Any]]
            Reserved for custom extensions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Bundle]
            Bundle created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "bundles",
            method="POST",
            json={
                "schemaVersion": schema_version,
                "name": name,
                "version": version,
                "description": description,
                "keywords": keywords,
                "maintainers": convert_and_respect_annotation_metadata(
                    object_=maintainers, annotation=typing.Sequence[Maintainer], direction="write"
                ),
                "license": license,
                "invocationImages": convert_and_respect_annotation_metadata(
                    object_=invocation_images, annotation=typing.Sequence[InvocationImage], direction="write"
                ),
                "images": convert_and_respect_annotation_metadata(
                    object_=images, annotation=typing.Dict[str, Image], direction="write"
                ),
                "credentials": convert_and_respect_annotation_metadata(
                    object_=credentials, annotation=typing.Dict[str, Credential], direction="write"
                ),
                "parameters": convert_and_respect_annotation_metadata(
                    object_=parameters, annotation=typing.Dict[str, Parameter], direction="write"
                ),
                "definitions": convert_and_respect_annotation_metadata(
                    object_=definitions, annotation=typing.Dict[str, Definition], direction="write"
                ),
                "outputs": convert_and_respect_annotation_metadata(
                    object_=outputs, annotation=typing.Dict[str, BundleOutput], direction="write"
                ),
                "actions": convert_and_respect_annotation_metadata(
                    object_=actions, annotation=typing.Dict[str, Action], direction="write"
                ),
                "requiredExtensions": required_extensions,
                "custom": custom,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Bundle,
                    parse_obj_as(
                        type_=Bundle,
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

    async def get_bundle(
        self,
        name: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Bundle]:
        """
        Parameters
        ----------
        name : str
            Bundle name

        version : typing.Optional[str]
            Specific version to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Bundle]
            Bundle details
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"bundles/{encode_path_param(name)}",
            method="GET",
            params={
                "version": version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Bundle,
                    parse_obj_as(
                        type_=Bundle,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_bundle(
        self,
        name_: str,
        *,
        schema_version: BundleSchemaVersion,
        name: str,
        version: str,
        invocation_images: typing.Sequence[InvocationImage],
        description: typing.Optional[str] = OMIT,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        maintainers: typing.Optional[typing.Sequence[Maintainer]] = OMIT,
        license: typing.Optional[str] = OMIT,
        images: typing.Optional[typing.Dict[str, Image]] = OMIT,
        credentials: typing.Optional[typing.Dict[str, Credential]] = OMIT,
        parameters: typing.Optional[typing.Dict[str, Parameter]] = OMIT,
        definitions: typing.Optional[typing.Dict[str, Definition]] = OMIT,
        outputs: typing.Optional[typing.Dict[str, BundleOutput]] = OMIT,
        actions: typing.Optional[typing.Dict[str, Action]] = OMIT,
        required_extensions: typing.Optional[typing.Sequence[str]] = OMIT,
        custom: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Bundle]:
        """
        Parameters
        ----------
        name_ : str
            Bundle name

        schema_version : BundleSchemaVersion
            The version of the CNAB specification

        name : str
            The name of this bundle

        version : str
            A SemVer2 version for this bundle

        invocation_images : typing.Sequence[InvocationImage]
            The array of invocation image definitions

        description : typing.Optional[str]
            A description of this bundle, intended for users

        keywords : typing.Optional[typing.Sequence[str]]
            A list of keywords describing the bundle

        maintainers : typing.Optional[typing.Sequence[Maintainer]]
            A list of parties responsible for this bundle

        license : typing.Optional[str]
            The SPDX license code or proprietary license name

        images : typing.Optional[typing.Dict[str, Image]]
            Images used by this bundle

        credentials : typing.Optional[typing.Dict[str, Credential]]
            Credentials to be injected into the invocation image

        parameters : typing.Optional[typing.Dict[str, Parameter]]
            Parameters that can be injected into the invocation image

        definitions : typing.Optional[typing.Dict[str, Definition]]
            JSON Schema definitions for parameters and outputs

        outputs : typing.Optional[typing.Dict[str, BundleOutput]]
            Values produced by executing the invocation image

        actions : typing.Optional[typing.Dict[str, Action]]
            Custom actions that can be triggered on this bundle

        required_extensions : typing.Optional[typing.Sequence[str]]
            Extensions required for this bundle

        custom : typing.Optional[typing.Dict[str, typing.Any]]
            Reserved for custom extensions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Bundle]
            Bundle updated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"bundles/{encode_path_param(name_)}",
            method="PUT",
            json={
                "schemaVersion": schema_version,
                "name": name,
                "version": version,
                "description": description,
                "keywords": keywords,
                "maintainers": convert_and_respect_annotation_metadata(
                    object_=maintainers, annotation=typing.Sequence[Maintainer], direction="write"
                ),
                "license": license,
                "invocationImages": convert_and_respect_annotation_metadata(
                    object_=invocation_images, annotation=typing.Sequence[InvocationImage], direction="write"
                ),
                "images": convert_and_respect_annotation_metadata(
                    object_=images, annotation=typing.Dict[str, Image], direction="write"
                ),
                "credentials": convert_and_respect_annotation_metadata(
                    object_=credentials, annotation=typing.Dict[str, Credential], direction="write"
                ),
                "parameters": convert_and_respect_annotation_metadata(
                    object_=parameters, annotation=typing.Dict[str, Parameter], direction="write"
                ),
                "definitions": convert_and_respect_annotation_metadata(
                    object_=definitions, annotation=typing.Dict[str, Definition], direction="write"
                ),
                "outputs": convert_and_respect_annotation_metadata(
                    object_=outputs, annotation=typing.Dict[str, BundleOutput], direction="write"
                ),
                "actions": convert_and_respect_annotation_metadata(
                    object_=actions, annotation=typing.Dict[str, Action], direction="write"
                ),
                "requiredExtensions": required_extensions,
                "custom": custom,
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
                    Bundle,
                    parse_obj_as(
                        type_=Bundle,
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

    async def delete_bundle(
        self,
        name: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str
            Bundle name

        version : typing.Optional[str]
            Specific version to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"bundles/{encode_path_param(name)}",
            method="DELETE",
            params={
                "version": version,
            },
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def execute_bundle_action(
        self,
        name: str,
        action: str,
        *,
        parameters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credentials: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Claim]:
        """
        Parameters
        ----------
        name : str
            Bundle name

        action : str
            Action to execute (install, upgrade, uninstall, or custom action)

        parameters : typing.Optional[typing.Dict[str, typing.Any]]
            Parameter values for the action

        credentials : typing.Optional[typing.Dict[str, str]]
            Credential values for the action

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Claim]
            Action accepted for execution
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"bundles/{encode_path_param(name)}/actions/{encode_path_param(action)}",
            method="POST",
            json={
                "parameters": parameters,
                "credentials": credentials,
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
                    Claim,
                    parse_obj_as(
                        type_=Claim,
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
