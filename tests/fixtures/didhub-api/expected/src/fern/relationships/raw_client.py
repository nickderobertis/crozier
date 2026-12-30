

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.paginated_relationship_response import PaginatedRelationshipResponse
from ..types.relationship import Relationship
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawRelationshipsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_relationships(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        alter_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedRelationshipResponse]:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        alter_id : typing.Optional[str]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedRelationshipResponse]
            Relationships
        """
        _response = self._client_wrapper.httpx_client.request(
            "relationships",
            method="GET",
            params={
                "page": page,
                "perPage": per_page,
                "alterId": alter_id,
                "userId": user_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedRelationshipResponse,
                    parse_obj_as(
                        type_=PaginatedRelationshipResponse,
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

    def create_relationship(
        self,
        *,
        relation_type: str,
        side_a_user_id: typing.Optional[str] = OMIT,
        side_a_alter_id: typing.Optional[str] = OMIT,
        side_b_user_id: typing.Optional[str] = OMIT,
        side_b_alter_id: typing.Optional[str] = OMIT,
        past_life: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Relationship]:
        """
        Parameters
        ----------
        relation_type : str
            Type of relationship

        side_a_user_id : typing.Optional[str]

        side_a_alter_id : typing.Optional[str]

        side_b_user_id : typing.Optional[str]

        side_b_alter_id : typing.Optional[str]

        past_life : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Relationship]
            Created relationship
        """
        _response = self._client_wrapper.httpx_client.request(
            "relationships",
            method="POST",
            json={
                "relationType": relation_type,
                "sideAUserId": side_a_user_id,
                "sideAAlterId": side_a_alter_id,
                "sideBUserId": side_b_user_id,
                "sideBAlterId": side_b_alter_id,
                "pastLife": past_life,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Relationship,
                    parse_obj_as(
                        type_=Relationship,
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

    def delete_relationship(
        self, relationship_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        relationship_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"relationships/{encode_path_param(relationship_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_relationship(
        self,
        relationship_id: str,
        *,
        relation_type: typing.Optional[str] = OMIT,
        side_a_user_id: typing.Optional[str] = OMIT,
        side_a_alter_id: typing.Optional[str] = OMIT,
        side_b_user_id: typing.Optional[str] = OMIT,
        side_b_alter_id: typing.Optional[str] = OMIT,
        past_life: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Relationship]:
        """
        Parameters
        ----------
        relationship_id : str

        relation_type : typing.Optional[str]

        side_a_user_id : typing.Optional[str]

        side_a_alter_id : typing.Optional[str]

        side_b_user_id : typing.Optional[str]

        side_b_alter_id : typing.Optional[str]

        past_life : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Relationship]
            Updated relationship
        """
        _response = self._client_wrapper.httpx_client.request(
            f"relationships/{encode_path_param(relationship_id)}",
            method="PATCH",
            json={
                "relationType": relation_type,
                "sideAUserId": side_a_user_id,
                "sideAAlterId": side_a_alter_id,
                "sideBUserId": side_b_user_id,
                "sideBAlterId": side_b_alter_id,
                "pastLife": past_life,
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
                    Relationship,
                    parse_obj_as(
                        type_=Relationship,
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


class AsyncRawRelationshipsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_relationships(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        alter_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedRelationshipResponse]:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        alter_id : typing.Optional[str]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedRelationshipResponse]
            Relationships
        """
        _response = await self._client_wrapper.httpx_client.request(
            "relationships",
            method="GET",
            params={
                "page": page,
                "perPage": per_page,
                "alterId": alter_id,
                "userId": user_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedRelationshipResponse,
                    parse_obj_as(
                        type_=PaginatedRelationshipResponse,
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

    async def create_relationship(
        self,
        *,
        relation_type: str,
        side_a_user_id: typing.Optional[str] = OMIT,
        side_a_alter_id: typing.Optional[str] = OMIT,
        side_b_user_id: typing.Optional[str] = OMIT,
        side_b_alter_id: typing.Optional[str] = OMIT,
        past_life: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Relationship]:
        """
        Parameters
        ----------
        relation_type : str
            Type of relationship

        side_a_user_id : typing.Optional[str]

        side_a_alter_id : typing.Optional[str]

        side_b_user_id : typing.Optional[str]

        side_b_alter_id : typing.Optional[str]

        past_life : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Relationship]
            Created relationship
        """
        _response = await self._client_wrapper.httpx_client.request(
            "relationships",
            method="POST",
            json={
                "relationType": relation_type,
                "sideAUserId": side_a_user_id,
                "sideAAlterId": side_a_alter_id,
                "sideBUserId": side_b_user_id,
                "sideBAlterId": side_b_alter_id,
                "pastLife": past_life,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Relationship,
                    parse_obj_as(
                        type_=Relationship,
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

    async def delete_relationship(
        self, relationship_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        relationship_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"relationships/{encode_path_param(relationship_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_relationship(
        self,
        relationship_id: str,
        *,
        relation_type: typing.Optional[str] = OMIT,
        side_a_user_id: typing.Optional[str] = OMIT,
        side_a_alter_id: typing.Optional[str] = OMIT,
        side_b_user_id: typing.Optional[str] = OMIT,
        side_b_alter_id: typing.Optional[str] = OMIT,
        past_life: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Relationship]:
        """
        Parameters
        ----------
        relationship_id : str

        relation_type : typing.Optional[str]

        side_a_user_id : typing.Optional[str]

        side_a_alter_id : typing.Optional[str]

        side_b_user_id : typing.Optional[str]

        side_b_alter_id : typing.Optional[str]

        past_life : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Relationship]
            Updated relationship
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"relationships/{encode_path_param(relationship_id)}",
            method="PATCH",
            json={
                "relationType": relation_type,
                "sideAUserId": side_a_user_id,
                "sideAAlterId": side_a_alter_id,
                "sideBUserId": side_b_user_id,
                "sideBAlterId": side_b_alter_id,
                "pastLife": past_life,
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
                    Relationship,
                    parse_obj_as(
                        type_=Relationship,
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
