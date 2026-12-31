

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.audit_bundle import AuditBundle
from .raw_client import AsyncRawImportExportClient, RawImportExportClient
from .types.get_api_export_request_format import GetApiExportRequestFormat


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

    def export_apps_labels_as_csv_or_json(
        self, *, format: GetApiExportRequestFormat, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        On a network-exposed instance this read requires the admin token —
        `/api/export` is one of the gated read prefixes.

        Parameters
        ----------
        format : GetApiExportRequestFormat

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Flat dump of every tracked app, label, snapshot, notification.

        Examples
        --------
        from fern.import_export import GetApiExportRequestFormat

        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.import_export.export_apps_labels_as_csv_or_json(
            format=GetApiExportRequestFormat.CSV,
        )
        """
        _response = self._raw_client.export_apps_labels_as_csv_or_json(format=format, request_options=request_options)
        return _response.data

    def export_an_audit_bundle(
        self,
        *,
        recommender_name: typing.Optional[str] = OMIT,
        include_recommender_profile: typing.Optional[bool] = OMIT,
        migration_flow: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuditBundle:
        """
        Curated subset suitable for sharing. Notes flagged `private` are excluded
        by SQL filter at build time. See [Security & trust → Audit-bundle export
        threat model](/security#audit-bundle-export-threat-model).

        Gated: allowed when the `flag.settings.admin.export.audit_bundle` feature
        flag resolves to `on`, or when `flag.focus.workflow` is `other_handoff`.
        Otherwise 403. On a network-exposed instance the admin token is required
        too — `/api/export` is a gated read prefix, and this is a mutation.

        Parameters
        ----------
        recommender_name : typing.Optional[str]
            Free-text name attached to your annotations on the
            recipient's view. Falls back to "your friend".

        include_recommender_profile : typing.Optional[bool]
            Include the privacy profile you assessed against.

        migration_flow : typing.Optional[bool]
            Mark the bundle as a same-user migration, so the receiving
            install skips the provenance banner.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuditBundle
            Bundle ready for download.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.import_export.export_an_audit_bundle()
        """
        _response = self._raw_client.export_an_audit_bundle(
            recommender_name=recommender_name,
            include_recommender_profile=include_recommender_profile,
            migration_flow=migration_flow,
            request_options=request_options,
        )
        return _response.data

    def import_a_shared_audit_bundle(
        self, *, request: AuditBundle, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : AuditBundle

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.import_export.import_a_shared_audit_bundle(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.import_a_shared_audit_bundle(request=request, request_options=request_options)
        return _response.data

    def list_import_history_batches(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.import_export.list_import_history_batches()
        """
        _response = self._raw_client.list_import_history_batches(request_options=request_options)
        return _response.data

    def create_an_import_history_batch(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.import_export.create_an_import_history_batch()
        """
        _response = self._raw_client.create_an_import_history_batch(request_options=request_options)
        return _response.data

    def delete_an_import_history_batch(
        self, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.import_export.delete_an_import_history_batch(
            id="id",
        )
        """
        _response = self._raw_client.delete_an_import_history_batch(id=id, request_options=request_options)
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

    async def export_apps_labels_as_csv_or_json(
        self, *, format: GetApiExportRequestFormat, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        On a network-exposed instance this read requires the admin token —
        `/api/export` is one of the gated read prefixes.

        Parameters
        ----------
        format : GetApiExportRequestFormat

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Flat dump of every tracked app, label, snapshot, notification.

        Examples
        --------
        import asyncio

        from fern.import_export import GetApiExportRequestFormat

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.import_export.export_apps_labels_as_csv_or_json(
                format=GetApiExportRequestFormat.CSV,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_apps_labels_as_csv_or_json(
            format=format, request_options=request_options
        )
        return _response.data

    async def export_an_audit_bundle(
        self,
        *,
        recommender_name: typing.Optional[str] = OMIT,
        include_recommender_profile: typing.Optional[bool] = OMIT,
        migration_flow: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AuditBundle:
        """
        Curated subset suitable for sharing. Notes flagged `private` are excluded
        by SQL filter at build time. See [Security & trust → Audit-bundle export
        threat model](/security#audit-bundle-export-threat-model).

        Gated: allowed when the `flag.settings.admin.export.audit_bundle` feature
        flag resolves to `on`, or when `flag.focus.workflow` is `other_handoff`.
        Otherwise 403. On a network-exposed instance the admin token is required
        too — `/api/export` is a gated read prefix, and this is a mutation.

        Parameters
        ----------
        recommender_name : typing.Optional[str]
            Free-text name attached to your annotations on the
            recipient's view. Falls back to "your friend".

        include_recommender_profile : typing.Optional[bool]
            Include the privacy profile you assessed against.

        migration_flow : typing.Optional[bool]
            Mark the bundle as a same-user migration, so the receiving
            install skips the provenance banner.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuditBundle
            Bundle ready for download.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.import_export.export_an_audit_bundle()


        asyncio.run(main())
        """
        _response = await self._raw_client.export_an_audit_bundle(
            recommender_name=recommender_name,
            include_recommender_profile=include_recommender_profile,
            migration_flow=migration_flow,
            request_options=request_options,
        )
        return _response.data

    async def import_a_shared_audit_bundle(
        self, *, request: AuditBundle, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : AuditBundle

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.import_export.import_a_shared_audit_bundle(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.import_a_shared_audit_bundle(
            request=request, request_options=request_options
        )
        return _response.data

    async def list_import_history_batches(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.import_export.list_import_history_batches()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_import_history_batches(request_options=request_options)
        return _response.data

    async def create_an_import_history_batch(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.import_export.create_an_import_history_batch()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_an_import_history_batch(request_options=request_options)
        return _response.data

    async def delete_an_import_history_batch(
        self, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.import_export.delete_an_import_history_batch(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_an_import_history_batch(id=id, request_options=request_options)
        return _response.data
