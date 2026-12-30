

import datetime as dt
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
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error import Error
from ..types.feature import Feature
from ..types.feature_environment import FeatureEnvironment
from ..types.feature_variable import FeatureVariable
from ..types.feature_variable_update import FeatureVariableUpdate
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFeaturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_features(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Feature]]:
        """
        Get all of the Features that have been created in a given Project. Note this endpoint is incompatible with Full Stack Targeted Rollouts projects
        (default in accounts created after July 2020) and with non-legacy Full Stack projects (default in projects created after February 2021).
        See the compatible API at https://library.optimizely.com/docs/api/flags/v1/index.html#tag/Flags.

        Parameters
        ----------
        project_id : int
            The ID of the project for which you would like to get Features

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Feature]]
            Return all Features in a specified Project
        """
        _response = self._client_wrapper.httpx_client.request(
            "features",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
                "project_id": project_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Feature],
                    parse_obj_as(
                        type_=typing.List[Feature],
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_feature(
        self,
        *,
        key: str,
        project_id: int,
        archived: typing.Optional[bool] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        environments: typing.Optional[typing.Dict[str, FeatureEnvironment]] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        name: typing.Optional[str] = OMIT,
        variables: typing.Optional[typing.Sequence[FeatureVariable]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Feature]:
        """
        Create a Feature

        Parameters
        ----------
        key : str
            Unique string identifier for this Feature within the Project

        project_id : int
            The ID of the Project this Feature belongs to

        archived : typing.Optional[bool]
            Whether the Feature has been archived

        created : typing.Optional[dt.datetime]
            Time when the Feature was created

        description : typing.Optional[str]
            A short description of this Feature

        environments : typing.Optional[typing.Dict[str, FeatureEnvironment]]
            The configuration for this Feature's Rollout within each Environment, keyed by Environment key

        id : typing.Optional[int]
            The ID of this Feature

        last_modified : typing.Optional[dt.datetime]
            Date last modified

        name : typing.Optional[str]
            Name of the Feature

        variables : typing.Optional[typing.Sequence[FeatureVariable]]
            Variables define the dynamic configuration of a feature, and each variable can take on a different value on a per-variation basis within a feature test.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Feature]
            Successfully created the Feature
        """
        _response = self._client_wrapper.httpx_client.request(
            "features",
            method="POST",
            json={
                "archived": archived,
                "created": created,
                "description": description,
                "environments": convert_and_respect_annotation_metadata(
                    object_=environments, annotation=typing.Dict[str, FeatureEnvironment], direction="write"
                ),
                "id": id,
                "key": key,
                "last_modified": last_modified,
                "name": name,
                "project_id": project_id,
                "variables": convert_and_respect_annotation_metadata(
                    object_=variables, annotation=typing.Sequence[FeatureVariable], direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Feature,
                    parse_obj_as(
                        type_=Feature,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_feature(
        self, feature_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Feature]:
        """
        Get metadata for a single Feature. Note this endpoint is incompatible with Full Stack Targeted Rollouts projects
        (default in accounts created after July 2020) and with non-legacy Full Stack projects (default in projects created after February 2021).
        See the compatible API at https://library.optimizely.com/docs/api/flags/v1/index.html#tag/Flags.

        Parameters
        ----------
        feature_id : int
            The unique identifier for the Feature

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Feature]
            Successfully retrieved the Feature
        """
        _response = self._client_wrapper.httpx_client.request(
            f"features/{encode_path_param(feature_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Feature,
                    parse_obj_as(
                        type_=Feature,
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def delete_feature(
        self, feature_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Archive a Feature

        Parameters
        ----------
        feature_id : int
            The ID of the Feature you'd like to archive

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"features/{encode_path_param(feature_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def update_feature(
        self,
        feature_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        environments: typing.Optional[typing.Dict[str, FeatureEnvironment]] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        variables: typing.Optional[typing.Sequence[FeatureVariableUpdate]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Feature]:
        """
        Update a Feature by ID

        Parameters
        ----------
        feature_id : int
            The unique identifier for the Feature

        archived : typing.Optional[bool]
            Whether the Feature has been archived

        description : typing.Optional[str]
            A short description of this Feature

        environments : typing.Optional[typing.Dict[str, FeatureEnvironment]]
            The configuration for this Feature's Rollout within each Environment, keyed by Environment key.

        key : typing.Optional[str]
            Unique string identifier for this Feature within the Project

        name : typing.Optional[str]
            Name of the Feature

        variables : typing.Optional[typing.Sequence[FeatureVariableUpdate]]
            Variables define the dynamic configuration of a feature, and each variable can take on a different value on a per-variation basis within a feature test.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Feature]
            Successfully updated the Feature
        """
        _response = self._client_wrapper.httpx_client.request(
            f"features/{encode_path_param(feature_id)}",
            method="PATCH",
            json={
                "archived": archived,
                "description": description,
                "environments": convert_and_respect_annotation_metadata(
                    object_=environments, annotation=typing.Dict[str, FeatureEnvironment], direction="write"
                ),
                "key": key,
                "name": name,
                "variables": convert_and_respect_annotation_metadata(
                    object_=variables, annotation=typing.Sequence[FeatureVariableUpdate], direction="write"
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
                    Feature,
                    parse_obj_as(
                        type_=Feature,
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawFeaturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_features(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Feature]]:
        """
        Get all of the Features that have been created in a given Project. Note this endpoint is incompatible with Full Stack Targeted Rollouts projects
        (default in accounts created after July 2020) and with non-legacy Full Stack projects (default in projects created after February 2021).
        See the compatible API at https://library.optimizely.com/docs/api/flags/v1/index.html#tag/Flags.

        Parameters
        ----------
        project_id : int
            The ID of the project for which you would like to get Features

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Feature]]
            Return all Features in a specified Project
        """
        _response = await self._client_wrapper.httpx_client.request(
            "features",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
                "project_id": project_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Feature],
                    parse_obj_as(
                        type_=typing.List[Feature],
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_feature(
        self,
        *,
        key: str,
        project_id: int,
        archived: typing.Optional[bool] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        environments: typing.Optional[typing.Dict[str, FeatureEnvironment]] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        name: typing.Optional[str] = OMIT,
        variables: typing.Optional[typing.Sequence[FeatureVariable]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Feature]:
        """
        Create a Feature

        Parameters
        ----------
        key : str
            Unique string identifier for this Feature within the Project

        project_id : int
            The ID of the Project this Feature belongs to

        archived : typing.Optional[bool]
            Whether the Feature has been archived

        created : typing.Optional[dt.datetime]
            Time when the Feature was created

        description : typing.Optional[str]
            A short description of this Feature

        environments : typing.Optional[typing.Dict[str, FeatureEnvironment]]
            The configuration for this Feature's Rollout within each Environment, keyed by Environment key

        id : typing.Optional[int]
            The ID of this Feature

        last_modified : typing.Optional[dt.datetime]
            Date last modified

        name : typing.Optional[str]
            Name of the Feature

        variables : typing.Optional[typing.Sequence[FeatureVariable]]
            Variables define the dynamic configuration of a feature, and each variable can take on a different value on a per-variation basis within a feature test.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Feature]
            Successfully created the Feature
        """
        _response = await self._client_wrapper.httpx_client.request(
            "features",
            method="POST",
            json={
                "archived": archived,
                "created": created,
                "description": description,
                "environments": convert_and_respect_annotation_metadata(
                    object_=environments, annotation=typing.Dict[str, FeatureEnvironment], direction="write"
                ),
                "id": id,
                "key": key,
                "last_modified": last_modified,
                "name": name,
                "project_id": project_id,
                "variables": convert_and_respect_annotation_metadata(
                    object_=variables, annotation=typing.Sequence[FeatureVariable], direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Feature,
                    parse_obj_as(
                        type_=Feature,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_feature(
        self, feature_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Feature]:
        """
        Get metadata for a single Feature. Note this endpoint is incompatible with Full Stack Targeted Rollouts projects
        (default in accounts created after July 2020) and with non-legacy Full Stack projects (default in projects created after February 2021).
        See the compatible API at https://library.optimizely.com/docs/api/flags/v1/index.html#tag/Flags.

        Parameters
        ----------
        feature_id : int
            The unique identifier for the Feature

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Feature]
            Successfully retrieved the Feature
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"features/{encode_path_param(feature_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Feature,
                    parse_obj_as(
                        type_=Feature,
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def delete_feature(
        self, feature_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Archive a Feature

        Parameters
        ----------
        feature_id : int
            The ID of the Feature you'd like to archive

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"features/{encode_path_param(feature_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def update_feature(
        self,
        feature_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        environments: typing.Optional[typing.Dict[str, FeatureEnvironment]] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        variables: typing.Optional[typing.Sequence[FeatureVariableUpdate]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Feature]:
        """
        Update a Feature by ID

        Parameters
        ----------
        feature_id : int
            The unique identifier for the Feature

        archived : typing.Optional[bool]
            Whether the Feature has been archived

        description : typing.Optional[str]
            A short description of this Feature

        environments : typing.Optional[typing.Dict[str, FeatureEnvironment]]
            The configuration for this Feature's Rollout within each Environment, keyed by Environment key.

        key : typing.Optional[str]
            Unique string identifier for this Feature within the Project

        name : typing.Optional[str]
            Name of the Feature

        variables : typing.Optional[typing.Sequence[FeatureVariableUpdate]]
            Variables define the dynamic configuration of a feature, and each variable can take on a different value on a per-variation basis within a feature test.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Feature]
            Successfully updated the Feature
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"features/{encode_path_param(feature_id)}",
            method="PATCH",
            json={
                "archived": archived,
                "description": description,
                "environments": convert_and_respect_annotation_metadata(
                    object_=environments, annotation=typing.Dict[str, FeatureEnvironment], direction="write"
                ),
                "key": key,
                "name": name,
                "variables": convert_and_respect_annotation_metadata(
                    object_=variables, annotation=typing.Sequence[FeatureVariableUpdate], direction="write"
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
                    Feature,
                    parse_obj_as(
                        type_=Feature,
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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
