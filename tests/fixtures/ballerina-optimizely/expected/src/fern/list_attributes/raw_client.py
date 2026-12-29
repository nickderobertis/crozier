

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
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error import Error
from ..types.list_attribute import ListAttribute
from ..types.list_attribute_list_type import ListAttributeListType
from .types.list_attribute_update_list_type import ListAttributeUpdateListType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawListAttributesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_list_attributes(
        self, *, project_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[ListAttribute]]:
        """
        Get all of the List Attributes that have been created in a given project.

        Parameters
        ----------
        project_id : int
            The ID of the project for which you would like to get List Attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ListAttribute]]
            Return all List Attributes in the specified Project
        """
        _response = self._client_wrapper.httpx_client.request(
            "list_attributes",
            method="GET",
            params={
                "project_id": project_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ListAttribute],
                    parse_obj_as(
                        type_=typing.List[ListAttribute],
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

    def create_list_attribute(
        self,
        *,
        key_field: str,
        name: str,
        project_id: int,
        account_id: typing.Optional[int] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        aws_access_key: typing.Optional[str] = OMIT,
        aws_secret_key: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        list_content: typing.Optional[str] = OMIT,
        list_type: typing.Optional[ListAttributeListType] = OMIT,
        s3path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListAttribute]:
        """
        Create a List Attribue with provided `name`, `list_type` and `key_field`. Fields `description` and `list_content` are optional.

        Parameters
        ----------
        key_field : str
            The name of the object which holds targeting ids on your website

        name : str
            A unique, human-readable name for the List Attribute

        project_id : int
            The ID of the project the List Attribute belongs to

        account_id : typing.Optional[int]
            The unique identifier for the Optimizely account

        archived : typing.Optional[bool]
            Whether or not the List Attribute has been archived

        aws_access_key : typing.Optional[str]
            AWS access key to upload List Attribute source file to S3

        aws_secret_key : typing.Optional[str]
            AWS secret key to upload List Attribute source file to S3

        created : typing.Optional[dt.datetime]
            Time when the List Attribute was created

        description : typing.Optional[str]
            A short description of the List Attribute

        id : typing.Optional[int]
            The unique identifier for the List Attribute

        last_modified : typing.Optional[dt.datetime]
            The last time the List Attribute was modified

        list_content : typing.Optional[str]
            A comma separated string of IDs or ZIP Codes. Items will be matched against the key_field to determine if an active visitor should be targeted by the list.  Note that if the list currently contains data, providing this value will overwrite the previous data.

        list_type : typing.Optional[ListAttributeListType]
            The type of data object which holds targeting ids on your website (cookies, query parameters, zip codes, Global JS variables)

        s3path : typing.Optional[str]
            S3 path containing files used to populate the List Attribute with data. Can be used with an S3 client or CLI to upload data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListAttribute]
            Successfully created the List Attribute
        """
        _response = self._client_wrapper.httpx_client.request(
            "list_attributes",
            method="POST",
            json={
                "account_id": account_id,
                "archived": archived,
                "aws_access_key": aws_access_key,
                "aws_secret_key": aws_secret_key,
                "created": created,
                "description": description,
                "id": id,
                "key_field": key_field,
                "last_modified": last_modified,
                "list_content": list_content,
                "list_type": list_type,
                "name": name,
                "project_id": project_id,
                "s3_path": s3path,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListAttribute,
                    parse_obj_as(
                        type_=ListAttribute,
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

    def get_list_attribute(
        self, list_attribute_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListAttribute]:
        """
        Get metadata for a single List Attribute.

        Parameters
        ----------
        list_attribute_id : int
            the unique identifier for the List Attribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListAttribute]
            Successfully retrieved List Attribute
        """
        _response = self._client_wrapper.httpx_client.request(
            f"list_attributes/{encode_path_param(list_attribute_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListAttribute,
                    parse_obj_as(
                        type_=ListAttribute,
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

    def archive_list_attribute(
        self, list_attribute_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Archive List Attribute by ID

        Parameters
        ----------
        list_attribute_id : int
            The ID of the List Attribute you'd like to archive

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"list_attributes/{encode_path_param(list_attribute_id)}",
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

    def update_list_attribute(
        self,
        list_attribute_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        key_field: typing.Optional[str] = OMIT,
        list_content: typing.Optional[str] = OMIT,
        list_type: typing.Optional[ListAttributeUpdateListType] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListAttribute]:
        """
        Overwrite the List Attribute with the provided id. Required arguments are identical to creating a new List Attribute.

        Parameters
        ----------
        list_attribute_id : int
            The ID of the List Attribute you'd like to update

        archived : typing.Optional[bool]
            Whether or not the List Attribute has been archived

        description : typing.Optional[str]
            A short description of the List Attribute

        key_field : typing.Optional[str]
            The name of the object which holds targeting ids on your website

        list_content : typing.Optional[str]
            A comma separated string of IDs or ZIP Codes. Items will be matched against the key_field to determine if an active visitor should be targeted by the list.  Note that if the list currently contains data, providing this value will overwrite the previous data.

        list_type : typing.Optional[ListAttributeUpdateListType]
            The type of data object which holds targeting ids on your website (cookies, query parameters, zip codes, Global JS variables)

        name : typing.Optional[str]
            A unique, human-readable name for the List Attribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListAttribute]
            Successfully updated the List Attribute
        """
        _response = self._client_wrapper.httpx_client.request(
            f"list_attributes/{encode_path_param(list_attribute_id)}",
            method="PATCH",
            json={
                "archived": archived,
                "description": description,
                "key_field": key_field,
                "list_content": list_content,
                "list_type": list_type,
                "name": name,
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
                    ListAttribute,
                    parse_obj_as(
                        type_=ListAttribute,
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


class AsyncRawListAttributesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_list_attributes(
        self, *, project_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[ListAttribute]]:
        """
        Get all of the List Attributes that have been created in a given project.

        Parameters
        ----------
        project_id : int
            The ID of the project for which you would like to get List Attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ListAttribute]]
            Return all List Attributes in the specified Project
        """
        _response = await self._client_wrapper.httpx_client.request(
            "list_attributes",
            method="GET",
            params={
                "project_id": project_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ListAttribute],
                    parse_obj_as(
                        type_=typing.List[ListAttribute],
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

    async def create_list_attribute(
        self,
        *,
        key_field: str,
        name: str,
        project_id: int,
        account_id: typing.Optional[int] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        aws_access_key: typing.Optional[str] = OMIT,
        aws_secret_key: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        list_content: typing.Optional[str] = OMIT,
        list_type: typing.Optional[ListAttributeListType] = OMIT,
        s3path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListAttribute]:
        """
        Create a List Attribue with provided `name`, `list_type` and `key_field`. Fields `description` and `list_content` are optional.

        Parameters
        ----------
        key_field : str
            The name of the object which holds targeting ids on your website

        name : str
            A unique, human-readable name for the List Attribute

        project_id : int
            The ID of the project the List Attribute belongs to

        account_id : typing.Optional[int]
            The unique identifier for the Optimizely account

        archived : typing.Optional[bool]
            Whether or not the List Attribute has been archived

        aws_access_key : typing.Optional[str]
            AWS access key to upload List Attribute source file to S3

        aws_secret_key : typing.Optional[str]
            AWS secret key to upload List Attribute source file to S3

        created : typing.Optional[dt.datetime]
            Time when the List Attribute was created

        description : typing.Optional[str]
            A short description of the List Attribute

        id : typing.Optional[int]
            The unique identifier for the List Attribute

        last_modified : typing.Optional[dt.datetime]
            The last time the List Attribute was modified

        list_content : typing.Optional[str]
            A comma separated string of IDs or ZIP Codes. Items will be matched against the key_field to determine if an active visitor should be targeted by the list.  Note that if the list currently contains data, providing this value will overwrite the previous data.

        list_type : typing.Optional[ListAttributeListType]
            The type of data object which holds targeting ids on your website (cookies, query parameters, zip codes, Global JS variables)

        s3path : typing.Optional[str]
            S3 path containing files used to populate the List Attribute with data. Can be used with an S3 client or CLI to upload data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListAttribute]
            Successfully created the List Attribute
        """
        _response = await self._client_wrapper.httpx_client.request(
            "list_attributes",
            method="POST",
            json={
                "account_id": account_id,
                "archived": archived,
                "aws_access_key": aws_access_key,
                "aws_secret_key": aws_secret_key,
                "created": created,
                "description": description,
                "id": id,
                "key_field": key_field,
                "last_modified": last_modified,
                "list_content": list_content,
                "list_type": list_type,
                "name": name,
                "project_id": project_id,
                "s3_path": s3path,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListAttribute,
                    parse_obj_as(
                        type_=ListAttribute,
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

    async def get_list_attribute(
        self, list_attribute_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListAttribute]:
        """
        Get metadata for a single List Attribute.

        Parameters
        ----------
        list_attribute_id : int
            the unique identifier for the List Attribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListAttribute]
            Successfully retrieved List Attribute
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"list_attributes/{encode_path_param(list_attribute_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListAttribute,
                    parse_obj_as(
                        type_=ListAttribute,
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

    async def archive_list_attribute(
        self, list_attribute_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Archive List Attribute by ID

        Parameters
        ----------
        list_attribute_id : int
            The ID of the List Attribute you'd like to archive

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"list_attributes/{encode_path_param(list_attribute_id)}",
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

    async def update_list_attribute(
        self,
        list_attribute_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        key_field: typing.Optional[str] = OMIT,
        list_content: typing.Optional[str] = OMIT,
        list_type: typing.Optional[ListAttributeUpdateListType] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListAttribute]:
        """
        Overwrite the List Attribute with the provided id. Required arguments are identical to creating a new List Attribute.

        Parameters
        ----------
        list_attribute_id : int
            The ID of the List Attribute you'd like to update

        archived : typing.Optional[bool]
            Whether or not the List Attribute has been archived

        description : typing.Optional[str]
            A short description of the List Attribute

        key_field : typing.Optional[str]
            The name of the object which holds targeting ids on your website

        list_content : typing.Optional[str]
            A comma separated string of IDs or ZIP Codes. Items will be matched against the key_field to determine if an active visitor should be targeted by the list.  Note that if the list currently contains data, providing this value will overwrite the previous data.

        list_type : typing.Optional[ListAttributeUpdateListType]
            The type of data object which holds targeting ids on your website (cookies, query parameters, zip codes, Global JS variables)

        name : typing.Optional[str]
            A unique, human-readable name for the List Attribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListAttribute]
            Successfully updated the List Attribute
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"list_attributes/{encode_path_param(list_attribute_id)}",
            method="PATCH",
            json={
                "archived": archived,
                "description": description,
                "key_field": key_field,
                "list_content": list_content,
                "list_type": list_type,
                "name": name,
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
                    ListAttribute,
                    parse_obj_as(
                        type_=ListAttribute,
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
