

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
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.application_id import ApplicationId
from ..types.application_list import ApplicationList
from ..types.application_lists import ApplicationLists
from ..types.application_usage_response import ApplicationUsageResponse
from ..types.attribute_name_in_query import AttributeNameInQuery
from ..types.get_application_lists400response import GetApplicationLists400Response
from ..types.get_application_lists401response import GetApplicationLists401Response
from ..types.get_application_lists403response import GetApplicationLists403Response
from ..types.get_application_lists404response import GetApplicationLists404Response
from ..types.get_application_lists500response import GetApplicationLists500Response
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawApplicationListsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_application_lists(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApplicationLists]:
        """
        Get the application lists and the number of application lists for the organization.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationLists]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "applicationLists",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationLists,
                    parse_obj_as(
                        type_=ApplicationLists,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def create_application_list(
        self,
        *,
        application_list_name: str,
        is_default: bool,
        application_ids: typing.Sequence[ApplicationId],
        application_category_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationList]:
        """
        Create an application list for the organization.

        Parameters
        ----------
        application_list_name : str
            The descriptive label for the application list.

        is_default : bool
            Specifies whether the application list is the default application list.

        application_ids : typing.Sequence[ApplicationId]
            The list of IDs for the applications.

        application_category_ids : typing.Optional[typing.Sequence[int]]
            The list of IDs for the application categories.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationList]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "applicationLists",
            method="POST",
            json={
                "applicationListName": application_list_name,
                "isDefault": is_default,
                "applicationIds": application_ids,
                "applicationCategoryIds": application_category_ids,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationList,
                    parse_obj_as(
                        type_=ApplicationList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def get_application_list(
        self, application_list_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApplicationList]:
        """
        Get the properties of an application list.

        Parameters
        ----------
        application_list_id : int
            The ID of the application list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationList]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applicationLists/{encode_path_param(application_list_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationList,
                    parse_obj_as(
                        type_=ApplicationList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def put_application_list(
        self,
        application_list_id: int,
        *,
        application_list_name: str,
        is_default: bool,
        application_ids: typing.Sequence[ApplicationId],
        application_category_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationList]:
        """
        Update the properties on the application list.

        Parameters
        ----------
        application_list_id : int
            The ID of the application list.

        application_list_name : str
            The descriptive label for the application list.

        is_default : bool
            Specifies whether the application list is the default application list.

        application_ids : typing.Sequence[ApplicationId]
            The list of IDs for the applications.

        application_category_ids : typing.Optional[typing.Sequence[int]]
            The list of IDs for the application categories.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationList]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applicationLists/{encode_path_param(application_list_id)}",
            method="PUT",
            json={
                "applicationListName": application_list_name,
                "isDefault": is_default,
                "applicationIds": application_ids,
                "applicationCategoryIds": application_category_ids,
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
                    ApplicationList,
                    parse_obj_as(
                        type_=ApplicationList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def delete_application_list(
        self, application_list_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApplicationLists]:
        """
        Delete the application list from the organization.

        Parameters
        ----------
        application_list_id : int
            The ID of the application list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationLists]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"applicationLists/{encode_path_param(application_list_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationLists,
                    parse_obj_as(
                        type_=ApplicationLists,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    def update_usage_applications(
        self,
        *,
        attribute_name: AttributeNameInQuery,
        attribute_value: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApplicationUsageResponse]:
        """
        Get the list of application information for the application lists.

        Parameters
        ----------
        attribute_name : AttributeNameInQuery
            Filter on the name of the rule attribute.

        attribute_value : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Filter on the value of the rule attribute.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplicationUsageResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "applications/usage",
            method="GET",
            params={
                "attributeName": attribute_name,
                "attributeValue": attribute_value,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationUsageResponse,
                    parse_obj_as(
                        type_=ApplicationUsageResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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


class AsyncRawApplicationListsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_application_lists(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApplicationLists]:
        """
        Get the application lists and the number of application lists for the organization.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationLists]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "applicationLists",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationLists,
                    parse_obj_as(
                        type_=ApplicationLists,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def create_application_list(
        self,
        *,
        application_list_name: str,
        is_default: bool,
        application_ids: typing.Sequence[ApplicationId],
        application_category_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationList]:
        """
        Create an application list for the organization.

        Parameters
        ----------
        application_list_name : str
            The descriptive label for the application list.

        is_default : bool
            Specifies whether the application list is the default application list.

        application_ids : typing.Sequence[ApplicationId]
            The list of IDs for the applications.

        application_category_ids : typing.Optional[typing.Sequence[int]]
            The list of IDs for the application categories.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationList]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "applicationLists",
            method="POST",
            json={
                "applicationListName": application_list_name,
                "isDefault": is_default,
                "applicationIds": application_ids,
                "applicationCategoryIds": application_category_ids,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationList,
                    parse_obj_as(
                        type_=ApplicationList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def get_application_list(
        self, application_list_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApplicationList]:
        """
        Get the properties of an application list.

        Parameters
        ----------
        application_list_id : int
            The ID of the application list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationList]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applicationLists/{encode_path_param(application_list_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationList,
                    parse_obj_as(
                        type_=ApplicationList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def put_application_list(
        self,
        application_list_id: int,
        *,
        application_list_name: str,
        is_default: bool,
        application_ids: typing.Sequence[ApplicationId],
        application_category_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationList]:
        """
        Update the properties on the application list.

        Parameters
        ----------
        application_list_id : int
            The ID of the application list.

        application_list_name : str
            The descriptive label for the application list.

        is_default : bool
            Specifies whether the application list is the default application list.

        application_ids : typing.Sequence[ApplicationId]
            The list of IDs for the applications.

        application_category_ids : typing.Optional[typing.Sequence[int]]
            The list of IDs for the application categories.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationList]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applicationLists/{encode_path_param(application_list_id)}",
            method="PUT",
            json={
                "applicationListName": application_list_name,
                "isDefault": is_default,
                "applicationIds": application_ids,
                "applicationCategoryIds": application_category_ids,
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
                    ApplicationList,
                    parse_obj_as(
                        type_=ApplicationList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def delete_application_list(
        self, application_list_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApplicationLists]:
        """
        Delete the application list from the organization.

        Parameters
        ----------
        application_list_id : int
            The ID of the application list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationLists]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"applicationLists/{encode_path_param(application_list_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationLists,
                    parse_obj_as(
                        type_=ApplicationLists,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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

    async def update_usage_applications(
        self,
        *,
        attribute_name: AttributeNameInQuery,
        attribute_value: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApplicationUsageResponse]:
        """
        Get the list of application information for the application lists.

        Parameters
        ----------
        attribute_name : AttributeNameInQuery
            Filter on the name of the rule attribute.

        attribute_value : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Filter on the value of the rule attribute.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplicationUsageResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "applications/usage",
            method="GET",
            params={
                "attributeName": attribute_name,
                "attributeValue": attribute_value,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplicationUsageResponse,
                    parse_obj_as(
                        type_=ApplicationUsageResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists400Response,
                        parse_obj_as(
                            type_=GetApplicationLists400Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists401Response,
                        parse_obj_as(
                            type_=GetApplicationLists401Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists403Response,
                        parse_obj_as(
                            type_=GetApplicationLists403Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists404Response,
                        parse_obj_as(
                            type_=GetApplicationLists404Response,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GetApplicationLists500Response,
                        parse_obj_as(
                            type_=GetApplicationLists500Response,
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
