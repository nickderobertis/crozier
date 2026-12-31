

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
from ..types.generic_error import GenericError
from ..types.scep_profiles import ScepProfiles
from ..types.scep_profiles_algorithm import ScepProfilesAlgorithm
from ..types.scep_profiles_certificate_attributes import ScepProfilesCertificateAttributes
from ..types.scep_profiles_scep_challenge import ScepProfilesScepChallenge
from .types.get_sse_config_v1scep_profiles_request_folder import GetSseConfigV1ScepProfilesRequestFolder
from .types.get_sse_config_v1scep_profiles_response import GetSseConfigV1ScepProfilesResponse
from .types.post_sse_config_v1scep_profiles_request_type import PostSseConfigV1ScepProfilesRequestType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawScepProfilesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_sse_config_v1scep_profiles(
        self,
        *,
        folder: GetSseConfigV1ScepProfilesRequestFolder,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetSseConfigV1ScepProfilesResponse]:
        """
        List all SCEP profiles.

        Parameters
        ----------
        folder : GetSseConfigV1ScepProfilesRequestFolder
            The folder on which you want to perform this operation.

        limit : typing.Optional[float]
            The maximum number of result objects to return per page.

        offset : typing.Optional[float]
            The offset of the result entry.

        name : typing.Optional[str]
            The name of the entry.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetSseConfigV1ScepProfilesResponse]
            List of SCEP profiles
        """
        _response = self._client_wrapper.httpx_client.request(
            "sse/config/v1/scep-profiles",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "name": name,
                "folder": folder,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSseConfigV1ScepProfilesResponse,
                    parse_obj_as(
                        type_=GetSseConfigV1ScepProfilesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    def post_sse_config_v1scep_profiles(
        self,
        *,
        type: PostSseConfigV1ScepProfilesRequestType,
        ca_identity_name: str,
        digest: str,
        name: str,
        scep_url: str,
        algorithm: typing.Optional[ScepProfilesAlgorithm] = OMIT,
        certificate_attributes: typing.Optional[ScepProfilesCertificateAttributes] = OMIT,
        fingerprint: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        scep_ca_cert: typing.Optional[str] = OMIT,
        scep_challenge: typing.Optional[ScepProfilesScepChallenge] = OMIT,
        scep_client_cert: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        use_as_digital_signature: typing.Optional[bool] = OMIT,
        use_for_key_encipherment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Create an SCEP profile.

        Parameters
        ----------
        type : PostSseConfigV1ScepProfilesRequestType
            The type of the schema node

        ca_identity_name : str

        digest : str

        name : str
            alphanumeric string [ 0-9a-zA-Z._-]

        scep_url : str

        algorithm : typing.Optional[ScepProfilesAlgorithm]

        certificate_attributes : typing.Optional[ScepProfilesCertificateAttributes]

        fingerprint : typing.Optional[str]

        id : typing.Optional[str]
            uuid of the resource

        scep_ca_cert : typing.Optional[str]

        scep_challenge : typing.Optional[ScepProfilesScepChallenge]

        scep_client_cert : typing.Optional[str]

        subject : typing.Optional[str]

        use_as_digital_signature : typing.Optional[bool]

        use_for_key_encipherment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "sse/config/v1/scep-profiles",
            method="POST",
            params={
                "type": type,
            },
            json={
                "algorithm": convert_and_respect_annotation_metadata(
                    object_=algorithm, annotation=ScepProfilesAlgorithm, direction="write"
                ),
                "ca_identity_name": ca_identity_name,
                "certificate_attributes": convert_and_respect_annotation_metadata(
                    object_=certificate_attributes, annotation=ScepProfilesCertificateAttributes, direction="write"
                ),
                "digest": digest,
                "fingerprint": fingerprint,
                "id": id,
                "name": name,
                "scep_ca_cert": scep_ca_cert,
                "scep_challenge": convert_and_respect_annotation_metadata(
                    object_=scep_challenge, annotation=ScepProfilesScepChallenge, direction="write"
                ),
                "scep_client_cert": scep_client_cert,
                "scep_url": scep_url,
                "subject": subject,
                "use_as_digital_signature": use_as_digital_signature,
                "use_for_key_encipherment": use_for_key_encipherment,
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
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    def get_sse_config_v1scep_profiles_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[ScepProfiles]]:
        """
        Get an SCEP profile.

        Parameters
        ----------
        id : str
            The resource's unique identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ScepProfiles]]
            Get the scep profile by id.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sse/config/v1/scep-profiles/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ScepProfiles],
                    parse_obj_as(
                        type_=typing.List[ScepProfiles],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    def put_sse_config_v1scep_profiles_id(
        self,
        id_: str,
        *,
        ca_identity_name: str,
        digest: str,
        name: str,
        scep_url: str,
        algorithm: typing.Optional[ScepProfilesAlgorithm] = OMIT,
        certificate_attributes: typing.Optional[ScepProfilesCertificateAttributes] = OMIT,
        fingerprint: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        scep_ca_cert: typing.Optional[str] = OMIT,
        scep_challenge: typing.Optional[ScepProfilesScepChallenge] = OMIT,
        scep_client_cert: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        use_as_digital_signature: typing.Optional[bool] = OMIT,
        use_for_key_encipherment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Modify a SCEP profile.

        Parameters
        ----------
        id_ : str
            The resource's unique identifier.

        ca_identity_name : str

        digest : str

        name : str
            alphanumeric string [ 0-9a-zA-Z._-]

        scep_url : str

        algorithm : typing.Optional[ScepProfilesAlgorithm]

        certificate_attributes : typing.Optional[ScepProfilesCertificateAttributes]

        fingerprint : typing.Optional[str]

        id : typing.Optional[str]
            uuid of the resource

        scep_ca_cert : typing.Optional[str]

        scep_challenge : typing.Optional[ScepProfilesScepChallenge]

        scep_client_cert : typing.Optional[str]

        subject : typing.Optional[str]

        use_as_digital_signature : typing.Optional[bool]

        use_for_key_encipherment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sse/config/v1/scep-profiles/{encode_path_param(id_)}",
            method="PUT",
            json={
                "algorithm": convert_and_respect_annotation_metadata(
                    object_=algorithm, annotation=ScepProfilesAlgorithm, direction="write"
                ),
                "ca_identity_name": ca_identity_name,
                "certificate_attributes": convert_and_respect_annotation_metadata(
                    object_=certificate_attributes, annotation=ScepProfilesCertificateAttributes, direction="write"
                ),
                "digest": digest,
                "fingerprint": fingerprint,
                "id": id,
                "name": name,
                "scep_ca_cert": scep_ca_cert,
                "scep_challenge": convert_and_respect_annotation_metadata(
                    object_=scep_challenge, annotation=ScepProfilesScepChallenge, direction="write"
                ),
                "scep_client_cert": scep_client_cert,
                "scep_url": scep_url,
                "subject": subject,
                "use_as_digital_signature": use_as_digital_signature,
                "use_for_key_encipherment": use_for_key_encipherment,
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
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    def delete_sse_config_v1scep_profiles_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a SCEP profile.

        Parameters
        ----------
        id : str
            The resource's unique identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sse/config/v1/scep-profiles/{encode_path_param(id)}",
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
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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


class AsyncRawScepProfilesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_sse_config_v1scep_profiles(
        self,
        *,
        folder: GetSseConfigV1ScepProfilesRequestFolder,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetSseConfigV1ScepProfilesResponse]:
        """
        List all SCEP profiles.

        Parameters
        ----------
        folder : GetSseConfigV1ScepProfilesRequestFolder
            The folder on which you want to perform this operation.

        limit : typing.Optional[float]
            The maximum number of result objects to return per page.

        offset : typing.Optional[float]
            The offset of the result entry.

        name : typing.Optional[str]
            The name of the entry.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetSseConfigV1ScepProfilesResponse]
            List of SCEP profiles
        """
        _response = await self._client_wrapper.httpx_client.request(
            "sse/config/v1/scep-profiles",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "name": name,
                "folder": folder,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSseConfigV1ScepProfilesResponse,
                    parse_obj_as(
                        type_=GetSseConfigV1ScepProfilesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    async def post_sse_config_v1scep_profiles(
        self,
        *,
        type: PostSseConfigV1ScepProfilesRequestType,
        ca_identity_name: str,
        digest: str,
        name: str,
        scep_url: str,
        algorithm: typing.Optional[ScepProfilesAlgorithm] = OMIT,
        certificate_attributes: typing.Optional[ScepProfilesCertificateAttributes] = OMIT,
        fingerprint: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        scep_ca_cert: typing.Optional[str] = OMIT,
        scep_challenge: typing.Optional[ScepProfilesScepChallenge] = OMIT,
        scep_client_cert: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        use_as_digital_signature: typing.Optional[bool] = OMIT,
        use_for_key_encipherment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Create an SCEP profile.

        Parameters
        ----------
        type : PostSseConfigV1ScepProfilesRequestType
            The type of the schema node

        ca_identity_name : str

        digest : str

        name : str
            alphanumeric string [ 0-9a-zA-Z._-]

        scep_url : str

        algorithm : typing.Optional[ScepProfilesAlgorithm]

        certificate_attributes : typing.Optional[ScepProfilesCertificateAttributes]

        fingerprint : typing.Optional[str]

        id : typing.Optional[str]
            uuid of the resource

        scep_ca_cert : typing.Optional[str]

        scep_challenge : typing.Optional[ScepProfilesScepChallenge]

        scep_client_cert : typing.Optional[str]

        subject : typing.Optional[str]

        use_as_digital_signature : typing.Optional[bool]

        use_for_key_encipherment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "sse/config/v1/scep-profiles",
            method="POST",
            params={
                "type": type,
            },
            json={
                "algorithm": convert_and_respect_annotation_metadata(
                    object_=algorithm, annotation=ScepProfilesAlgorithm, direction="write"
                ),
                "ca_identity_name": ca_identity_name,
                "certificate_attributes": convert_and_respect_annotation_metadata(
                    object_=certificate_attributes, annotation=ScepProfilesCertificateAttributes, direction="write"
                ),
                "digest": digest,
                "fingerprint": fingerprint,
                "id": id,
                "name": name,
                "scep_ca_cert": scep_ca_cert,
                "scep_challenge": convert_and_respect_annotation_metadata(
                    object_=scep_challenge, annotation=ScepProfilesScepChallenge, direction="write"
                ),
                "scep_client_cert": scep_client_cert,
                "scep_url": scep_url,
                "subject": subject,
                "use_as_digital_signature": use_as_digital_signature,
                "use_for_key_encipherment": use_for_key_encipherment,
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
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    async def get_sse_config_v1scep_profiles_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[ScepProfiles]]:
        """
        Get an SCEP profile.

        Parameters
        ----------
        id : str
            The resource's unique identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ScepProfiles]]
            Get the scep profile by id.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sse/config/v1/scep-profiles/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ScepProfiles],
                    parse_obj_as(
                        type_=typing.List[ScepProfiles],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    async def put_sse_config_v1scep_profiles_id(
        self,
        id_: str,
        *,
        ca_identity_name: str,
        digest: str,
        name: str,
        scep_url: str,
        algorithm: typing.Optional[ScepProfilesAlgorithm] = OMIT,
        certificate_attributes: typing.Optional[ScepProfilesCertificateAttributes] = OMIT,
        fingerprint: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        scep_ca_cert: typing.Optional[str] = OMIT,
        scep_challenge: typing.Optional[ScepProfilesScepChallenge] = OMIT,
        scep_client_cert: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        use_as_digital_signature: typing.Optional[bool] = OMIT,
        use_for_key_encipherment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Modify a SCEP profile.

        Parameters
        ----------
        id_ : str
            The resource's unique identifier.

        ca_identity_name : str

        digest : str

        name : str
            alphanumeric string [ 0-9a-zA-Z._-]

        scep_url : str

        algorithm : typing.Optional[ScepProfilesAlgorithm]

        certificate_attributes : typing.Optional[ScepProfilesCertificateAttributes]

        fingerprint : typing.Optional[str]

        id : typing.Optional[str]
            uuid of the resource

        scep_ca_cert : typing.Optional[str]

        scep_challenge : typing.Optional[ScepProfilesScepChallenge]

        scep_client_cert : typing.Optional[str]

        subject : typing.Optional[str]

        use_as_digital_signature : typing.Optional[bool]

        use_for_key_encipherment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sse/config/v1/scep-profiles/{encode_path_param(id_)}",
            method="PUT",
            json={
                "algorithm": convert_and_respect_annotation_metadata(
                    object_=algorithm, annotation=ScepProfilesAlgorithm, direction="write"
                ),
                "ca_identity_name": ca_identity_name,
                "certificate_attributes": convert_and_respect_annotation_metadata(
                    object_=certificate_attributes, annotation=ScepProfilesCertificateAttributes, direction="write"
                ),
                "digest": digest,
                "fingerprint": fingerprint,
                "id": id,
                "name": name,
                "scep_ca_cert": scep_ca_cert,
                "scep_challenge": convert_and_respect_annotation_metadata(
                    object_=scep_challenge, annotation=ScepProfilesScepChallenge, direction="write"
                ),
                "scep_client_cert": scep_client_cert,
                "scep_url": scep_url,
                "subject": subject,
                "use_as_digital_signature": use_as_digital_signature,
                "use_for_key_encipherment": use_for_key_encipherment,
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
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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

    async def delete_sse_config_v1scep_profiles_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a SCEP profile.

        Parameters
        ----------
        id : str
            The resource's unique identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sse/config/v1/scep-profiles/{encode_path_param(id)}",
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
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GenericError,
                        parse_obj_as(
                            type_=GenericError,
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
