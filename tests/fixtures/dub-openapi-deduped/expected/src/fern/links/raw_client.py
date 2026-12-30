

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
from ..errors.gone_error import GoneError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.bad_request_error_body import BadRequestErrorBody
from ..types.conflict_error_body import ConflictErrorBody
from ..types.forbidden_error_body import ForbiddenErrorBody
from ..types.get_links_count_request_group_by import GetLinksCountRequestGroupBy
from ..types.gone_error_body import GoneErrorBody
from ..types.internal_server_error_body import InternalServerErrorBody
from ..types.link_geo_targeting import LinkGeoTargeting
from ..types.link_schema import LinkSchema
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.too_many_requests_error_body import TooManyRequestsErrorBody
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from ..types.unprocessable_entity_error_body import UnprocessableEntityErrorBody
from .types.bulk_create_links_request_item import BulkCreateLinksRequestItem
from .types.bulk_delete_links_response import BulkDeleteLinksResponse
from .types.bulk_update_links_request_data import BulkUpdateLinksRequestData
from .types.create_link_request_tag_ids import CreateLinkRequestTagIds
from .types.create_link_request_tag_names import CreateLinkRequestTagNames
from .types.delete_link_response import DeleteLinkResponse
from .types.get_links_request_sort import GetLinksRequestSort
from .types.update_link_request_tag_ids import UpdateLinkRequestTagIds
from .types.update_link_request_tag_names import UpdateLinkRequestTagNames
from .types.upsert_link_request_tag_ids import UpsertLinkRequestTagIds
from .types.upsert_link_request_tag_names import UpsertLinkRequestTagNames
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawLinksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_links(
        self,
        *,
        domain: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_names: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        search: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        show_archived: typing.Optional[bool] = None,
        with_tags: typing.Optional[bool] = None,
        sort: typing.Optional[GetLinksRequestSort] = None,
        page: typing.Optional[float] = None,
        page_size: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LinkSchema]]:
        """
        Retrieve a paginated list of links for the authenticated workspace.

        Parameters
        ----------
        domain : typing.Optional[str]
            The domain to filter the links by. E.g. `ac.me`. If not provided, all links for the workspace will be returned.

        tag_id : typing.Optional[str]
            Deprecated. Use `tagIds` instead. The tag ID to filter the links by.

        tag_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The tag IDs to filter the links by.

        tag_names : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The unique name of the tags assigned to the short link (case insensitive).

        search : typing.Optional[str]
            The search term to filter the links by. The search term will be matched against the short link slug and the destination url.

        user_id : typing.Optional[str]
            The user ID to filter the links by.

        show_archived : typing.Optional[bool]
            Whether to include archived links in the response. Defaults to `false` if not provided.

        with_tags : typing.Optional[bool]
            DEPRECATED. Filter for links that have at least one tag assigned to them.

        sort : typing.Optional[GetLinksRequestSort]
            The field to sort the links by. The default is `createdAt`, and sort order is always descending.

        page : typing.Optional[float]
            The page number for pagination.

        page_size : typing.Optional[float]
            The number of items per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LinkSchema]]
            A list of links
        """
        _response = self._client_wrapper.httpx_client.request(
            "links",
            method="GET",
            params={
                "domain": domain,
                "tagId": tag_id,
                "tagIds": tag_ids,
                "tagNames": tag_names,
                "search": search,
                "userId": user_id,
                "showArchived": show_archived,
                "withTags": with_tags,
                "sort": sort,
                "page": page,
                "pageSize": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LinkSchema],
                    parse_obj_as(
                        type_=typing.List[LinkSchema],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def create_link(
        self,
        *,
        url: str,
        domain: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        track_conversion: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        public_stats: typing.Optional[bool] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[CreateLinkRequestTagIds] = OMIT,
        tag_names: typing.Optional[CreateLinkRequestTagNames] = OMIT,
        comments: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        proxy: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        video: typing.Optional[str] = OMIT,
        rewrite: typing.Optional[bool] = OMIT,
        ios: typing.Optional[str] = OMIT,
        android: typing.Optional[str] = OMIT,
        geo: typing.Optional[LinkGeoTargeting] = OMIT,
        do_index: typing.Optional[bool] = OMIT,
        utm_source: typing.Optional[str] = OMIT,
        utm_medium: typing.Optional[str] = OMIT,
        utm_campaign: typing.Optional[str] = OMIT,
        utm_term: typing.Optional[str] = OMIT,
        utm_content: typing.Optional[str] = OMIT,
        ref: typing.Optional[str] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        webhook_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LinkSchema]:
        """
        Create a new link for the authenticated workspace.

        Parameters
        ----------
        url : str
            The destination URL of the short link.

        domain : typing.Optional[str]
            The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).

        key : typing.Optional[str]
            The short link slug. If not provided, a random 7-character slug will be generated.

        external_id : typing.Optional[str]
            This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.

        prefix : typing.Optional[str]
            The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.

        track_conversion : typing.Optional[bool]
            Whether to track conversions for the short link.

        archived : typing.Optional[bool]
            Whether the short link is archived.

        public_stats : typing.Optional[bool]
            Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.

        tag_id : typing.Optional[str]
            The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.

        tag_ids : typing.Optional[CreateLinkRequestTagIds]
            The unique IDs of the tags assigned to the short link.

        tag_names : typing.Optional[CreateLinkRequestTagNames]
            The unique name of the tags assigned to the short link (case insensitive).

        comments : typing.Optional[str]
            The comments for the short link.

        expires_at : typing.Optional[str]
            The date and time when the short link will expire at.

        expired_url : typing.Optional[str]
            The URL to redirect to when the short link has expired.

        password : typing.Optional[str]
            The password required to access the destination URL of the short link.

        proxy : typing.Optional[bool]
            Whether the short link uses Custom Social Media Cards feature.

        title : typing.Optional[str]
            The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        description : typing.Optional[str]
            The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        image : typing.Optional[str]
            The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        video : typing.Optional[str]
            The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        rewrite : typing.Optional[bool]
            Whether the short link uses link cloaking.

        ios : typing.Optional[str]
            The iOS destination URL for the short link for iOS device targeting.

        android : typing.Optional[str]
            The Android destination URL for the short link for Android device targeting.

        geo : typing.Optional[LinkGeoTargeting]

        do_index : typing.Optional[bool]
            Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex

        utm_source : typing.Optional[str]
            The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.

        utm_medium : typing.Optional[str]
            The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.

        utm_campaign : typing.Optional[str]
            The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.

        utm_term : typing.Optional[str]
            The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.

        utm_content : typing.Optional[str]
            The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.

        ref : typing.Optional[str]
            The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.

        program_id : typing.Optional[str]
            The ID of the program the short link is associated with.

        webhook_ids : typing.Optional[typing.Sequence[str]]
            An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LinkSchema]
            The created link
        """
        _response = self._client_wrapper.httpx_client.request(
            "links",
            method="POST",
            json={
                "url": url,
                "domain": domain,
                "key": key,
                "externalId": external_id,
                "prefix": prefix,
                "trackConversion": track_conversion,
                "archived": archived,
                "publicStats": public_stats,
                "tagId": tag_id,
                "tagIds": convert_and_respect_annotation_metadata(
                    object_=tag_ids, annotation=CreateLinkRequestTagIds, direction="write"
                ),
                "tagNames": convert_and_respect_annotation_metadata(
                    object_=tag_names, annotation=CreateLinkRequestTagNames, direction="write"
                ),
                "comments": comments,
                "expiresAt": expires_at,
                "expiredUrl": expired_url,
                "password": password,
                "proxy": proxy,
                "title": title,
                "description": description,
                "image": image,
                "video": video,
                "rewrite": rewrite,
                "ios": ios,
                "android": android,
                "geo": convert_and_respect_annotation_metadata(
                    object_=geo, annotation=typing.Optional[LinkGeoTargeting], direction="write"
                ),
                "doIndex": do_index,
                "utm_source": utm_source,
                "utm_medium": utm_medium,
                "utm_campaign": utm_campaign,
                "utm_term": utm_term,
                "utm_content": utm_content,
                "ref": ref,
                "programId": program_id,
                "webhookIds": webhook_ids,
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
                    LinkSchema,
                    parse_obj_as(
                        type_=LinkSchema,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def get_links_count(
        self,
        *,
        domain: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_names: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        search: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        show_archived: typing.Optional[bool] = None,
        with_tags: typing.Optional[bool] = None,
        group_by: typing.Optional[GetLinksCountRequestGroupBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[float]:
        """
        Retrieve the number of links for the authenticated workspace.

        Parameters
        ----------
        domain : typing.Optional[str]
            The domain to filter the links by. E.g. `ac.me`. If not provided, all links for the workspace will be returned.

        tag_id : typing.Optional[str]
            Deprecated. Use `tagIds` instead. The tag ID to filter the links by.

        tag_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The tag IDs to filter the links by.

        tag_names : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The unique name of the tags assigned to the short link (case insensitive).

        search : typing.Optional[str]
            The search term to filter the links by. The search term will be matched against the short link slug and the destination url.

        user_id : typing.Optional[str]
            The user ID to filter the links by.

        show_archived : typing.Optional[bool]
            Whether to include archived links in the response. Defaults to `false` if not provided.

        with_tags : typing.Optional[bool]
            DEPRECATED. Filter for links that have at least one tag assigned to them.

        group_by : typing.Optional[GetLinksCountRequestGroupBy]
            The field to group the links by.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[float]
            A list of links
        """
        _response = self._client_wrapper.httpx_client.request(
            "links/count",
            method="GET",
            params={
                "domain": domain,
                "tagId": tag_id,
                "tagIds": tag_ids,
                "tagNames": tag_names,
                "search": search,
                "userId": user_id,
                "showArchived": show_archived,
                "withTags": with_tags,
                "groupBy": group_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    float,
                    parse_obj_as(
                        type_=float,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def get_link_info(
        self,
        *,
        domain: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        link_id: typing.Optional[str] = None,
        external_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LinkSchema]:
        """
        Retrieve the info for a link.

        Parameters
        ----------
        domain : typing.Optional[str]
            The domain of the link to retrieve. E.g. for `d.to/github`, the domain is `d.to`.

        key : typing.Optional[str]
            The key of the link to retrieve. E.g. for `d.to/github`, the key is `github`.

        link_id : typing.Optional[str]
            The unique ID of the short link.

        external_id : typing.Optional[str]
            This is the ID of the link in the your database.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LinkSchema]
            The retrieved link
        """
        _response = self._client_wrapper.httpx_client.request(
            "links/info",
            method="GET",
            params={
                "domain": domain,
                "key": key,
                "linkId": link_id,
                "externalId": external_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LinkSchema,
                    parse_obj_as(
                        type_=LinkSchema,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def delete_link(
        self, link_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteLinkResponse]:
        """
        Delete a link for the authenticated workspace.

        Parameters
        ----------
        link_id : str
            The id of the link to delete. You may use either `linkId` (obtained via `/links/info` endpoint) or `externalId` prefixed with `ext_`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteLinkResponse]
            The deleted link ID.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"links/{encode_path_param(link_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteLinkResponse,
                    parse_obj_as(
                        type_=DeleteLinkResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def update_link(
        self,
        link_id: str,
        *,
        url: typing.Optional[str] = OMIT,
        domain: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        track_conversion: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        public_stats: typing.Optional[bool] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[UpdateLinkRequestTagIds] = OMIT,
        tag_names: typing.Optional[UpdateLinkRequestTagNames] = OMIT,
        comments: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        proxy: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        video: typing.Optional[str] = OMIT,
        rewrite: typing.Optional[bool] = OMIT,
        ios: typing.Optional[str] = OMIT,
        android: typing.Optional[str] = OMIT,
        geo: typing.Optional[LinkGeoTargeting] = OMIT,
        do_index: typing.Optional[bool] = OMIT,
        utm_source: typing.Optional[str] = OMIT,
        utm_medium: typing.Optional[str] = OMIT,
        utm_campaign: typing.Optional[str] = OMIT,
        utm_term: typing.Optional[str] = OMIT,
        utm_content: typing.Optional[str] = OMIT,
        ref: typing.Optional[str] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        webhook_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LinkSchema]:
        """
        Update a link for the authenticated workspace. If there's no change, returns it as it is.

        Parameters
        ----------
        link_id : str
            The id of the link to update. You may use either `linkId` (obtained via `/links/info` endpoint) or `externalId` prefixed with `ext_`.

        url : typing.Optional[str]
            The destination URL of the short link.

        domain : typing.Optional[str]
            The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).

        key : typing.Optional[str]
            The short link slug. If not provided, a random 7-character slug will be generated.

        external_id : typing.Optional[str]
            This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.

        prefix : typing.Optional[str]
            The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.

        track_conversion : typing.Optional[bool]
            Whether to track conversions for the short link.

        archived : typing.Optional[bool]
            Whether the short link is archived.

        public_stats : typing.Optional[bool]
            Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.

        tag_id : typing.Optional[str]
            The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.

        tag_ids : typing.Optional[UpdateLinkRequestTagIds]
            The unique IDs of the tags assigned to the short link.

        tag_names : typing.Optional[UpdateLinkRequestTagNames]
            The unique name of the tags assigned to the short link (case insensitive).

        comments : typing.Optional[str]
            The comments for the short link.

        expires_at : typing.Optional[str]
            The date and time when the short link will expire at.

        expired_url : typing.Optional[str]
            The URL to redirect to when the short link has expired.

        password : typing.Optional[str]
            The password required to access the destination URL of the short link.

        proxy : typing.Optional[bool]
            Whether the short link uses Custom Social Media Cards feature.

        title : typing.Optional[str]
            The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        description : typing.Optional[str]
            The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        image : typing.Optional[str]
            The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        video : typing.Optional[str]
            The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        rewrite : typing.Optional[bool]
            Whether the short link uses link cloaking.

        ios : typing.Optional[str]
            The iOS destination URL for the short link for iOS device targeting.

        android : typing.Optional[str]
            The Android destination URL for the short link for Android device targeting.

        geo : typing.Optional[LinkGeoTargeting]

        do_index : typing.Optional[bool]
            Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex

        utm_source : typing.Optional[str]
            The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.

        utm_medium : typing.Optional[str]
            The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.

        utm_campaign : typing.Optional[str]
            The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.

        utm_term : typing.Optional[str]
            The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.

        utm_content : typing.Optional[str]
            The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.

        ref : typing.Optional[str]
            The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.

        program_id : typing.Optional[str]
            The ID of the program the short link is associated with.

        webhook_ids : typing.Optional[typing.Sequence[str]]
            An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LinkSchema]
            The updated link
        """
        _response = self._client_wrapper.httpx_client.request(
            f"links/{encode_path_param(link_id)}",
            method="PATCH",
            json={
                "url": url,
                "domain": domain,
                "key": key,
                "externalId": external_id,
                "prefix": prefix,
                "trackConversion": track_conversion,
                "archived": archived,
                "publicStats": public_stats,
                "tagId": tag_id,
                "tagIds": convert_and_respect_annotation_metadata(
                    object_=tag_ids, annotation=UpdateLinkRequestTagIds, direction="write"
                ),
                "tagNames": convert_and_respect_annotation_metadata(
                    object_=tag_names, annotation=UpdateLinkRequestTagNames, direction="write"
                ),
                "comments": comments,
                "expiresAt": expires_at,
                "expiredUrl": expired_url,
                "password": password,
                "proxy": proxy,
                "title": title,
                "description": description,
                "image": image,
                "video": video,
                "rewrite": rewrite,
                "ios": ios,
                "android": android,
                "geo": convert_and_respect_annotation_metadata(
                    object_=geo, annotation=typing.Optional[LinkGeoTargeting], direction="write"
                ),
                "doIndex": do_index,
                "utm_source": utm_source,
                "utm_medium": utm_medium,
                "utm_campaign": utm_campaign,
                "utm_term": utm_term,
                "utm_content": utm_content,
                "ref": ref,
                "programId": program_id,
                "webhookIds": webhook_ids,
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
                    LinkSchema,
                    parse_obj_as(
                        type_=LinkSchema,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def bulk_create_links(
        self,
        *,
        request: typing.Sequence[BulkCreateLinksRequestItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LinkSchema]]:
        """
        Bulk create up to 100 links for the authenticated workspace.

        Parameters
        ----------
        request : typing.Sequence[BulkCreateLinksRequestItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LinkSchema]]
            The created links
        """
        _response = self._client_wrapper.httpx_client.request(
            "links/bulk",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[BulkCreateLinksRequestItem], direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LinkSchema],
                    parse_obj_as(
                        type_=typing.List[LinkSchema],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def bulk_delete_links(
        self,
        *,
        link_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BulkDeleteLinksResponse]:
        """
        Bulk delete up to 100 links for the authenticated workspace.

        Parameters
        ----------
        link_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Comma-separated list of link IDs to delete. Maximum of 100 IDs. Non-existing IDs will be ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BulkDeleteLinksResponse]
            The deleted links count.
        """
        _response = self._client_wrapper.httpx_client.request(
            "links/bulk",
            method="DELETE",
            params={
                "linkIds": ",".join(map(str, link_ids)) if isinstance(link_ids, (list, tuple, set)) else link_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BulkDeleteLinksResponse,
                    parse_obj_as(
                        type_=BulkDeleteLinksResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def bulk_update_links(
        self,
        *,
        data: BulkUpdateLinksRequestData,
        link_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        external_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LinkSchema]]:
        """
        Bulk update up to 100 links with the same data for the authenticated workspace.

        Parameters
        ----------
        data : BulkUpdateLinksRequestData

        link_ids : typing.Optional[typing.Sequence[str]]
            The IDs of the links to update. Takes precedence over `externalIds`.

        external_ids : typing.Optional[typing.Sequence[str]]
            The external IDs of the links to update as stored in your database.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LinkSchema]]
            The updated links
        """
        _response = self._client_wrapper.httpx_client.request(
            "links/bulk",
            method="PATCH",
            json={
                "linkIds": link_ids,
                "externalIds": external_ids,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=BulkUpdateLinksRequestData, direction="write"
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
                    typing.List[LinkSchema],
                    parse_obj_as(
                        type_=typing.List[LinkSchema],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def upsert_link(
        self,
        *,
        url: str,
        domain: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        track_conversion: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        public_stats: typing.Optional[bool] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[UpsertLinkRequestTagIds] = OMIT,
        tag_names: typing.Optional[UpsertLinkRequestTagNames] = OMIT,
        comments: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        proxy: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        video: typing.Optional[str] = OMIT,
        rewrite: typing.Optional[bool] = OMIT,
        ios: typing.Optional[str] = OMIT,
        android: typing.Optional[str] = OMIT,
        geo: typing.Optional[LinkGeoTargeting] = OMIT,
        do_index: typing.Optional[bool] = OMIT,
        utm_source: typing.Optional[str] = OMIT,
        utm_medium: typing.Optional[str] = OMIT,
        utm_campaign: typing.Optional[str] = OMIT,
        utm_term: typing.Optional[str] = OMIT,
        utm_content: typing.Optional[str] = OMIT,
        ref: typing.Optional[str] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        webhook_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LinkSchema]:
        """
        Upsert a link for the authenticated workspace by its URL. If a link with the same URL already exists, return it (or update it if there are any changes). Otherwise, a new link will be created.

        Parameters
        ----------
        url : str
            The destination URL of the short link.

        domain : typing.Optional[str]
            The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).

        key : typing.Optional[str]
            The short link slug. If not provided, a random 7-character slug will be generated.

        external_id : typing.Optional[str]
            This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.

        prefix : typing.Optional[str]
            The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.

        track_conversion : typing.Optional[bool]
            Whether to track conversions for the short link.

        archived : typing.Optional[bool]
            Whether the short link is archived.

        public_stats : typing.Optional[bool]
            Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.

        tag_id : typing.Optional[str]
            The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.

        tag_ids : typing.Optional[UpsertLinkRequestTagIds]
            The unique IDs of the tags assigned to the short link.

        tag_names : typing.Optional[UpsertLinkRequestTagNames]
            The unique name of the tags assigned to the short link (case insensitive).

        comments : typing.Optional[str]
            The comments for the short link.

        expires_at : typing.Optional[str]
            The date and time when the short link will expire at.

        expired_url : typing.Optional[str]
            The URL to redirect to when the short link has expired.

        password : typing.Optional[str]
            The password required to access the destination URL of the short link.

        proxy : typing.Optional[bool]
            Whether the short link uses Custom Social Media Cards feature.

        title : typing.Optional[str]
            The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        description : typing.Optional[str]
            The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        image : typing.Optional[str]
            The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        video : typing.Optional[str]
            The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        rewrite : typing.Optional[bool]
            Whether the short link uses link cloaking.

        ios : typing.Optional[str]
            The iOS destination URL for the short link for iOS device targeting.

        android : typing.Optional[str]
            The Android destination URL for the short link for Android device targeting.

        geo : typing.Optional[LinkGeoTargeting]

        do_index : typing.Optional[bool]
            Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex

        utm_source : typing.Optional[str]
            The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.

        utm_medium : typing.Optional[str]
            The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.

        utm_campaign : typing.Optional[str]
            The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.

        utm_term : typing.Optional[str]
            The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.

        utm_content : typing.Optional[str]
            The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.

        ref : typing.Optional[str]
            The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.

        program_id : typing.Optional[str]
            The ID of the program the short link is associated with.

        webhook_ids : typing.Optional[typing.Sequence[str]]
            An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LinkSchema]
            The upserted link
        """
        _response = self._client_wrapper.httpx_client.request(
            "links/upsert",
            method="PUT",
            json={
                "url": url,
                "domain": domain,
                "key": key,
                "externalId": external_id,
                "prefix": prefix,
                "trackConversion": track_conversion,
                "archived": archived,
                "publicStats": public_stats,
                "tagId": tag_id,
                "tagIds": convert_and_respect_annotation_metadata(
                    object_=tag_ids, annotation=UpsertLinkRequestTagIds, direction="write"
                ),
                "tagNames": convert_and_respect_annotation_metadata(
                    object_=tag_names, annotation=UpsertLinkRequestTagNames, direction="write"
                ),
                "comments": comments,
                "expiresAt": expires_at,
                "expiredUrl": expired_url,
                "password": password,
                "proxy": proxy,
                "title": title,
                "description": description,
                "image": image,
                "video": video,
                "rewrite": rewrite,
                "ios": ios,
                "android": android,
                "geo": convert_and_respect_annotation_metadata(
                    object_=geo, annotation=typing.Optional[LinkGeoTargeting], direction="write"
                ),
                "doIndex": do_index,
                "utm_source": utm_source,
                "utm_medium": utm_medium,
                "utm_campaign": utm_campaign,
                "utm_term": utm_term,
                "utm_content": utm_content,
                "ref": ref,
                "programId": program_id,
                "webhookIds": webhook_ids,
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
                    LinkSchema,
                    parse_obj_as(
                        type_=LinkSchema,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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


class AsyncRawLinksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_links(
        self,
        *,
        domain: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_names: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        search: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        show_archived: typing.Optional[bool] = None,
        with_tags: typing.Optional[bool] = None,
        sort: typing.Optional[GetLinksRequestSort] = None,
        page: typing.Optional[float] = None,
        page_size: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LinkSchema]]:
        """
        Retrieve a paginated list of links for the authenticated workspace.

        Parameters
        ----------
        domain : typing.Optional[str]
            The domain to filter the links by. E.g. `ac.me`. If not provided, all links for the workspace will be returned.

        tag_id : typing.Optional[str]
            Deprecated. Use `tagIds` instead. The tag ID to filter the links by.

        tag_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The tag IDs to filter the links by.

        tag_names : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The unique name of the tags assigned to the short link (case insensitive).

        search : typing.Optional[str]
            The search term to filter the links by. The search term will be matched against the short link slug and the destination url.

        user_id : typing.Optional[str]
            The user ID to filter the links by.

        show_archived : typing.Optional[bool]
            Whether to include archived links in the response. Defaults to `false` if not provided.

        with_tags : typing.Optional[bool]
            DEPRECATED. Filter for links that have at least one tag assigned to them.

        sort : typing.Optional[GetLinksRequestSort]
            The field to sort the links by. The default is `createdAt`, and sort order is always descending.

        page : typing.Optional[float]
            The page number for pagination.

        page_size : typing.Optional[float]
            The number of items per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LinkSchema]]
            A list of links
        """
        _response = await self._client_wrapper.httpx_client.request(
            "links",
            method="GET",
            params={
                "domain": domain,
                "tagId": tag_id,
                "tagIds": tag_ids,
                "tagNames": tag_names,
                "search": search,
                "userId": user_id,
                "showArchived": show_archived,
                "withTags": with_tags,
                "sort": sort,
                "page": page,
                "pageSize": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LinkSchema],
                    parse_obj_as(
                        type_=typing.List[LinkSchema],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def create_link(
        self,
        *,
        url: str,
        domain: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        track_conversion: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        public_stats: typing.Optional[bool] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[CreateLinkRequestTagIds] = OMIT,
        tag_names: typing.Optional[CreateLinkRequestTagNames] = OMIT,
        comments: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        proxy: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        video: typing.Optional[str] = OMIT,
        rewrite: typing.Optional[bool] = OMIT,
        ios: typing.Optional[str] = OMIT,
        android: typing.Optional[str] = OMIT,
        geo: typing.Optional[LinkGeoTargeting] = OMIT,
        do_index: typing.Optional[bool] = OMIT,
        utm_source: typing.Optional[str] = OMIT,
        utm_medium: typing.Optional[str] = OMIT,
        utm_campaign: typing.Optional[str] = OMIT,
        utm_term: typing.Optional[str] = OMIT,
        utm_content: typing.Optional[str] = OMIT,
        ref: typing.Optional[str] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        webhook_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LinkSchema]:
        """
        Create a new link for the authenticated workspace.

        Parameters
        ----------
        url : str
            The destination URL of the short link.

        domain : typing.Optional[str]
            The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).

        key : typing.Optional[str]
            The short link slug. If not provided, a random 7-character slug will be generated.

        external_id : typing.Optional[str]
            This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.

        prefix : typing.Optional[str]
            The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.

        track_conversion : typing.Optional[bool]
            Whether to track conversions for the short link.

        archived : typing.Optional[bool]
            Whether the short link is archived.

        public_stats : typing.Optional[bool]
            Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.

        tag_id : typing.Optional[str]
            The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.

        tag_ids : typing.Optional[CreateLinkRequestTagIds]
            The unique IDs of the tags assigned to the short link.

        tag_names : typing.Optional[CreateLinkRequestTagNames]
            The unique name of the tags assigned to the short link (case insensitive).

        comments : typing.Optional[str]
            The comments for the short link.

        expires_at : typing.Optional[str]
            The date and time when the short link will expire at.

        expired_url : typing.Optional[str]
            The URL to redirect to when the short link has expired.

        password : typing.Optional[str]
            The password required to access the destination URL of the short link.

        proxy : typing.Optional[bool]
            Whether the short link uses Custom Social Media Cards feature.

        title : typing.Optional[str]
            The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        description : typing.Optional[str]
            The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        image : typing.Optional[str]
            The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        video : typing.Optional[str]
            The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        rewrite : typing.Optional[bool]
            Whether the short link uses link cloaking.

        ios : typing.Optional[str]
            The iOS destination URL for the short link for iOS device targeting.

        android : typing.Optional[str]
            The Android destination URL for the short link for Android device targeting.

        geo : typing.Optional[LinkGeoTargeting]

        do_index : typing.Optional[bool]
            Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex

        utm_source : typing.Optional[str]
            The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.

        utm_medium : typing.Optional[str]
            The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.

        utm_campaign : typing.Optional[str]
            The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.

        utm_term : typing.Optional[str]
            The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.

        utm_content : typing.Optional[str]
            The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.

        ref : typing.Optional[str]
            The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.

        program_id : typing.Optional[str]
            The ID of the program the short link is associated with.

        webhook_ids : typing.Optional[typing.Sequence[str]]
            An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LinkSchema]
            The created link
        """
        _response = await self._client_wrapper.httpx_client.request(
            "links",
            method="POST",
            json={
                "url": url,
                "domain": domain,
                "key": key,
                "externalId": external_id,
                "prefix": prefix,
                "trackConversion": track_conversion,
                "archived": archived,
                "publicStats": public_stats,
                "tagId": tag_id,
                "tagIds": convert_and_respect_annotation_metadata(
                    object_=tag_ids, annotation=CreateLinkRequestTagIds, direction="write"
                ),
                "tagNames": convert_and_respect_annotation_metadata(
                    object_=tag_names, annotation=CreateLinkRequestTagNames, direction="write"
                ),
                "comments": comments,
                "expiresAt": expires_at,
                "expiredUrl": expired_url,
                "password": password,
                "proxy": proxy,
                "title": title,
                "description": description,
                "image": image,
                "video": video,
                "rewrite": rewrite,
                "ios": ios,
                "android": android,
                "geo": convert_and_respect_annotation_metadata(
                    object_=geo, annotation=typing.Optional[LinkGeoTargeting], direction="write"
                ),
                "doIndex": do_index,
                "utm_source": utm_source,
                "utm_medium": utm_medium,
                "utm_campaign": utm_campaign,
                "utm_term": utm_term,
                "utm_content": utm_content,
                "ref": ref,
                "programId": program_id,
                "webhookIds": webhook_ids,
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
                    LinkSchema,
                    parse_obj_as(
                        type_=LinkSchema,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def get_links_count(
        self,
        *,
        domain: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_names: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        search: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        show_archived: typing.Optional[bool] = None,
        with_tags: typing.Optional[bool] = None,
        group_by: typing.Optional[GetLinksCountRequestGroupBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[float]:
        """
        Retrieve the number of links for the authenticated workspace.

        Parameters
        ----------
        domain : typing.Optional[str]
            The domain to filter the links by. E.g. `ac.me`. If not provided, all links for the workspace will be returned.

        tag_id : typing.Optional[str]
            Deprecated. Use `tagIds` instead. The tag ID to filter the links by.

        tag_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The tag IDs to filter the links by.

        tag_names : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The unique name of the tags assigned to the short link (case insensitive).

        search : typing.Optional[str]
            The search term to filter the links by. The search term will be matched against the short link slug and the destination url.

        user_id : typing.Optional[str]
            The user ID to filter the links by.

        show_archived : typing.Optional[bool]
            Whether to include archived links in the response. Defaults to `false` if not provided.

        with_tags : typing.Optional[bool]
            DEPRECATED. Filter for links that have at least one tag assigned to them.

        group_by : typing.Optional[GetLinksCountRequestGroupBy]
            The field to group the links by.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[float]
            A list of links
        """
        _response = await self._client_wrapper.httpx_client.request(
            "links/count",
            method="GET",
            params={
                "domain": domain,
                "tagId": tag_id,
                "tagIds": tag_ids,
                "tagNames": tag_names,
                "search": search,
                "userId": user_id,
                "showArchived": show_archived,
                "withTags": with_tags,
                "groupBy": group_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    float,
                    parse_obj_as(
                        type_=float,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def get_link_info(
        self,
        *,
        domain: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        link_id: typing.Optional[str] = None,
        external_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LinkSchema]:
        """
        Retrieve the info for a link.

        Parameters
        ----------
        domain : typing.Optional[str]
            The domain of the link to retrieve. E.g. for `d.to/github`, the domain is `d.to`.

        key : typing.Optional[str]
            The key of the link to retrieve. E.g. for `d.to/github`, the key is `github`.

        link_id : typing.Optional[str]
            The unique ID of the short link.

        external_id : typing.Optional[str]
            This is the ID of the link in the your database.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LinkSchema]
            The retrieved link
        """
        _response = await self._client_wrapper.httpx_client.request(
            "links/info",
            method="GET",
            params={
                "domain": domain,
                "key": key,
                "linkId": link_id,
                "externalId": external_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LinkSchema,
                    parse_obj_as(
                        type_=LinkSchema,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def delete_link(
        self, link_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteLinkResponse]:
        """
        Delete a link for the authenticated workspace.

        Parameters
        ----------
        link_id : str
            The id of the link to delete. You may use either `linkId` (obtained via `/links/info` endpoint) or `externalId` prefixed with `ext_`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteLinkResponse]
            The deleted link ID.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"links/{encode_path_param(link_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteLinkResponse,
                    parse_obj_as(
                        type_=DeleteLinkResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def update_link(
        self,
        link_id: str,
        *,
        url: typing.Optional[str] = OMIT,
        domain: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        track_conversion: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        public_stats: typing.Optional[bool] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[UpdateLinkRequestTagIds] = OMIT,
        tag_names: typing.Optional[UpdateLinkRequestTagNames] = OMIT,
        comments: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        proxy: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        video: typing.Optional[str] = OMIT,
        rewrite: typing.Optional[bool] = OMIT,
        ios: typing.Optional[str] = OMIT,
        android: typing.Optional[str] = OMIT,
        geo: typing.Optional[LinkGeoTargeting] = OMIT,
        do_index: typing.Optional[bool] = OMIT,
        utm_source: typing.Optional[str] = OMIT,
        utm_medium: typing.Optional[str] = OMIT,
        utm_campaign: typing.Optional[str] = OMIT,
        utm_term: typing.Optional[str] = OMIT,
        utm_content: typing.Optional[str] = OMIT,
        ref: typing.Optional[str] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        webhook_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LinkSchema]:
        """
        Update a link for the authenticated workspace. If there's no change, returns it as it is.

        Parameters
        ----------
        link_id : str
            The id of the link to update. You may use either `linkId` (obtained via `/links/info` endpoint) or `externalId` prefixed with `ext_`.

        url : typing.Optional[str]
            The destination URL of the short link.

        domain : typing.Optional[str]
            The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).

        key : typing.Optional[str]
            The short link slug. If not provided, a random 7-character slug will be generated.

        external_id : typing.Optional[str]
            This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.

        prefix : typing.Optional[str]
            The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.

        track_conversion : typing.Optional[bool]
            Whether to track conversions for the short link.

        archived : typing.Optional[bool]
            Whether the short link is archived.

        public_stats : typing.Optional[bool]
            Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.

        tag_id : typing.Optional[str]
            The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.

        tag_ids : typing.Optional[UpdateLinkRequestTagIds]
            The unique IDs of the tags assigned to the short link.

        tag_names : typing.Optional[UpdateLinkRequestTagNames]
            The unique name of the tags assigned to the short link (case insensitive).

        comments : typing.Optional[str]
            The comments for the short link.

        expires_at : typing.Optional[str]
            The date and time when the short link will expire at.

        expired_url : typing.Optional[str]
            The URL to redirect to when the short link has expired.

        password : typing.Optional[str]
            The password required to access the destination URL of the short link.

        proxy : typing.Optional[bool]
            Whether the short link uses Custom Social Media Cards feature.

        title : typing.Optional[str]
            The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        description : typing.Optional[str]
            The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        image : typing.Optional[str]
            The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        video : typing.Optional[str]
            The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        rewrite : typing.Optional[bool]
            Whether the short link uses link cloaking.

        ios : typing.Optional[str]
            The iOS destination URL for the short link for iOS device targeting.

        android : typing.Optional[str]
            The Android destination URL for the short link for Android device targeting.

        geo : typing.Optional[LinkGeoTargeting]

        do_index : typing.Optional[bool]
            Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex

        utm_source : typing.Optional[str]
            The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.

        utm_medium : typing.Optional[str]
            The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.

        utm_campaign : typing.Optional[str]
            The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.

        utm_term : typing.Optional[str]
            The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.

        utm_content : typing.Optional[str]
            The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.

        ref : typing.Optional[str]
            The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.

        program_id : typing.Optional[str]
            The ID of the program the short link is associated with.

        webhook_ids : typing.Optional[typing.Sequence[str]]
            An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LinkSchema]
            The updated link
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"links/{encode_path_param(link_id)}",
            method="PATCH",
            json={
                "url": url,
                "domain": domain,
                "key": key,
                "externalId": external_id,
                "prefix": prefix,
                "trackConversion": track_conversion,
                "archived": archived,
                "publicStats": public_stats,
                "tagId": tag_id,
                "tagIds": convert_and_respect_annotation_metadata(
                    object_=tag_ids, annotation=UpdateLinkRequestTagIds, direction="write"
                ),
                "tagNames": convert_and_respect_annotation_metadata(
                    object_=tag_names, annotation=UpdateLinkRequestTagNames, direction="write"
                ),
                "comments": comments,
                "expiresAt": expires_at,
                "expiredUrl": expired_url,
                "password": password,
                "proxy": proxy,
                "title": title,
                "description": description,
                "image": image,
                "video": video,
                "rewrite": rewrite,
                "ios": ios,
                "android": android,
                "geo": convert_and_respect_annotation_metadata(
                    object_=geo, annotation=typing.Optional[LinkGeoTargeting], direction="write"
                ),
                "doIndex": do_index,
                "utm_source": utm_source,
                "utm_medium": utm_medium,
                "utm_campaign": utm_campaign,
                "utm_term": utm_term,
                "utm_content": utm_content,
                "ref": ref,
                "programId": program_id,
                "webhookIds": webhook_ids,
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
                    LinkSchema,
                    parse_obj_as(
                        type_=LinkSchema,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def bulk_create_links(
        self,
        *,
        request: typing.Sequence[BulkCreateLinksRequestItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LinkSchema]]:
        """
        Bulk create up to 100 links for the authenticated workspace.

        Parameters
        ----------
        request : typing.Sequence[BulkCreateLinksRequestItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LinkSchema]]
            The created links
        """
        _response = await self._client_wrapper.httpx_client.request(
            "links/bulk",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[BulkCreateLinksRequestItem], direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LinkSchema],
                    parse_obj_as(
                        type_=typing.List[LinkSchema],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def bulk_delete_links(
        self,
        *,
        link_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BulkDeleteLinksResponse]:
        """
        Bulk delete up to 100 links for the authenticated workspace.

        Parameters
        ----------
        link_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Comma-separated list of link IDs to delete. Maximum of 100 IDs. Non-existing IDs will be ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BulkDeleteLinksResponse]
            The deleted links count.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "links/bulk",
            method="DELETE",
            params={
                "linkIds": ",".join(map(str, link_ids)) if isinstance(link_ids, (list, tuple, set)) else link_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BulkDeleteLinksResponse,
                    parse_obj_as(
                        type_=BulkDeleteLinksResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def bulk_update_links(
        self,
        *,
        data: BulkUpdateLinksRequestData,
        link_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        external_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LinkSchema]]:
        """
        Bulk update up to 100 links with the same data for the authenticated workspace.

        Parameters
        ----------
        data : BulkUpdateLinksRequestData

        link_ids : typing.Optional[typing.Sequence[str]]
            The IDs of the links to update. Takes precedence over `externalIds`.

        external_ids : typing.Optional[typing.Sequence[str]]
            The external IDs of the links to update as stored in your database.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LinkSchema]]
            The updated links
        """
        _response = await self._client_wrapper.httpx_client.request(
            "links/bulk",
            method="PATCH",
            json={
                "linkIds": link_ids,
                "externalIds": external_ids,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=BulkUpdateLinksRequestData, direction="write"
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
                    typing.List[LinkSchema],
                    parse_obj_as(
                        type_=typing.List[LinkSchema],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def upsert_link(
        self,
        *,
        url: str,
        domain: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        track_conversion: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        public_stats: typing.Optional[bool] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[UpsertLinkRequestTagIds] = OMIT,
        tag_names: typing.Optional[UpsertLinkRequestTagNames] = OMIT,
        comments: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        proxy: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        video: typing.Optional[str] = OMIT,
        rewrite: typing.Optional[bool] = OMIT,
        ios: typing.Optional[str] = OMIT,
        android: typing.Optional[str] = OMIT,
        geo: typing.Optional[LinkGeoTargeting] = OMIT,
        do_index: typing.Optional[bool] = OMIT,
        utm_source: typing.Optional[str] = OMIT,
        utm_medium: typing.Optional[str] = OMIT,
        utm_campaign: typing.Optional[str] = OMIT,
        utm_term: typing.Optional[str] = OMIT,
        utm_content: typing.Optional[str] = OMIT,
        ref: typing.Optional[str] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        webhook_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LinkSchema]:
        """
        Upsert a link for the authenticated workspace by its URL. If a link with the same URL already exists, return it (or update it if there are any changes). Otherwise, a new link will be created.

        Parameters
        ----------
        url : str
            The destination URL of the short link.

        domain : typing.Optional[str]
            The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).

        key : typing.Optional[str]
            The short link slug. If not provided, a random 7-character slug will be generated.

        external_id : typing.Optional[str]
            This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.

        prefix : typing.Optional[str]
            The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.

        track_conversion : typing.Optional[bool]
            Whether to track conversions for the short link.

        archived : typing.Optional[bool]
            Whether the short link is archived.

        public_stats : typing.Optional[bool]
            Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.

        tag_id : typing.Optional[str]
            The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.

        tag_ids : typing.Optional[UpsertLinkRequestTagIds]
            The unique IDs of the tags assigned to the short link.

        tag_names : typing.Optional[UpsertLinkRequestTagNames]
            The unique name of the tags assigned to the short link (case insensitive).

        comments : typing.Optional[str]
            The comments for the short link.

        expires_at : typing.Optional[str]
            The date and time when the short link will expire at.

        expired_url : typing.Optional[str]
            The URL to redirect to when the short link has expired.

        password : typing.Optional[str]
            The password required to access the destination URL of the short link.

        proxy : typing.Optional[bool]
            Whether the short link uses Custom Social Media Cards feature.

        title : typing.Optional[str]
            The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        description : typing.Optional[str]
            The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        image : typing.Optional[str]
            The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        video : typing.Optional[str]
            The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        rewrite : typing.Optional[bool]
            Whether the short link uses link cloaking.

        ios : typing.Optional[str]
            The iOS destination URL for the short link for iOS device targeting.

        android : typing.Optional[str]
            The Android destination URL for the short link for Android device targeting.

        geo : typing.Optional[LinkGeoTargeting]

        do_index : typing.Optional[bool]
            Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex

        utm_source : typing.Optional[str]
            The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.

        utm_medium : typing.Optional[str]
            The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.

        utm_campaign : typing.Optional[str]
            The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.

        utm_term : typing.Optional[str]
            The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.

        utm_content : typing.Optional[str]
            The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.

        ref : typing.Optional[str]
            The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.

        program_id : typing.Optional[str]
            The ID of the program the short link is associated with.

        webhook_ids : typing.Optional[typing.Sequence[str]]
            An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LinkSchema]
            The upserted link
        """
        _response = await self._client_wrapper.httpx_client.request(
            "links/upsert",
            method="PUT",
            json={
                "url": url,
                "domain": domain,
                "key": key,
                "externalId": external_id,
                "prefix": prefix,
                "trackConversion": track_conversion,
                "archived": archived,
                "publicStats": public_stats,
                "tagId": tag_id,
                "tagIds": convert_and_respect_annotation_metadata(
                    object_=tag_ids, annotation=UpsertLinkRequestTagIds, direction="write"
                ),
                "tagNames": convert_and_respect_annotation_metadata(
                    object_=tag_names, annotation=UpsertLinkRequestTagNames, direction="write"
                ),
                "comments": comments,
                "expiresAt": expires_at,
                "expiredUrl": expired_url,
                "password": password,
                "proxy": proxy,
                "title": title,
                "description": description,
                "image": image,
                "video": video,
                "rewrite": rewrite,
                "ios": ios,
                "android": android,
                "geo": convert_and_respect_annotation_metadata(
                    object_=geo, annotation=typing.Optional[LinkGeoTargeting], direction="write"
                ),
                "doIndex": do_index,
                "utm_source": utm_source,
                "utm_medium": utm_medium,
                "utm_campaign": utm_campaign,
                "utm_term": utm_term,
                "utm_content": utm_content,
                "ref": ref,
                "programId": program_id,
                "webhookIds": webhook_ids,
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
                    LinkSchema,
                    parse_obj_as(
                        type_=LinkSchema,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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
