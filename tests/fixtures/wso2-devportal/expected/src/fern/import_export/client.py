

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.application_info import ApplicationInfo
from .raw_client import AsyncRawImportExportClient, RawImportExportClient
from .types.get_applications_export_request_format import GetApplicationsExportRequestFormat


OMIT = typing.cast(typing.Any, ...)


class ImportExportClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawImportExportClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawImportExportClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawImportExportClient
        """
        return self._raw_client

    def export_an_application(
        self,
        *,
        organization_id: str,
        app_name: str,
        app_owner: str,
        with_keys: typing.Optional[bool] = None,
        format: typing.Optional[GetApplicationsExportRequestFormat] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        This operation can be used to export the details of a particular application as a zip file.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        app_name : str
            Application Name

        app_owner : str
            Owner of the Application

        with_keys : typing.Optional[bool]
            Export application keys

        format : typing.Optional[GetApplicationsExportRequestFormat]
            Format of output documents. Can be YAML or JSON.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            OK.
            Export Successful.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.import_export.export_an_application()
        """
        with self._raw_client.export_an_application(
            organization_id=organization_id,
            app_name=app_name,
            app_owner=app_owner,
            with_keys=with_keys,
            format=format,
            request_options=request_options,
        ) as r:
            yield from r.data

    def import_an_application(
        self,
        *,
        organization_id: str,
        file: core.File,
        preserve_owner: typing.Optional[bool] = None,
        skip_subscriptions: typing.Optional[bool] = None,
        app_owner: typing.Optional[str] = None,
        skip_application_keys: typing.Optional[bool] = None,
        update: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationInfo:
        """
        This operation can be used to import an application.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        file : core.File
            See core.File for more documentation

        preserve_owner : typing.Optional[bool]
            Preserve Original Creator of the Application

        skip_subscriptions : typing.Optional[bool]
            Skip importing Subscriptions of the Application

        app_owner : typing.Optional[str]
            Expected Owner of the Application in the Import Environment

        skip_application_keys : typing.Optional[bool]
            Skip importing Keys of the Application

        update : typing.Optional[bool]
            Update if application exists

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationInfo
            OK.
            Successful response with the updated object information as entity in the body.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.import_export.import_an_application(
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.import_an_application(
            organization_id=organization_id,
            file=file,
            preserve_owner=preserve_owner,
            skip_subscriptions=skip_subscriptions,
            app_owner=app_owner,
            skip_application_keys=skip_application_keys,
            update=update,
            request_options=request_options,
        )
        return _response.data


class AsyncImportExportClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawImportExportClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawImportExportClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawImportExportClient
        """
        return self._raw_client

    async def export_an_application(
        self,
        *,
        organization_id: str,
        app_name: str,
        app_owner: str,
        with_keys: typing.Optional[bool] = None,
        format: typing.Optional[GetApplicationsExportRequestFormat] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        This operation can be used to export the details of a particular application as a zip file.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        app_name : str
            Application Name

        app_owner : str
            Owner of the Application

        with_keys : typing.Optional[bool]
            Export application keys

        format : typing.Optional[GetApplicationsExportRequestFormat]
            Format of output documents. Can be YAML or JSON.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            OK.
            Export Successful.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.import_export.export_an_application()


        asyncio.run(main())
        """
        async with self._raw_client.export_an_application(
            organization_id=organization_id,
            app_name=app_name,
            app_owner=app_owner,
            with_keys=with_keys,
            format=format,
            request_options=request_options,
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def import_an_application(
        self,
        *,
        organization_id: str,
        file: core.File,
        preserve_owner: typing.Optional[bool] = None,
        skip_subscriptions: typing.Optional[bool] = None,
        app_owner: typing.Optional[str] = None,
        skip_application_keys: typing.Optional[bool] = None,
        update: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationInfo:
        """
        This operation can be used to import an application.

        Parameters
        ----------
        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        file : core.File
            See core.File for more documentation

        preserve_owner : typing.Optional[bool]
            Preserve Original Creator of the Application

        skip_subscriptions : typing.Optional[bool]
            Skip importing Subscriptions of the Application

        app_owner : typing.Optional[str]
            Expected Owner of the Application in the Import Environment

        skip_application_keys : typing.Optional[bool]
            Skip importing Keys of the Application

        update : typing.Optional[bool]
            Update if application exists

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationInfo
            OK.
            Successful response with the updated object information as entity in the body.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.import_export.import_an_application(
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.import_an_application(
            organization_id=organization_id,
            file=file,
            preserve_owner=preserve_owner,
            skip_subscriptions=skip_subscriptions,
            app_owner=app_owner,
            skip_application_keys=skip_application_keys,
            update=update,
            request_options=request_options,
        )
        return _response.data
