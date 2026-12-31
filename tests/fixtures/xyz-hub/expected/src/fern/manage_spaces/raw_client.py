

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
from ..errors.content_too_large_error import ContentTooLargeError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.cache_profile import CacheProfile
from ..types.connector import Connector
from ..types.copyright import Copyright
from ..types.error import Error
from ..types.extension import Extension
from ..types.searchable_properties import SearchableProperties
from ..types.space import Space
from ..types.space_client_info import SpaceClientInfo
from ..types.space_license import SpaceLicense
from ..types.space_storage import SpaceStorage
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawManageSpacesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_spaces(
        self,
        *,
        content_updated_at: typing.Optional[str] = None,
        include_connectors: typing.Optional[bool] = None,
        include_rights: typing.Optional[bool] = None,
        owner: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        region: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Space]]:
        """
        Lists the spaces, which the current authenticated user has access to.

        Parameters
        ----------
        content_updated_at : typing.Optional[str]
            Additional space filter which compares the space's contentUpdatedAt timestamp with the one specified in the query, resulting in a subset of spaces.
            The format should follow the specification below
              * ?contentUpdatedAt=timestamp

            The available operators are:
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than

        include_connectors : typing.Optional[bool]
            If set to _true_, the connectors for each space are included in the response.

        include_rights : typing.Optional[bool]
            If set to _true_, the access rights for each space are included in the response.

        owner : typing.Optional[str]
            Define the owner(s) of spaces to be shown in the response.
            Possible values are:

            * __me__ (_The default value;_ Show only the spaces being owned by the current user),
            * __(someOwnerId)__ (_Only for shared spaces:_ Explicitly only show spaces belonging to the specified user),
            * __others__ (Show only the spaces having been shared _excluding the own ones_),
            * __*__ (Show all spaces the current user has access to)

        tag : typing.Optional[str]
            Filter for spaces with the given tag.

        region : typing.Optional[str]
            Filter for spaces with the given region.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Space]]
            A list of spaces.
        """
        _response = self._client_wrapper.httpx_client.request(
            "spaces",
            method="GET",
            params={
                "contentUpdatedAt": content_updated_at,
                "includeConnectors": include_connectors,
                "includeRights": include_rights,
                "owner": owner,
                "tag": tag,
                "region": region,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Space],
                    parse_obj_as(
                        type_=typing.List[Space],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    def post_space(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        shared: typing.Optional[bool] = OMIT,
        read_only: typing.Optional[bool] = OMIT,
        copyright: typing.Optional[typing.Sequence[Copyright]] = OMIT,
        license: typing.Optional[SpaceLicense] = OMIT,
        storage: typing.Optional[SpaceStorage] = OMIT,
        extends: typing.Optional[Extension] = OMIT,
        client: typing.Optional[SpaceClientInfo] = OMIT,
        packages: typing.Optional[typing.Sequence[str]] = OMIT,
        cid: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        cache_ttl: typing.Optional[int] = OMIT,
        content_updated_at: typing.Optional[int] = OMIT,
        searchable_properties: typing.Optional[SearchableProperties] = OMIT,
        volatility_at_last_content_update: typing.Optional[float] = OMIT,
        volatility: typing.Optional[float] = OMIT,
        rights: typing.Optional[typing.Sequence[str]] = OMIT,
        auto_cache_profile: typing.Optional[CacheProfile] = OMIT,
        listeners: typing.Optional[typing.Sequence[Connector]] = OMIT,
        processors: typing.Optional[typing.Sequence[Connector]] = OMIT,
        versions_to_keep: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Dict[str, int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Space]:
        """
        Creates a new space.

        Parameters
        ----------
        id : typing.Optional[str]
            The unique identifier of the space which consists of an (optional) prefix and a base part (prefix-base).

        title : typing.Optional[str]
            The space title.

        description : typing.Optional[str]
            The space description in markdown format.

        owner : typing.Optional[str]
            The identifier of the owner of this space, most likely the HERE account ID.

        shared : typing.Optional[bool]
            If set to __true__, every authenticated user can read the features in the space.
            When publishing a space it's also recommended to set the fields __copyright__ & __license__.

        read_only : typing.Optional[bool]
            A flag indicating whether the space allows write operations (false) or not (true).

        copyright : typing.Optional[typing.Sequence[Copyright]]

        license : typing.Optional[SpaceLicense]
            Information about the license bound to the data within the space.

        storage : typing.Optional[SpaceStorage]

        extends : typing.Optional[Extension]

        client : typing.Optional[SpaceClientInfo]

        packages : typing.Optional[typing.Sequence[str]]
            List of packages that this space belongs to.

        cid : typing.Optional[str]
            An additional identifier specifying a context of the owner.

        created_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been created (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        updated_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        cache_ttl : typing.Optional[int]
            The maximum amount of seconds of how long to hold objects of this Space in a cache.

        content_updated_at : typing.Optional[int]
            The UNIX Epoch time of when the content of this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        searchable_properties : typing.Optional[SearchableProperties]

        volatility_at_last_content_update : typing.Optional[float]
            The calculated volatility at the last content update time.

        volatility : typing.Optional[float]
            An indicator, if the data in the space is edited often ( value tends to 1 ) or static ( value tends to 0 ).

        rights : typing.Optional[typing.Sequence[str]]
            The list of rights the current user has when accessing the space. This property is only shown when listing spaces with the option _includeRights=true_

        auto_cache_profile : typing.Optional[CacheProfile]

        listeners : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events asynchronously.

        processors : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events synchronously.

        versions_to_keep : typing.Optional[int]
            Defines how many versions will be kept, while older versions may be purged. By default this value will be set to 1. That means there will be only one (HEAD) state of the space and no further versions will be kept. If the value is bigger than 1, then older versions, up to the "versionsToKeep" version, can be retrieved by e.g. ?version=<version_number>

        tags : typing.Optional[typing.Dict[str, int]]
            A map containing the tag ids and the respective referenced versions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Space]
            The space.
        """
        _response = self._client_wrapper.httpx_client.request(
            "spaces",
            method="POST",
            json={
                "id": id,
                "title": title,
                "description": description,
                "owner": owner,
                "shared": shared,
                "readOnly": read_only,
                "copyright": convert_and_respect_annotation_metadata(
                    object_=copyright, annotation=typing.Sequence[Copyright], direction="write"
                ),
                "license": license,
                "storage": convert_and_respect_annotation_metadata(
                    object_=storage, annotation=SpaceStorage, direction="write"
                ),
                "extends": convert_and_respect_annotation_metadata(
                    object_=extends, annotation=Extension, direction="write"
                ),
                "client": client,
                "packages": packages,
                "cid": cid,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "cacheTTL": cache_ttl,
                "contentUpdatedAt": content_updated_at,
                "searchableProperties": searchable_properties,
                "volatilityAtLastContentUpdate": volatility_at_last_content_update,
                "volatility": volatility,
                "rights": rights,
                "autoCacheProfile": convert_and_respect_annotation_metadata(
                    object_=auto_cache_profile, annotation=CacheProfile, direction="write"
                ),
                "listeners": convert_and_respect_annotation_metadata(
                    object_=listeners, annotation=typing.Sequence[Connector], direction="write"
                ),
                "processors": convert_and_respect_annotation_metadata(
                    object_=processors, annotation=typing.Sequence[Connector], direction="write"
                ),
                "versionsToKeep": versions_to_keep,
                "tags": tags,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Space,
                    parse_obj_as(
                        type_=Space,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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
            if _response.status_code == 413:
                raise ContentTooLargeError(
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

    def get_space(
        self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Space]:
        """
        Returns the space definition.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Space]
            The space.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Space,
                    parse_obj_as(
                        type_=Space,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def delete_space(
        self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Optional[Space]]:
        """
        Deletes a space configuration. The data of the space may or may not be deleted, depending on the underlying storage provider.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[Space]]
            The space.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[Space],
                    parse_obj_as(
                        type_=typing.Optional[Space],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def patch_space(
        self,
        space_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        shared: typing.Optional[bool] = OMIT,
        read_only: typing.Optional[bool] = OMIT,
        copyright: typing.Optional[typing.Sequence[Copyright]] = OMIT,
        license: typing.Optional[SpaceLicense] = OMIT,
        storage: typing.Optional[SpaceStorage] = OMIT,
        extends: typing.Optional[Extension] = OMIT,
        client: typing.Optional[SpaceClientInfo] = OMIT,
        packages: typing.Optional[typing.Sequence[str]] = OMIT,
        cid: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        cache_ttl: typing.Optional[int] = OMIT,
        content_updated_at: typing.Optional[int] = OMIT,
        searchable_properties: typing.Optional[SearchableProperties] = OMIT,
        volatility_at_last_content_update: typing.Optional[float] = OMIT,
        volatility: typing.Optional[float] = OMIT,
        rights: typing.Optional[typing.Sequence[str]] = OMIT,
        auto_cache_profile: typing.Optional[CacheProfile] = OMIT,
        listeners: typing.Optional[typing.Sequence[Connector]] = OMIT,
        processors: typing.Optional[typing.Sequence[Connector]] = OMIT,
        versions_to_keep: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Dict[str, int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Space]:
        """
        Updates a space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        id : typing.Optional[str]
            The unique identifier of the space which consists of an (optional) prefix and a base part (prefix-base).

        title : typing.Optional[str]
            The space title.

        description : typing.Optional[str]
            The space description in markdown format.

        owner : typing.Optional[str]
            The identifier of the owner of this space, most likely the HERE account ID.

        shared : typing.Optional[bool]
            If set to __true__, every authenticated user can read the features in the space.
            When publishing a space it's also recommended to set the fields __copyright__ & __license__.

        read_only : typing.Optional[bool]
            A flag indicating whether the space allows write operations (false) or not (true).

        copyright : typing.Optional[typing.Sequence[Copyright]]

        license : typing.Optional[SpaceLicense]
            Information about the license bound to the data within the space.

        storage : typing.Optional[SpaceStorage]

        extends : typing.Optional[Extension]

        client : typing.Optional[SpaceClientInfo]

        packages : typing.Optional[typing.Sequence[str]]
            List of packages that this space belongs to.

        cid : typing.Optional[str]
            An additional identifier specifying a context of the owner.

        created_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been created (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        updated_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        cache_ttl : typing.Optional[int]
            The maximum amount of seconds of how long to hold objects of this Space in a cache.

        content_updated_at : typing.Optional[int]
            The UNIX Epoch time of when the content of this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        searchable_properties : typing.Optional[SearchableProperties]

        volatility_at_last_content_update : typing.Optional[float]
            The calculated volatility at the last content update time.

        volatility : typing.Optional[float]
            An indicator, if the data in the space is edited often ( value tends to 1 ) or static ( value tends to 0 ).

        rights : typing.Optional[typing.Sequence[str]]
            The list of rights the current user has when accessing the space. This property is only shown when listing spaces with the option _includeRights=true_

        auto_cache_profile : typing.Optional[CacheProfile]

        listeners : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events asynchronously.

        processors : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events synchronously.

        versions_to_keep : typing.Optional[int]
            Defines how many versions will be kept, while older versions may be purged. By default this value will be set to 1. That means there will be only one (HEAD) state of the space and no further versions will be kept. If the value is bigger than 1, then older versions, up to the "versionsToKeep" version, can be retrieved by e.g. ?version=<version_number>

        tags : typing.Optional[typing.Dict[str, int]]
            A map containing the tag ids and the respective referenced versions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Space]
            The space.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}",
            method="PATCH",
            json={
                "id": id,
                "title": title,
                "description": description,
                "owner": owner,
                "shared": shared,
                "readOnly": read_only,
                "copyright": convert_and_respect_annotation_metadata(
                    object_=copyright, annotation=typing.Sequence[Copyright], direction="write"
                ),
                "license": license,
                "storage": convert_and_respect_annotation_metadata(
                    object_=storage, annotation=SpaceStorage, direction="write"
                ),
                "extends": convert_and_respect_annotation_metadata(
                    object_=extends, annotation=Extension, direction="write"
                ),
                "client": client,
                "packages": packages,
                "cid": cid,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "cacheTTL": cache_ttl,
                "contentUpdatedAt": content_updated_at,
                "searchableProperties": searchable_properties,
                "volatilityAtLastContentUpdate": volatility_at_last_content_update,
                "volatility": volatility,
                "rights": rights,
                "autoCacheProfile": convert_and_respect_annotation_metadata(
                    object_=auto_cache_profile, annotation=CacheProfile, direction="write"
                ),
                "listeners": convert_and_respect_annotation_metadata(
                    object_=listeners, annotation=typing.Sequence[Connector], direction="write"
                ),
                "processors": convert_and_respect_annotation_metadata(
                    object_=processors, annotation=typing.Sequence[Connector], direction="write"
                ),
                "versionsToKeep": versions_to_keep,
                "tags": tags,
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
                    Space,
                    parse_obj_as(
                        type_=Space,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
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


class AsyncRawManageSpacesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_spaces(
        self,
        *,
        content_updated_at: typing.Optional[str] = None,
        include_connectors: typing.Optional[bool] = None,
        include_rights: typing.Optional[bool] = None,
        owner: typing.Optional[str] = None,
        tag: typing.Optional[str] = None,
        region: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Space]]:
        """
        Lists the spaces, which the current authenticated user has access to.

        Parameters
        ----------
        content_updated_at : typing.Optional[str]
            Additional space filter which compares the space's contentUpdatedAt timestamp with the one specified in the query, resulting in a subset of spaces.
            The format should follow the specification below
              * ?contentUpdatedAt=timestamp

            The available operators are:
              - ">=" or "=gte=" - greater than or equals
              - "<=" or "=lte=" - less than or equals
              - ">" or "=gt=" - greater than
              - "<" or "=lt=" - less than

        include_connectors : typing.Optional[bool]
            If set to _true_, the connectors for each space are included in the response.

        include_rights : typing.Optional[bool]
            If set to _true_, the access rights for each space are included in the response.

        owner : typing.Optional[str]
            Define the owner(s) of spaces to be shown in the response.
            Possible values are:

            * __me__ (_The default value;_ Show only the spaces being owned by the current user),
            * __(someOwnerId)__ (_Only for shared spaces:_ Explicitly only show spaces belonging to the specified user),
            * __others__ (Show only the spaces having been shared _excluding the own ones_),
            * __*__ (Show all spaces the current user has access to)

        tag : typing.Optional[str]
            Filter for spaces with the given tag.

        region : typing.Optional[str]
            Filter for spaces with the given region.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Space]]
            A list of spaces.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "spaces",
            method="GET",
            params={
                "contentUpdatedAt": content_updated_at,
                "includeConnectors": include_connectors,
                "includeRights": include_rights,
                "owner": owner,
                "tag": tag,
                "region": region,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Space],
                    parse_obj_as(
                        type_=typing.List[Space],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    async def post_space(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        shared: typing.Optional[bool] = OMIT,
        read_only: typing.Optional[bool] = OMIT,
        copyright: typing.Optional[typing.Sequence[Copyright]] = OMIT,
        license: typing.Optional[SpaceLicense] = OMIT,
        storage: typing.Optional[SpaceStorage] = OMIT,
        extends: typing.Optional[Extension] = OMIT,
        client: typing.Optional[SpaceClientInfo] = OMIT,
        packages: typing.Optional[typing.Sequence[str]] = OMIT,
        cid: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        cache_ttl: typing.Optional[int] = OMIT,
        content_updated_at: typing.Optional[int] = OMIT,
        searchable_properties: typing.Optional[SearchableProperties] = OMIT,
        volatility_at_last_content_update: typing.Optional[float] = OMIT,
        volatility: typing.Optional[float] = OMIT,
        rights: typing.Optional[typing.Sequence[str]] = OMIT,
        auto_cache_profile: typing.Optional[CacheProfile] = OMIT,
        listeners: typing.Optional[typing.Sequence[Connector]] = OMIT,
        processors: typing.Optional[typing.Sequence[Connector]] = OMIT,
        versions_to_keep: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Dict[str, int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Space]:
        """
        Creates a new space.

        Parameters
        ----------
        id : typing.Optional[str]
            The unique identifier of the space which consists of an (optional) prefix and a base part (prefix-base).

        title : typing.Optional[str]
            The space title.

        description : typing.Optional[str]
            The space description in markdown format.

        owner : typing.Optional[str]
            The identifier of the owner of this space, most likely the HERE account ID.

        shared : typing.Optional[bool]
            If set to __true__, every authenticated user can read the features in the space.
            When publishing a space it's also recommended to set the fields __copyright__ & __license__.

        read_only : typing.Optional[bool]
            A flag indicating whether the space allows write operations (false) or not (true).

        copyright : typing.Optional[typing.Sequence[Copyright]]

        license : typing.Optional[SpaceLicense]
            Information about the license bound to the data within the space.

        storage : typing.Optional[SpaceStorage]

        extends : typing.Optional[Extension]

        client : typing.Optional[SpaceClientInfo]

        packages : typing.Optional[typing.Sequence[str]]
            List of packages that this space belongs to.

        cid : typing.Optional[str]
            An additional identifier specifying a context of the owner.

        created_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been created (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        updated_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        cache_ttl : typing.Optional[int]
            The maximum amount of seconds of how long to hold objects of this Space in a cache.

        content_updated_at : typing.Optional[int]
            The UNIX Epoch time of when the content of this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        searchable_properties : typing.Optional[SearchableProperties]

        volatility_at_last_content_update : typing.Optional[float]
            The calculated volatility at the last content update time.

        volatility : typing.Optional[float]
            An indicator, if the data in the space is edited often ( value tends to 1 ) or static ( value tends to 0 ).

        rights : typing.Optional[typing.Sequence[str]]
            The list of rights the current user has when accessing the space. This property is only shown when listing spaces with the option _includeRights=true_

        auto_cache_profile : typing.Optional[CacheProfile]

        listeners : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events asynchronously.

        processors : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events synchronously.

        versions_to_keep : typing.Optional[int]
            Defines how many versions will be kept, while older versions may be purged. By default this value will be set to 1. That means there will be only one (HEAD) state of the space and no further versions will be kept. If the value is bigger than 1, then older versions, up to the "versionsToKeep" version, can be retrieved by e.g. ?version=<version_number>

        tags : typing.Optional[typing.Dict[str, int]]
            A map containing the tag ids and the respective referenced versions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Space]
            The space.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "spaces",
            method="POST",
            json={
                "id": id,
                "title": title,
                "description": description,
                "owner": owner,
                "shared": shared,
                "readOnly": read_only,
                "copyright": convert_and_respect_annotation_metadata(
                    object_=copyright, annotation=typing.Sequence[Copyright], direction="write"
                ),
                "license": license,
                "storage": convert_and_respect_annotation_metadata(
                    object_=storage, annotation=SpaceStorage, direction="write"
                ),
                "extends": convert_and_respect_annotation_metadata(
                    object_=extends, annotation=Extension, direction="write"
                ),
                "client": client,
                "packages": packages,
                "cid": cid,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "cacheTTL": cache_ttl,
                "contentUpdatedAt": content_updated_at,
                "searchableProperties": searchable_properties,
                "volatilityAtLastContentUpdate": volatility_at_last_content_update,
                "volatility": volatility,
                "rights": rights,
                "autoCacheProfile": convert_and_respect_annotation_metadata(
                    object_=auto_cache_profile, annotation=CacheProfile, direction="write"
                ),
                "listeners": convert_and_respect_annotation_metadata(
                    object_=listeners, annotation=typing.Sequence[Connector], direction="write"
                ),
                "processors": convert_and_respect_annotation_metadata(
                    object_=processors, annotation=typing.Sequence[Connector], direction="write"
                ),
                "versionsToKeep": versions_to_keep,
                "tags": tags,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Space,
                    parse_obj_as(
                        type_=Space,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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
            if _response.status_code == 413:
                raise ContentTooLargeError(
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

    async def get_space(
        self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Space]:
        """
        Returns the space definition.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Space]
            The space.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Space,
                    parse_obj_as(
                        type_=Space,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def delete_space(
        self, space_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Optional[Space]]:
        """
        Deletes a space configuration. The data of the space may or may not be deleted, depending on the underlying storage provider.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[Space]]
            The space.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[Space],
                    parse_obj_as(
                        type_=typing.Optional[Space],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def patch_space(
        self,
        space_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        shared: typing.Optional[bool] = OMIT,
        read_only: typing.Optional[bool] = OMIT,
        copyright: typing.Optional[typing.Sequence[Copyright]] = OMIT,
        license: typing.Optional[SpaceLicense] = OMIT,
        storage: typing.Optional[SpaceStorage] = OMIT,
        extends: typing.Optional[Extension] = OMIT,
        client: typing.Optional[SpaceClientInfo] = OMIT,
        packages: typing.Optional[typing.Sequence[str]] = OMIT,
        cid: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        cache_ttl: typing.Optional[int] = OMIT,
        content_updated_at: typing.Optional[int] = OMIT,
        searchable_properties: typing.Optional[SearchableProperties] = OMIT,
        volatility_at_last_content_update: typing.Optional[float] = OMIT,
        volatility: typing.Optional[float] = OMIT,
        rights: typing.Optional[typing.Sequence[str]] = OMIT,
        auto_cache_profile: typing.Optional[CacheProfile] = OMIT,
        listeners: typing.Optional[typing.Sequence[Connector]] = OMIT,
        processors: typing.Optional[typing.Sequence[Connector]] = OMIT,
        versions_to_keep: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Dict[str, int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Space]:
        """
        Updates a space.

        Parameters
        ----------
        space_id : str
            The unique identifier of the space.

        id : typing.Optional[str]
            The unique identifier of the space which consists of an (optional) prefix and a base part (prefix-base).

        title : typing.Optional[str]
            The space title.

        description : typing.Optional[str]
            The space description in markdown format.

        owner : typing.Optional[str]
            The identifier of the owner of this space, most likely the HERE account ID.

        shared : typing.Optional[bool]
            If set to __true__, every authenticated user can read the features in the space.
            When publishing a space it's also recommended to set the fields __copyright__ & __license__.

        read_only : typing.Optional[bool]
            A flag indicating whether the space allows write operations (false) or not (true).

        copyright : typing.Optional[typing.Sequence[Copyright]]

        license : typing.Optional[SpaceLicense]
            Information about the license bound to the data within the space.

        storage : typing.Optional[SpaceStorage]

        extends : typing.Optional[Extension]

        client : typing.Optional[SpaceClientInfo]

        packages : typing.Optional[typing.Sequence[str]]
            List of packages that this space belongs to.

        cid : typing.Optional[str]
            An additional identifier specifying a context of the owner.

        created_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been created (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        updated_at : typing.Optional[int]
            The UNIX Epoch time of when this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        cache_ttl : typing.Optional[int]
            The maximum amount of seconds of how long to hold objects of this Space in a cache.

        content_updated_at : typing.Optional[int]
            The UNIX Epoch time of when the content of this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.

        searchable_properties : typing.Optional[SearchableProperties]

        volatility_at_last_content_update : typing.Optional[float]
            The calculated volatility at the last content update time.

        volatility : typing.Optional[float]
            An indicator, if the data in the space is edited often ( value tends to 1 ) or static ( value tends to 0 ).

        rights : typing.Optional[typing.Sequence[str]]
            The list of rights the current user has when accessing the space. This property is only shown when listing spaces with the option _includeRights=true_

        auto_cache_profile : typing.Optional[CacheProfile]

        listeners : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events asynchronously.

        processors : typing.Optional[typing.Sequence[Connector]]
            A list of connector configurations in which Data Hub sends events synchronously.

        versions_to_keep : typing.Optional[int]
            Defines how many versions will be kept, while older versions may be purged. By default this value will be set to 1. That means there will be only one (HEAD) state of the space and no further versions will be kept. If the value is bigger than 1, then older versions, up to the "versionsToKeep" version, can be retrieved by e.g. ?version=<version_number>

        tags : typing.Optional[typing.Dict[str, int]]
            A map containing the tag ids and the respective referenced versions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Space]
            The space.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spaces/{encode_path_param(space_id)}",
            method="PATCH",
            json={
                "id": id,
                "title": title,
                "description": description,
                "owner": owner,
                "shared": shared,
                "readOnly": read_only,
                "copyright": convert_and_respect_annotation_metadata(
                    object_=copyright, annotation=typing.Sequence[Copyright], direction="write"
                ),
                "license": license,
                "storage": convert_and_respect_annotation_metadata(
                    object_=storage, annotation=SpaceStorage, direction="write"
                ),
                "extends": convert_and_respect_annotation_metadata(
                    object_=extends, annotation=Extension, direction="write"
                ),
                "client": client,
                "packages": packages,
                "cid": cid,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "cacheTTL": cache_ttl,
                "contentUpdatedAt": content_updated_at,
                "searchableProperties": searchable_properties,
                "volatilityAtLastContentUpdate": volatility_at_last_content_update,
                "volatility": volatility,
                "rights": rights,
                "autoCacheProfile": convert_and_respect_annotation_metadata(
                    object_=auto_cache_profile, annotation=CacheProfile, direction="write"
                ),
                "listeners": convert_and_respect_annotation_metadata(
                    object_=listeners, annotation=typing.Sequence[Connector], direction="write"
                ),
                "processors": convert_and_respect_annotation_metadata(
                    object_=processors, annotation=typing.Sequence[Connector], direction="write"
                ),
                "versionsToKeep": versions_to_keep,
                "tags": tags,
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
                    Space,
                    parse_obj_as(
                        type_=Space,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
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
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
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
