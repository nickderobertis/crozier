

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.bulk_response import BulkResponse
from ..types.create_affiliation_request import CreateAffiliationRequest
from ..types.create_alter_request import CreateAlterRequest
from ..types.create_relationship_request import CreateRelationshipRequest
from ..types.create_user_request import CreateUserRequest
from ..types.subsystem import Subsystem
from .types.bulk_request_action import BulkRequestAction
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBulkClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def operation(
        self,
        *,
        action: BulkRequestAction,
        alters: typing.Optional[typing.Sequence[str]] = OMIT,
        users: typing.Optional[typing.Sequence[str]] = OMIT,
        relationships: typing.Optional[typing.Sequence[str]] = OMIT,
        affiliations: typing.Optional[typing.Sequence[str]] = OMIT,
        subsystems: typing.Optional[typing.Sequence[str]] = OMIT,
        alter_data: typing.Optional[typing.Sequence[CreateAlterRequest]] = OMIT,
        user_data: typing.Optional[typing.Sequence[CreateUserRequest]] = OMIT,
        relationship_data: typing.Optional[typing.Sequence[CreateRelationshipRequest]] = OMIT,
        affiliation_data: typing.Optional[typing.Sequence[CreateAffiliationRequest]] = OMIT,
        subsystem_data: typing.Optional[typing.Sequence[Subsystem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BulkResponse]:
        """
        Parameters
        ----------
        action : BulkRequestAction
            The bulk operation to perform

        alters : typing.Optional[typing.Sequence[str]]
            Array of alter IDs to fetch, create/update, or delete

        users : typing.Optional[typing.Sequence[str]]
            Array of user IDs to fetch, create/update, or delete

        relationships : typing.Optional[typing.Sequence[str]]
            Array of relationship IDs to fetch, create/update, or delete

        affiliations : typing.Optional[typing.Sequence[str]]
            Array of affiliation IDs to fetch, create/update, or delete

        subsystems : typing.Optional[typing.Sequence[str]]
            Array of subsystem IDs to fetch, create/update, or delete

        alter_data : typing.Optional[typing.Sequence[CreateAlterRequest]]
            Array of alter data for set action (CreateAlterRequest objects)

        user_data : typing.Optional[typing.Sequence[CreateUserRequest]]
            Array of user data for set action

        relationship_data : typing.Optional[typing.Sequence[CreateRelationshipRequest]]
            Array of relationship data for set action

        affiliation_data : typing.Optional[typing.Sequence[CreateAffiliationRequest]]
            Array of affiliation data for set action

        subsystem_data : typing.Optional[typing.Sequence[Subsystem]]
            Array of subsystem data for set action

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BulkResponse]
            Bulk operation results
        """
        _response = self._client_wrapper.httpx_client.request(
            "bulk",
            method="POST",
            json={
                "action": action,
                "alters": alters,
                "users": users,
                "relationships": relationships,
                "affiliations": affiliations,
                "subsystems": subsystems,
                "alterData": convert_and_respect_annotation_metadata(
                    object_=alter_data, annotation=typing.Sequence[CreateAlterRequest], direction="write"
                ),
                "userData": convert_and_respect_annotation_metadata(
                    object_=user_data, annotation=typing.Sequence[CreateUserRequest], direction="write"
                ),
                "relationshipData": convert_and_respect_annotation_metadata(
                    object_=relationship_data, annotation=typing.Sequence[CreateRelationshipRequest], direction="write"
                ),
                "affiliationData": convert_and_respect_annotation_metadata(
                    object_=affiliation_data, annotation=typing.Sequence[CreateAffiliationRequest], direction="write"
                ),
                "subsystemData": convert_and_respect_annotation_metadata(
                    object_=subsystem_data, annotation=typing.Sequence[Subsystem], direction="write"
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
                    BulkResponse,
                    parse_obj_as(
                        type_=BulkResponse,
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


class AsyncRawBulkClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def operation(
        self,
        *,
        action: BulkRequestAction,
        alters: typing.Optional[typing.Sequence[str]] = OMIT,
        users: typing.Optional[typing.Sequence[str]] = OMIT,
        relationships: typing.Optional[typing.Sequence[str]] = OMIT,
        affiliations: typing.Optional[typing.Sequence[str]] = OMIT,
        subsystems: typing.Optional[typing.Sequence[str]] = OMIT,
        alter_data: typing.Optional[typing.Sequence[CreateAlterRequest]] = OMIT,
        user_data: typing.Optional[typing.Sequence[CreateUserRequest]] = OMIT,
        relationship_data: typing.Optional[typing.Sequence[CreateRelationshipRequest]] = OMIT,
        affiliation_data: typing.Optional[typing.Sequence[CreateAffiliationRequest]] = OMIT,
        subsystem_data: typing.Optional[typing.Sequence[Subsystem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BulkResponse]:
        """
        Parameters
        ----------
        action : BulkRequestAction
            The bulk operation to perform

        alters : typing.Optional[typing.Sequence[str]]
            Array of alter IDs to fetch, create/update, or delete

        users : typing.Optional[typing.Sequence[str]]
            Array of user IDs to fetch, create/update, or delete

        relationships : typing.Optional[typing.Sequence[str]]
            Array of relationship IDs to fetch, create/update, or delete

        affiliations : typing.Optional[typing.Sequence[str]]
            Array of affiliation IDs to fetch, create/update, or delete

        subsystems : typing.Optional[typing.Sequence[str]]
            Array of subsystem IDs to fetch, create/update, or delete

        alter_data : typing.Optional[typing.Sequence[CreateAlterRequest]]
            Array of alter data for set action (CreateAlterRequest objects)

        user_data : typing.Optional[typing.Sequence[CreateUserRequest]]
            Array of user data for set action

        relationship_data : typing.Optional[typing.Sequence[CreateRelationshipRequest]]
            Array of relationship data for set action

        affiliation_data : typing.Optional[typing.Sequence[CreateAffiliationRequest]]
            Array of affiliation data for set action

        subsystem_data : typing.Optional[typing.Sequence[Subsystem]]
            Array of subsystem data for set action

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BulkResponse]
            Bulk operation results
        """
        _response = await self._client_wrapper.httpx_client.request(
            "bulk",
            method="POST",
            json={
                "action": action,
                "alters": alters,
                "users": users,
                "relationships": relationships,
                "affiliations": affiliations,
                "subsystems": subsystems,
                "alterData": convert_and_respect_annotation_metadata(
                    object_=alter_data, annotation=typing.Sequence[CreateAlterRequest], direction="write"
                ),
                "userData": convert_and_respect_annotation_metadata(
                    object_=user_data, annotation=typing.Sequence[CreateUserRequest], direction="write"
                ),
                "relationshipData": convert_and_respect_annotation_metadata(
                    object_=relationship_data, annotation=typing.Sequence[CreateRelationshipRequest], direction="write"
                ),
                "affiliationData": convert_and_respect_annotation_metadata(
                    object_=affiliation_data, annotation=typing.Sequence[CreateAffiliationRequest], direction="write"
                ),
                "subsystemData": convert_and_respect_annotation_metadata(
                    object_=subsystem_data, annotation=typing.Sequence[Subsystem], direction="write"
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
                    BulkResponse,
                    parse_obj_as(
                        type_=BulkResponse,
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
