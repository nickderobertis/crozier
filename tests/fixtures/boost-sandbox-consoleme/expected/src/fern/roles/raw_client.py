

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
from ..types.app_details_array import AppDetailsArray
from ..types.aws_principal_model import AwsPrincipalModel
from ..types.cloud_trail_details_model import CloudTrailDetailsModel
from ..types.extended_aws_principal_model import ExtendedAwsPrincipalModel
from ..types.s3details_model import S3DetailsModel
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawRolesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_a_list_of_roles(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AwsPrincipalModel]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AwsPrincipalModel]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "roles",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AwsPrincipalModel],
                    parse_obj_as(
                        type_=typing.List[AwsPrincipalModel],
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

    def create_a_role(
        self,
        account_id_: str,
        *,
        inline_policies: typing.Sequence[typing.Dict[str, typing.Any]],
        managed_policies: typing.Sequence[typing.Dict[str, typing.Any]],
        tags: typing.Sequence[typing.Dict[str, typing.Any]],
        name: str,
        assume_role_policy_document: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        cloudtrail_details: typing.Optional[CloudTrailDetailsModel] = OMIT,
        s3details: typing.Optional[S3DetailsModel] = OMIT,
        apps: typing.Optional[AppDetailsArray] = OMIT,
        permissions_boundary: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config_timeline_url: typing.Optional[str] = OMIT,
        templated: typing.Optional[bool] = OMIT,
        template_link: typing.Optional[str] = OMIT,
        created_time: typing.Optional[str] = OMIT,
        updated_time: typing.Optional[str] = OMIT,
        last_used_time: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        account_id: typing.Optional[str] = OMIT,
        account_name: typing.Optional[str] = OMIT,
        arn: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExtendedAwsPrincipalModel]:
        """
        Parameters
        ----------
        account_id_ : str

        inline_policies : typing.Sequence[typing.Dict[str, typing.Any]]

        managed_policies : typing.Sequence[typing.Dict[str, typing.Any]]

        tags : typing.Sequence[typing.Dict[str, typing.Any]]

        name : str

        assume_role_policy_document : typing.Optional[typing.Dict[str, typing.Any]]

        cloudtrail_details : typing.Optional[CloudTrailDetailsModel]

        s3details : typing.Optional[S3DetailsModel]

        apps : typing.Optional[AppDetailsArray]

        permissions_boundary : typing.Optional[typing.Dict[str, typing.Any]]

        config_timeline_url : typing.Optional[str]
            A link to the role's AWS Config Timeline

        templated : typing.Optional[bool]

        template_link : typing.Optional[str]

        created_time : typing.Optional[str]

        updated_time : typing.Optional[str]

        last_used_time : typing.Optional[str]

        description : typing.Optional[str]

        owner : typing.Optional[str]
            A string depicting the owning user or group for a given AWS principal. Typically determined by one or
            more tags on the principal.

        account_id : typing.Optional[str]

        account_name : typing.Optional[str]

        arn : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExtendedAwsPrincipalModel]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"roles/{encode_path_param(account_id_)}",
            method="POST",
            json={
                "inline_policies": inline_policies,
                "assume_role_policy_document": assume_role_policy_document,
                "cloudtrail_details": convert_and_respect_annotation_metadata(
                    object_=cloudtrail_details, annotation=CloudTrailDetailsModel, direction="write"
                ),
                "s3_details": convert_and_respect_annotation_metadata(
                    object_=s3details, annotation=S3DetailsModel, direction="write"
                ),
                "apps": convert_and_respect_annotation_metadata(
                    object_=apps, annotation=AppDetailsArray, direction="write"
                ),
                "managed_policies": managed_policies,
                "permissions_boundary": permissions_boundary,
                "tags": tags,
                "config_timeline_url": config_timeline_url,
                "templated": templated,
                "template_link": template_link,
                "created_time": created_time,
                "updated_time": updated_time,
                "last_used_time": last_used_time,
                "description": description,
                "owner": owner,
                "name": name,
                "account_id": account_id,
                "account_name": account_name,
                "arn": arn,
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
                    ExtendedAwsPrincipalModel,
                    parse_obj_as(
                        type_=ExtendedAwsPrincipalModel,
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

    def get_a_list_of_roles_in_an_account(
        self, account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AwsPrincipalModel]]:
        """
        Parameters
        ----------
        account_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AwsPrincipalModel]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"roles/{encode_path_param(account_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AwsPrincipalModel],
                    parse_obj_as(
                        type_=typing.List[AwsPrincipalModel],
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

    def get_details_about_a_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ExtendedAwsPrincipalModel]:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExtendedAwsPrincipalModel]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"roles/{encode_path_param(account_id)}/{encode_path_param(role_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExtendedAwsPrincipalModel,
                    parse_obj_as(
                        type_=ExtendedAwsPrincipalModel,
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

    def update_a_role(
        self,
        account_id_: str,
        role_name: str,
        *,
        inline_policies: typing.Sequence[typing.Dict[str, typing.Any]],
        managed_policies: typing.Sequence[typing.Dict[str, typing.Any]],
        tags: typing.Sequence[typing.Dict[str, typing.Any]],
        name: str,
        assume_role_policy_document: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        cloudtrail_details: typing.Optional[CloudTrailDetailsModel] = OMIT,
        s3details: typing.Optional[S3DetailsModel] = OMIT,
        apps: typing.Optional[AppDetailsArray] = OMIT,
        permissions_boundary: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config_timeline_url: typing.Optional[str] = OMIT,
        templated: typing.Optional[bool] = OMIT,
        template_link: typing.Optional[str] = OMIT,
        created_time: typing.Optional[str] = OMIT,
        updated_time: typing.Optional[str] = OMIT,
        last_used_time: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        account_id: typing.Optional[str] = OMIT,
        account_name: typing.Optional[str] = OMIT,
        arn: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExtendedAwsPrincipalModel]:
        """
        Parameters
        ----------
        account_id_ : str

        role_name : str

        inline_policies : typing.Sequence[typing.Dict[str, typing.Any]]

        managed_policies : typing.Sequence[typing.Dict[str, typing.Any]]

        tags : typing.Sequence[typing.Dict[str, typing.Any]]

        name : str

        assume_role_policy_document : typing.Optional[typing.Dict[str, typing.Any]]

        cloudtrail_details : typing.Optional[CloudTrailDetailsModel]

        s3details : typing.Optional[S3DetailsModel]

        apps : typing.Optional[AppDetailsArray]

        permissions_boundary : typing.Optional[typing.Dict[str, typing.Any]]

        config_timeline_url : typing.Optional[str]
            A link to the role's AWS Config Timeline

        templated : typing.Optional[bool]

        template_link : typing.Optional[str]

        created_time : typing.Optional[str]

        updated_time : typing.Optional[str]

        last_used_time : typing.Optional[str]

        description : typing.Optional[str]

        owner : typing.Optional[str]
            A string depicting the owning user or group for a given AWS principal. Typically determined by one or
            more tags on the principal.

        account_id : typing.Optional[str]

        account_name : typing.Optional[str]

        arn : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExtendedAwsPrincipalModel]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"roles/{encode_path_param(account_id_)}/{encode_path_param(role_name)}",
            method="PUT",
            json={
                "inline_policies": inline_policies,
                "assume_role_policy_document": assume_role_policy_document,
                "cloudtrail_details": convert_and_respect_annotation_metadata(
                    object_=cloudtrail_details, annotation=CloudTrailDetailsModel, direction="write"
                ),
                "s3_details": convert_and_respect_annotation_metadata(
                    object_=s3details, annotation=S3DetailsModel, direction="write"
                ),
                "apps": convert_and_respect_annotation_metadata(
                    object_=apps, annotation=AppDetailsArray, direction="write"
                ),
                "managed_policies": managed_policies,
                "permissions_boundary": permissions_boundary,
                "tags": tags,
                "config_timeline_url": config_timeline_url,
                "templated": templated,
                "template_link": template_link,
                "created_time": created_time,
                "updated_time": updated_time,
                "last_used_time": last_used_time,
                "description": description,
                "owner": owner,
                "name": name,
                "account_id": account_id,
                "account_name": account_name,
                "arn": arn,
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
                    ExtendedAwsPrincipalModel,
                    parse_obj_as(
                        type_=ExtendedAwsPrincipalModel,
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

    def delete_a_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"roles/{encode_path_param(account_id)}/{encode_path_param(role_name)}",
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

    def get_details_about_a_role_mtls_apps_users_only(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ExtendedAwsPrincipalModel]:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExtendedAwsPrincipalModel]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"mtls/roles/{encode_path_param(account_id)}/{encode_path_param(role_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExtendedAwsPrincipalModel,
                    parse_obj_as(
                        type_=ExtendedAwsPrincipalModel,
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

    def delete_a_role_mtls_apps_only(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"mtls/roles/{encode_path_param(account_id)}/{encode_path_param(role_name)}",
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


class AsyncRawRolesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_a_list_of_roles(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AwsPrincipalModel]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AwsPrincipalModel]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "roles",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AwsPrincipalModel],
                    parse_obj_as(
                        type_=typing.List[AwsPrincipalModel],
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

    async def create_a_role(
        self,
        account_id_: str,
        *,
        inline_policies: typing.Sequence[typing.Dict[str, typing.Any]],
        managed_policies: typing.Sequence[typing.Dict[str, typing.Any]],
        tags: typing.Sequence[typing.Dict[str, typing.Any]],
        name: str,
        assume_role_policy_document: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        cloudtrail_details: typing.Optional[CloudTrailDetailsModel] = OMIT,
        s3details: typing.Optional[S3DetailsModel] = OMIT,
        apps: typing.Optional[AppDetailsArray] = OMIT,
        permissions_boundary: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config_timeline_url: typing.Optional[str] = OMIT,
        templated: typing.Optional[bool] = OMIT,
        template_link: typing.Optional[str] = OMIT,
        created_time: typing.Optional[str] = OMIT,
        updated_time: typing.Optional[str] = OMIT,
        last_used_time: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        account_id: typing.Optional[str] = OMIT,
        account_name: typing.Optional[str] = OMIT,
        arn: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExtendedAwsPrincipalModel]:
        """
        Parameters
        ----------
        account_id_ : str

        inline_policies : typing.Sequence[typing.Dict[str, typing.Any]]

        managed_policies : typing.Sequence[typing.Dict[str, typing.Any]]

        tags : typing.Sequence[typing.Dict[str, typing.Any]]

        name : str

        assume_role_policy_document : typing.Optional[typing.Dict[str, typing.Any]]

        cloudtrail_details : typing.Optional[CloudTrailDetailsModel]

        s3details : typing.Optional[S3DetailsModel]

        apps : typing.Optional[AppDetailsArray]

        permissions_boundary : typing.Optional[typing.Dict[str, typing.Any]]

        config_timeline_url : typing.Optional[str]
            A link to the role's AWS Config Timeline

        templated : typing.Optional[bool]

        template_link : typing.Optional[str]

        created_time : typing.Optional[str]

        updated_time : typing.Optional[str]

        last_used_time : typing.Optional[str]

        description : typing.Optional[str]

        owner : typing.Optional[str]
            A string depicting the owning user or group for a given AWS principal. Typically determined by one or
            more tags on the principal.

        account_id : typing.Optional[str]

        account_name : typing.Optional[str]

        arn : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExtendedAwsPrincipalModel]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"roles/{encode_path_param(account_id_)}",
            method="POST",
            json={
                "inline_policies": inline_policies,
                "assume_role_policy_document": assume_role_policy_document,
                "cloudtrail_details": convert_and_respect_annotation_metadata(
                    object_=cloudtrail_details, annotation=CloudTrailDetailsModel, direction="write"
                ),
                "s3_details": convert_and_respect_annotation_metadata(
                    object_=s3details, annotation=S3DetailsModel, direction="write"
                ),
                "apps": convert_and_respect_annotation_metadata(
                    object_=apps, annotation=AppDetailsArray, direction="write"
                ),
                "managed_policies": managed_policies,
                "permissions_boundary": permissions_boundary,
                "tags": tags,
                "config_timeline_url": config_timeline_url,
                "templated": templated,
                "template_link": template_link,
                "created_time": created_time,
                "updated_time": updated_time,
                "last_used_time": last_used_time,
                "description": description,
                "owner": owner,
                "name": name,
                "account_id": account_id,
                "account_name": account_name,
                "arn": arn,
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
                    ExtendedAwsPrincipalModel,
                    parse_obj_as(
                        type_=ExtendedAwsPrincipalModel,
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

    async def get_a_list_of_roles_in_an_account(
        self, account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AwsPrincipalModel]]:
        """
        Parameters
        ----------
        account_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AwsPrincipalModel]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"roles/{encode_path_param(account_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AwsPrincipalModel],
                    parse_obj_as(
                        type_=typing.List[AwsPrincipalModel],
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

    async def get_details_about_a_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ExtendedAwsPrincipalModel]:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExtendedAwsPrincipalModel]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"roles/{encode_path_param(account_id)}/{encode_path_param(role_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExtendedAwsPrincipalModel,
                    parse_obj_as(
                        type_=ExtendedAwsPrincipalModel,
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

    async def update_a_role(
        self,
        account_id_: str,
        role_name: str,
        *,
        inline_policies: typing.Sequence[typing.Dict[str, typing.Any]],
        managed_policies: typing.Sequence[typing.Dict[str, typing.Any]],
        tags: typing.Sequence[typing.Dict[str, typing.Any]],
        name: str,
        assume_role_policy_document: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        cloudtrail_details: typing.Optional[CloudTrailDetailsModel] = OMIT,
        s3details: typing.Optional[S3DetailsModel] = OMIT,
        apps: typing.Optional[AppDetailsArray] = OMIT,
        permissions_boundary: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        config_timeline_url: typing.Optional[str] = OMIT,
        templated: typing.Optional[bool] = OMIT,
        template_link: typing.Optional[str] = OMIT,
        created_time: typing.Optional[str] = OMIT,
        updated_time: typing.Optional[str] = OMIT,
        last_used_time: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        account_id: typing.Optional[str] = OMIT,
        account_name: typing.Optional[str] = OMIT,
        arn: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExtendedAwsPrincipalModel]:
        """
        Parameters
        ----------
        account_id_ : str

        role_name : str

        inline_policies : typing.Sequence[typing.Dict[str, typing.Any]]

        managed_policies : typing.Sequence[typing.Dict[str, typing.Any]]

        tags : typing.Sequence[typing.Dict[str, typing.Any]]

        name : str

        assume_role_policy_document : typing.Optional[typing.Dict[str, typing.Any]]

        cloudtrail_details : typing.Optional[CloudTrailDetailsModel]

        s3details : typing.Optional[S3DetailsModel]

        apps : typing.Optional[AppDetailsArray]

        permissions_boundary : typing.Optional[typing.Dict[str, typing.Any]]

        config_timeline_url : typing.Optional[str]
            A link to the role's AWS Config Timeline

        templated : typing.Optional[bool]

        template_link : typing.Optional[str]

        created_time : typing.Optional[str]

        updated_time : typing.Optional[str]

        last_used_time : typing.Optional[str]

        description : typing.Optional[str]

        owner : typing.Optional[str]
            A string depicting the owning user or group for a given AWS principal. Typically determined by one or
            more tags on the principal.

        account_id : typing.Optional[str]

        account_name : typing.Optional[str]

        arn : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExtendedAwsPrincipalModel]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"roles/{encode_path_param(account_id_)}/{encode_path_param(role_name)}",
            method="PUT",
            json={
                "inline_policies": inline_policies,
                "assume_role_policy_document": assume_role_policy_document,
                "cloudtrail_details": convert_and_respect_annotation_metadata(
                    object_=cloudtrail_details, annotation=CloudTrailDetailsModel, direction="write"
                ),
                "s3_details": convert_and_respect_annotation_metadata(
                    object_=s3details, annotation=S3DetailsModel, direction="write"
                ),
                "apps": convert_and_respect_annotation_metadata(
                    object_=apps, annotation=AppDetailsArray, direction="write"
                ),
                "managed_policies": managed_policies,
                "permissions_boundary": permissions_boundary,
                "tags": tags,
                "config_timeline_url": config_timeline_url,
                "templated": templated,
                "template_link": template_link,
                "created_time": created_time,
                "updated_time": updated_time,
                "last_used_time": last_used_time,
                "description": description,
                "owner": owner,
                "name": name,
                "account_id": account_id,
                "account_name": account_name,
                "arn": arn,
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
                    ExtendedAwsPrincipalModel,
                    parse_obj_as(
                        type_=ExtendedAwsPrincipalModel,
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

    async def delete_a_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"roles/{encode_path_param(account_id)}/{encode_path_param(role_name)}",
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

    async def get_details_about_a_role_mtls_apps_users_only(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ExtendedAwsPrincipalModel]:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExtendedAwsPrincipalModel]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"mtls/roles/{encode_path_param(account_id)}/{encode_path_param(role_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExtendedAwsPrincipalModel,
                    parse_obj_as(
                        type_=ExtendedAwsPrincipalModel,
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

    async def delete_a_role_mtls_apps_only(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"mtls/roles/{encode_path_param(account_id)}/{encode_path_param(role_name)}",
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
