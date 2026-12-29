

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.deploy_export_info import DeployExportInfo
from ..types.export_info import ExportInfo
from ..types.import_report import ImportReport
from .raw_client import AsyncRawExportsClient, RawExportsClient
from .types.export_request_kind import ExportRequestKind
from .types.exports_create_api_v1exports_post_request_language import ExportsCreateApiV1ExportsPostRequestLanguage


OMIT = typing.cast(typing.Any, ...)


class ExportsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExportsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExportsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExportsClient
        """
        return self._raw_client

    def deploy_export(
        self, *, run_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DeployExportInfo:
        """
        Quantise a finished GRU run under fixed-point-v1, write golden vectors and the C99 reference, verify it bit for
        bit, and serve the package from <workspace>/exports. Unsupported models are refused with the reason.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeployExportInfo
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.exports.deploy_export(
            run_id="run_id",
        )
        """
        _response = self._raw_client.deploy_export(run_id=run_id, request_options=request_options)
        return _response.data

    def exports_create(
        self,
        *,
        run_id: str,
        language: typing.Optional[ExportsCreateApiV1ExportsPostRequestLanguage] = None,
        kind: typing.Optional[ExportRequestKind] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExportInfo:
        """
        Write an experiment package into <workspace>/exports. `share` leaves user data, logs and machine paths out.

        Parameters
        ----------
        run_id : str

        language : typing.Optional[ExportsCreateApiV1ExportsPostRequestLanguage]

        kind : typing.Optional[ExportRequestKind]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportInfo
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.exports.exports_create(
            run_id="run_id",
        )
        """
        _response = self._raw_client.exports_create(
            run_id=run_id, language=language, kind=kind, request_options=request_options
        )
        return _response.data

    def exports_download(
        self, export_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        export_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.exports.exports_download(
            export_id="export_id",
        )
        """
        _response = self._raw_client.exports_download(export_id, request_options=request_options)
        return _response.data

    def imports_create(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> ImportReport:
        """
        Upload an experiment package and import it; every hash is verified before anything is written.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportReport
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.exports.imports_create()
        """
        _response = self._raw_client.imports_create(file=file, request_options=request_options)
        return _response.data


class AsyncExportsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExportsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExportsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExportsClient
        """
        return self._raw_client

    async def deploy_export(
        self, *, run_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DeployExportInfo:
        """
        Quantise a finished GRU run under fixed-point-v1, write golden vectors and the C99 reference, verify it bit for
        bit, and serve the package from <workspace>/exports. Unsupported models are refused with the reason.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeployExportInfo
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.exports.deploy_export(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deploy_export(run_id=run_id, request_options=request_options)
        return _response.data

    async def exports_create(
        self,
        *,
        run_id: str,
        language: typing.Optional[ExportsCreateApiV1ExportsPostRequestLanguage] = None,
        kind: typing.Optional[ExportRequestKind] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExportInfo:
        """
        Write an experiment package into <workspace>/exports. `share` leaves user data, logs and machine paths out.

        Parameters
        ----------
        run_id : str

        language : typing.Optional[ExportsCreateApiV1ExportsPostRequestLanguage]

        kind : typing.Optional[ExportRequestKind]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExportInfo
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.exports.exports_create(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.exports_create(
            run_id=run_id, language=language, kind=kind, request_options=request_options
        )
        return _response.data

    async def exports_download(
        self, export_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        export_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.exports.exports_download(
                export_id="export_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.exports_download(export_id, request_options=request_options)
        return _response.data

    async def imports_create(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> ImportReport:
        """
        Upload an experiment package and import it; every hash is verified before anything is written.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportReport
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.exports.imports_create()


        asyncio.run(main())
        """
        _response = await self._raw_client.imports_create(file=file, request_options=request_options)
        return _response.data
