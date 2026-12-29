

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
from ..errors.client_request_error import ClientRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..types.asset_group import AssetGroup
from ..types.collection import Collection
from ..types.prisma_collection_view import PrismaCollectionView
from ..types.spring_error_response import SpringErrorResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCollectionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_collection_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Collection]:
        """
        Returns all details of a Collection.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        #### Rate Limits ####
        * Request rate limit: 8/sec
        * Burst Rate: 8/sec


        Parameters
        ----------
        id : str
            Collection Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Collection]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"entitlement/api/v1/collection/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Collection,
                    parse_obj_as(
                        type_=Collection,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_collection_by_id(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        last_modified_by: typing.Optional[str] = OMIT,
        created_ts: typing.Optional[int] = OMIT,
        last_modified_ts: typing.Optional[int] = OMIT,
        asset_groups: typing.Optional[AssetGroup] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Collection]:
        """
        Update Collection or Asset Groups details.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        Parameters
        ----------
        id_ : str
            Collection Id

        id : typing.Optional[str]
            Collection id

        name : typing.Optional[str]
            Collection name

        description : typing.Optional[str]
            Collection description

        created_by : typing.Optional[str]
            User who created the collection

        last_modified_by : typing.Optional[str]
            User who last updated the collection

        created_ts : typing.Optional[int]
            Collection created date

        last_modified_ts : typing.Optional[int]
            Collection last updated date

        asset_groups : typing.Optional[AssetGroup]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Collection]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"entitlement/api/v1/collection/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "description": description,
                "createdBy": created_by,
                "lastModifiedBy": last_modified_by,
                "createdTs": created_ts,
                "lastModifiedTs": last_modified_ts,
                "assetGroups": convert_and_respect_annotation_metadata(
                    object_=asset_groups, annotation=AssetGroup, direction="write"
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
                    Collection,
                    parse_obj_as(
                        type_=Collection,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_collection_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes a Collection with the specified ID.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        Parameters
        ----------
        id : str
            Collection Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"entitlement/api/v1/collection/{encode_path_param(id)}",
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
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_all_collections(
        self,
        *,
        exclude_asset_group: typing.Optional[bool] = None,
        page_size: typing.Optional[int] = None,
        order_by: typing.Optional[str] = None,
        next_page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PrismaCollectionView]:
        """
        Returns all Collections in a paginated format, sorted by ID desc.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        #### Rate Limits ####
        * Request rate limit: 4/sec
        * Burst Rate: 4/sec

        Parameters
        ----------
        exclude_asset_group : typing.Optional[bool]
            Exclude AssetGroup from response.

        page_size : typing.Optional[int]
            Number of records per page. Default is 50 and max is 500.

        order_by : typing.Optional[str]
            Order by records based of ID, NAME, LAST_MODIFIED_TS.

        next_page_token : typing.Optional[str]
            Token to fetch next page  Collections.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PrismaCollectionView]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            "entitlement/api/v1/collection",
            method="GET",
            params={
                "exclude_asset_group": exclude_asset_group,
                "page_size": page_size,
                "order_by": order_by,
                "next_page_token": next_page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PrismaCollectionView,
                    parse_obj_as(
                        type_=PrismaCollectionView,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_collection(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        last_modified_by: typing.Optional[str] = OMIT,
        created_ts: typing.Optional[int] = OMIT,
        last_modified_ts: typing.Optional[int] = OMIT,
        asset_groups: typing.Optional[AssetGroup] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Collection]:
        """
        Create a new Collection comprising of Asset Group Types. You can use '*' to include all Ids for a given assetGroupType.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        Parameters
        ----------
        id : typing.Optional[str]
            Collection id

        name : typing.Optional[str]
            Collection name

        description : typing.Optional[str]
            Collection description

        created_by : typing.Optional[str]
            User who created the collection

        last_modified_by : typing.Optional[str]
            User who last updated the collection

        created_ts : typing.Optional[int]
            Collection created date

        last_modified_ts : typing.Optional[int]
            Collection last updated date

        asset_groups : typing.Optional[AssetGroup]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Collection]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            "entitlement/api/v1/collection",
            method="POST",
            json={
                "id": id,
                "name": name,
                "description": description,
                "createdBy": created_by,
                "lastModifiedBy": last_modified_by,
                "createdTs": created_ts,
                "lastModifiedTs": last_modified_ts,
                "assetGroups": convert_and_respect_annotation_metadata(
                    object_=asset_groups, annotation=AssetGroup, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Collection,
                    parse_obj_as(
                        type_=Collection,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawCollectionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_collection_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Collection]:
        """
        Returns all details of a Collection.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        #### Rate Limits ####
        * Request rate limit: 8/sec
        * Burst Rate: 8/sec


        Parameters
        ----------
        id : str
            Collection Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Collection]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"entitlement/api/v1/collection/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Collection,
                    parse_obj_as(
                        type_=Collection,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_collection_by_id(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        last_modified_by: typing.Optional[str] = OMIT,
        created_ts: typing.Optional[int] = OMIT,
        last_modified_ts: typing.Optional[int] = OMIT,
        asset_groups: typing.Optional[AssetGroup] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Collection]:
        """
        Update Collection or Asset Groups details.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        Parameters
        ----------
        id_ : str
            Collection Id

        id : typing.Optional[str]
            Collection id

        name : typing.Optional[str]
            Collection name

        description : typing.Optional[str]
            Collection description

        created_by : typing.Optional[str]
            User who created the collection

        last_modified_by : typing.Optional[str]
            User who last updated the collection

        created_ts : typing.Optional[int]
            Collection created date

        last_modified_ts : typing.Optional[int]
            Collection last updated date

        asset_groups : typing.Optional[AssetGroup]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Collection]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"entitlement/api/v1/collection/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "description": description,
                "createdBy": created_by,
                "lastModifiedBy": last_modified_by,
                "createdTs": created_ts,
                "lastModifiedTs": last_modified_ts,
                "assetGroups": convert_and_respect_annotation_metadata(
                    object_=asset_groups, annotation=AssetGroup, direction="write"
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
                    Collection,
                    parse_obj_as(
                        type_=Collection,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_collection_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes a Collection with the specified ID.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        Parameters
        ----------
        id : str
            Collection Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"entitlement/api/v1/collection/{encode_path_param(id)}",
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
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_all_collections(
        self,
        *,
        exclude_asset_group: typing.Optional[bool] = None,
        page_size: typing.Optional[int] = None,
        order_by: typing.Optional[str] = None,
        next_page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PrismaCollectionView]:
        """
        Returns all Collections in a paginated format, sorted by ID desc.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        #### Rate Limits ####
        * Request rate limit: 4/sec
        * Burst Rate: 4/sec

        Parameters
        ----------
        exclude_asset_group : typing.Optional[bool]
            Exclude AssetGroup from response.

        page_size : typing.Optional[int]
            Number of records per page. Default is 50 and max is 500.

        order_by : typing.Optional[str]
            Order by records based of ID, NAME, LAST_MODIFIED_TS.

        next_page_token : typing.Optional[str]
            Token to fetch next page  Collections.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PrismaCollectionView]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            "entitlement/api/v1/collection",
            method="GET",
            params={
                "exclude_asset_group": exclude_asset_group,
                "page_size": page_size,
                "order_by": order_by,
                "next_page_token": next_page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PrismaCollectionView,
                    parse_obj_as(
                        type_=PrismaCollectionView,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_collection(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        last_modified_by: typing.Optional[str] = OMIT,
        created_ts: typing.Optional[int] = OMIT,
        last_modified_ts: typing.Optional[int] = OMIT,
        asset_groups: typing.Optional[AssetGroup] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Collection]:
        """
        Create a new Collection comprising of Asset Group Types. You can use '*' to include all Ids for a given assetGroupType.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        Parameters
        ----------
        id : typing.Optional[str]
            Collection id

        name : typing.Optional[str]
            Collection name

        description : typing.Optional[str]
            Collection description

        created_by : typing.Optional[str]
            User who created the collection

        last_modified_by : typing.Optional[str]
            User who last updated the collection

        created_ts : typing.Optional[int]
            Collection created date

        last_modified_ts : typing.Optional[int]
            Collection last updated date

        asset_groups : typing.Optional[AssetGroup]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Collection]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            "entitlement/api/v1/collection",
            method="POST",
            json={
                "id": id,
                "name": name,
                "description": description,
                "createdBy": created_by,
                "lastModifiedBy": last_modified_by,
                "createdTs": created_ts,
                "lastModifiedTs": last_modified_ts,
                "assetGroups": convert_and_respect_annotation_metadata(
                    object_=asset_groups, annotation=AssetGroup, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Collection,
                    parse_obj_as(
                        type_=Collection,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SpringErrorResponse,
                        parse_obj_as(
                            type_=SpringErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
