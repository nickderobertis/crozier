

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
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.basics import Basics
from ..types.certificate import Certificate
from ..types.education_entry import EducationEntry
from ..types.http_validation_error import HttpValidationError
from ..types.language import Language
from ..types.master_profile import MasterProfile
from ..types.skill import Skill
from ..types.work_entry import WorkEntry
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMasterClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def read_master(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Optional[MasterProfile]]:
        """
        The workspace's stored master (owner-gated), or **200-null** when none has been saved.
        Deliberately NOT 404 (probe parity with the review-latest GET): the workspace mount and the
        /master editor both probe this on load, and a first-run 404 was console noise for an
        expected state, not a fault.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[MasterProfile]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/master",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[MasterProfile],
                    parse_obj_as(
                        type_=typing.Optional[MasterProfile],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def put_master(
        self,
        workspace_id: str,
        *,
        basics: Basics,
        schema_version: str,
        certificates: typing.Optional[typing.Sequence[Certificate]] = OMIT,
        education: typing.Optional[typing.Sequence[EducationEntry]] = OMIT,
        languages: typing.Optional[typing.Sequence[Language]] = OMIT,
        skills: typing.Optional[typing.Sequence[Skill]] = OMIT,
        work: typing.Optional[typing.Sequence[WorkEntry]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MasterProfile]:
        """
        Owner upserts the workspace's master. 422 on a blank / duplicate / unsafe stable id —
        these are the provenance anchors and must be valid before storage.

        Parameters
        ----------
        workspace_id : str

        basics : Basics

        schema_version : str

        certificates : typing.Optional[typing.Sequence[Certificate]]

        education : typing.Optional[typing.Sequence[EducationEntry]]

        languages : typing.Optional[typing.Sequence[Language]]

        skills : typing.Optional[typing.Sequence[Skill]]

        work : typing.Optional[typing.Sequence[WorkEntry]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MasterProfile]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/master",
            method="PUT",
            json={
                "basics": convert_and_respect_annotation_metadata(object_=basics, annotation=Basics, direction="write"),
                "certificates": convert_and_respect_annotation_metadata(
                    object_=certificates, annotation=typing.Optional[typing.Sequence[Certificate]], direction="write"
                ),
                "education": convert_and_respect_annotation_metadata(
                    object_=education, annotation=typing.Sequence[EducationEntry], direction="write"
                ),
                "languages": convert_and_respect_annotation_metadata(
                    object_=languages, annotation=typing.Sequence[Language], direction="write"
                ),
                "schemaVersion": schema_version,
                "skills": convert_and_respect_annotation_metadata(
                    object_=skills, annotation=typing.Sequence[Skill], direction="write"
                ),
                "work": convert_and_respect_annotation_metadata(
                    object_=work, annotation=typing.Sequence[WorkEntry], direction="write"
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
                    MasterProfile,
                    parse_obj_as(
                        type_=MasterProfile,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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


class AsyncRawMasterClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def read_master(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Optional[MasterProfile]]:
        """
        The workspace's stored master (owner-gated), or **200-null** when none has been saved.
        Deliberately NOT 404 (probe parity with the review-latest GET): the workspace mount and the
        /master editor both probe this on load, and a first-run 404 was console noise for an
        expected state, not a fault.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[MasterProfile]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/master",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[MasterProfile],
                    parse_obj_as(
                        type_=typing.Optional[MasterProfile],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def put_master(
        self,
        workspace_id: str,
        *,
        basics: Basics,
        schema_version: str,
        certificates: typing.Optional[typing.Sequence[Certificate]] = OMIT,
        education: typing.Optional[typing.Sequence[EducationEntry]] = OMIT,
        languages: typing.Optional[typing.Sequence[Language]] = OMIT,
        skills: typing.Optional[typing.Sequence[Skill]] = OMIT,
        work: typing.Optional[typing.Sequence[WorkEntry]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MasterProfile]:
        """
        Owner upserts the workspace's master. 422 on a blank / duplicate / unsafe stable id —
        these are the provenance anchors and must be valid before storage.

        Parameters
        ----------
        workspace_id : str

        basics : Basics

        schema_version : str

        certificates : typing.Optional[typing.Sequence[Certificate]]

        education : typing.Optional[typing.Sequence[EducationEntry]]

        languages : typing.Optional[typing.Sequence[Language]]

        skills : typing.Optional[typing.Sequence[Skill]]

        work : typing.Optional[typing.Sequence[WorkEntry]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MasterProfile]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/master",
            method="PUT",
            json={
                "basics": convert_and_respect_annotation_metadata(object_=basics, annotation=Basics, direction="write"),
                "certificates": convert_and_respect_annotation_metadata(
                    object_=certificates, annotation=typing.Optional[typing.Sequence[Certificate]], direction="write"
                ),
                "education": convert_and_respect_annotation_metadata(
                    object_=education, annotation=typing.Sequence[EducationEntry], direction="write"
                ),
                "languages": convert_and_respect_annotation_metadata(
                    object_=languages, annotation=typing.Sequence[Language], direction="write"
                ),
                "schemaVersion": schema_version,
                "skills": convert_and_respect_annotation_metadata(
                    object_=skills, annotation=typing.Sequence[Skill], direction="write"
                ),
                "work": convert_and_respect_annotation_metadata(
                    object_=work, annotation=typing.Sequence[WorkEntry], direction="write"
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
                    MasterProfile,
                    parse_obj_as(
                        type_=MasterProfile,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
