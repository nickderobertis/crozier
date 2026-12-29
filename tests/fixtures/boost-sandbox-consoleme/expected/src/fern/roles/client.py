

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.app_details_array import AppDetailsArray
from ..types.aws_principal_model import AwsPrincipalModel
from ..types.cloud_trail_details_model import CloudTrailDetailsModel
from ..types.extended_aws_principal_model import ExtendedAwsPrincipalModel
from ..types.s3details_model import S3DetailsModel
from .raw_client import AsyncRawRolesClient, RawRolesClient


OMIT = typing.cast(typing.Any, ...)


class RolesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRolesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRolesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRolesClient
        """
        return self._raw_client

    def get_a_list_of_roles(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AwsPrincipalModel]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AwsPrincipalModel]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.roles.get_a_list_of_roles()
        """
        _response = self._raw_client.get_a_list_of_roles(request_options=request_options)
        return _response.data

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
    ) -> ExtendedAwsPrincipalModel:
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
        ExtendedAwsPrincipalModel
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.roles.create_a_role(
            account_id_="account_id",
            name="super_awesome_admin",
            inline_policies=[{"key": "value"}],
            managed_policies=[{"key": "value"}],
            tags=[{"key": "value"}],
        )
        """
        _response = self._raw_client.create_a_role(
            account_id_,
            inline_policies=inline_policies,
            managed_policies=managed_policies,
            tags=tags,
            name=name,
            assume_role_policy_document=assume_role_policy_document,
            cloudtrail_details=cloudtrail_details,
            s3details=s3details,
            apps=apps,
            permissions_boundary=permissions_boundary,
            config_timeline_url=config_timeline_url,
            templated=templated,
            template_link=template_link,
            created_time=created_time,
            updated_time=updated_time,
            last_used_time=last_used_time,
            description=description,
            owner=owner,
            account_id=account_id,
            account_name=account_name,
            arn=arn,
            request_options=request_options,
        )
        return _response.data

    def get_a_list_of_roles_in_an_account(
        self, account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AwsPrincipalModel]:
        """
        Parameters
        ----------
        account_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AwsPrincipalModel]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.roles.get_a_list_of_roles_in_an_account(
            account_id="account_id",
        )
        """
        _response = self._raw_client.get_a_list_of_roles_in_an_account(account_id, request_options=request_options)
        return _response.data

    def get_details_about_a_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExtendedAwsPrincipalModel:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExtendedAwsPrincipalModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.roles.get_details_about_a_role(
            account_id="account_id",
            role_name="fake_account_admin",
        )
        """
        _response = self._raw_client.get_details_about_a_role(account_id, role_name, request_options=request_options)
        return _response.data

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
    ) -> ExtendedAwsPrincipalModel:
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
        ExtendedAwsPrincipalModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.roles.update_a_role(
            account_id_="account_id",
            role_name="fake_account_admin",
            name="super_awesome_admin",
            inline_policies=[{"key": "value"}],
            managed_policies=[{"key": "value"}],
            tags=[{"key": "value"}],
        )
        """
        _response = self._raw_client.update_a_role(
            account_id_,
            role_name,
            inline_policies=inline_policies,
            managed_policies=managed_policies,
            tags=tags,
            name=name,
            assume_role_policy_document=assume_role_policy_document,
            cloudtrail_details=cloudtrail_details,
            s3details=s3details,
            apps=apps,
            permissions_boundary=permissions_boundary,
            config_timeline_url=config_timeline_url,
            templated=templated,
            template_link=template_link,
            created_time=created_time,
            updated_time=updated_time,
            last_used_time=last_used_time,
            description=description,
            owner=owner,
            account_id=account_id,
            account_name=account_name,
            arn=arn,
            request_options=request_options,
        )
        return _response.data

    def delete_a_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.roles.delete_a_role(
            account_id="account_id",
            role_name="fake_account_admin",
        )
        """
        _response = self._raw_client.delete_a_role(account_id, role_name, request_options=request_options)
        return _response.data

    def get_details_about_a_role_mtls_apps_users_only(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExtendedAwsPrincipalModel:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExtendedAwsPrincipalModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.roles.get_details_about_a_role_mtls_apps_users_only(
            account_id="account_id",
            role_name="fake_account_admin",
        )
        """
        _response = self._raw_client.get_details_about_a_role_mtls_apps_users_only(
            account_id, role_name, request_options=request_options
        )
        return _response.data

    def delete_a_role_mtls_apps_only(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.roles.delete_a_role_mtls_apps_only(
            account_id="account_id",
            role_name="fake_account_admin",
        )
        """
        _response = self._raw_client.delete_a_role_mtls_apps_only(
            account_id, role_name, request_options=request_options
        )
        return _response.data


class AsyncRolesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRolesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRolesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRolesClient
        """
        return self._raw_client

    async def get_a_list_of_roles(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AwsPrincipalModel]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AwsPrincipalModel]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.roles.get_a_list_of_roles()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_list_of_roles(request_options=request_options)
        return _response.data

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
    ) -> ExtendedAwsPrincipalModel:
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
        ExtendedAwsPrincipalModel
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.roles.create_a_role(
                account_id_="account_id",
                name="super_awesome_admin",
                inline_policies=[{"key": "value"}],
                managed_policies=[{"key": "value"}],
                tags=[{"key": "value"}],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_role(
            account_id_,
            inline_policies=inline_policies,
            managed_policies=managed_policies,
            tags=tags,
            name=name,
            assume_role_policy_document=assume_role_policy_document,
            cloudtrail_details=cloudtrail_details,
            s3details=s3details,
            apps=apps,
            permissions_boundary=permissions_boundary,
            config_timeline_url=config_timeline_url,
            templated=templated,
            template_link=template_link,
            created_time=created_time,
            updated_time=updated_time,
            last_used_time=last_used_time,
            description=description,
            owner=owner,
            account_id=account_id,
            account_name=account_name,
            arn=arn,
            request_options=request_options,
        )
        return _response.data

    async def get_a_list_of_roles_in_an_account(
        self, account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AwsPrincipalModel]:
        """
        Parameters
        ----------
        account_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AwsPrincipalModel]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.roles.get_a_list_of_roles_in_an_account(
                account_id="account_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_list_of_roles_in_an_account(
            account_id, request_options=request_options
        )
        return _response.data

    async def get_details_about_a_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExtendedAwsPrincipalModel:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExtendedAwsPrincipalModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.roles.get_details_about_a_role(
                account_id="account_id",
                role_name="fake_account_admin",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_details_about_a_role(
            account_id, role_name, request_options=request_options
        )
        return _response.data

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
    ) -> ExtendedAwsPrincipalModel:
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
        ExtendedAwsPrincipalModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.roles.update_a_role(
                account_id_="account_id",
                role_name="fake_account_admin",
                name="super_awesome_admin",
                inline_policies=[{"key": "value"}],
                managed_policies=[{"key": "value"}],
                tags=[{"key": "value"}],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_role(
            account_id_,
            role_name,
            inline_policies=inline_policies,
            managed_policies=managed_policies,
            tags=tags,
            name=name,
            assume_role_policy_document=assume_role_policy_document,
            cloudtrail_details=cloudtrail_details,
            s3details=s3details,
            apps=apps,
            permissions_boundary=permissions_boundary,
            config_timeline_url=config_timeline_url,
            templated=templated,
            template_link=template_link,
            created_time=created_time,
            updated_time=updated_time,
            last_used_time=last_used_time,
            description=description,
            owner=owner,
            account_id=account_id,
            account_name=account_name,
            arn=arn,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.roles.delete_a_role(
                account_id="account_id",
                role_name="fake_account_admin",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_role(account_id, role_name, request_options=request_options)
        return _response.data

    async def get_details_about_a_role_mtls_apps_users_only(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ExtendedAwsPrincipalModel:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExtendedAwsPrincipalModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.roles.get_details_about_a_role_mtls_apps_users_only(
                account_id="account_id",
                role_name="fake_account_admin",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_details_about_a_role_mtls_apps_users_only(
            account_id, role_name, request_options=request_options
        )
        return _response.data

    async def delete_a_role_mtls_apps_only(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.roles.delete_a_role_mtls_apps_only(
                account_id="account_id",
                role_name="fake_account_admin",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_role_mtls_apps_only(
            account_id, role_name, request_options=request_options
        )
        return _response.data
