

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.builtin_dataset_info import BuiltinDatasetInfo
from ..types.csv_inspection import CsvInspection
from ..types.csv_options import CsvOptions
from ..types.dataset_analysis import DatasetAnalysis
from ..types.dataset_import_defaults import DatasetImportDefaults
from ..types.dataset_manifest import DatasetManifest
from ..types.dataset_origin import DatasetOrigin
from ..types.dataset_version import DatasetVersion
from ..types.diagnostic_report import DiagnosticReport
from ..types.file_entry_info import FileEntryInfo
from ..types.import_root_info import ImportRootInfo
from ..types.preprocess_preview import PreprocessPreview
from ..types.preprocessing_params import PreprocessingParams
from ..types.signal_spec import SignalSpec
from ..types.source_info_out import SourceInfoOut
from ..types.source_ref import SourceRef
from ..types.upload_result import UploadResult
from .raw_client import AsyncRawDatasetsClient, RawDatasetsClient


OMIT = typing.cast(typing.Any, ...)


class DatasetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDatasetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDatasetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDatasetsClient
        """
        return self._raw_client

    def datasets_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[DatasetManifest]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DatasetManifest]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.datasets_list()
        """
        _response = self._raw_client.datasets_list(request_options=request_options)
        return _response.data

    def datasets_builtin(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BuiltinDatasetInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BuiltinDatasetInfo]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.datasets_builtin()
        """
        _response = self._raw_client.datasets_builtin(request_options=request_options)
        return _response.data

    def dataset_csv_create(
        self,
        *,
        dataset_id: str,
        display_name: str,
        expected_sha256: str,
        source: SourceRef,
        options: typing.Optional[CsvOptions] = OMIT,
        origin: typing.Optional[DatasetOrigin] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        split: typing.Optional[DatasetImportDefaults] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetManifest:
        """
        Parameters
        ----------
        dataset_id : str

        display_name : str

        expected_sha256 : str

        source : SourceRef

        options : typing.Optional[CsvOptions]

        origin : typing.Optional[DatasetOrigin]

        signal : typing.Optional[SignalSpec]

        split : typing.Optional[DatasetImportDefaults]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetManifest
            Successful Response

        Examples
        --------
        from fern import FernApi, SourceRef

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_csv_create(
            dataset_id="dataset_id",
            display_name="display_name",
            expected_sha256="expected_sha256",
            source=SourceRef(
                path="path",
                root_id="root_id",
            ),
        )
        """
        _response = self._raw_client.dataset_csv_create(
            dataset_id=dataset_id,
            display_name=display_name,
            expected_sha256=expected_sha256,
            source=source,
            options=options,
            origin=origin,
            signal=signal,
            split=split,
            request_options=request_options,
        )
        return _response.data

    def dataset_csv_preview(
        self,
        *,
        source: SourceRef,
        options: typing.Optional[CsvOptions] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        split: typing.Optional[DatasetImportDefaults] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CsvInspection:
        """
        Parameters
        ----------
        source : SourceRef

        options : typing.Optional[CsvOptions]

        signal : typing.Optional[SignalSpec]

        split : typing.Optional[DatasetImportDefaults]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CsvInspection
            Successful Response

        Examples
        --------
        from fern import FernApi, SourceRef

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_csv_preview(
            source=SourceRef(
                path="path",
                root_id="root_id",
            ),
        )
        """
        _response = self._raw_client.dataset_csv_preview(
            source=source, options=options, signal=signal, split=split, request_options=request_options
        )
        return _response.data

    def dataset_import(
        self,
        *,
        source: SourceRef,
        dataset_id: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        guard_samples: typing.Optional[int] = OMIT,
        mapping: typing.Optional[typing.Dict[str, str]] = OMIT,
        notes: typing.Optional[str] = OMIT,
        origin: typing.Optional[DatasetOrigin] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetManifest:
        """
        Parameters
        ----------
        source : SourceRef

        dataset_id : typing.Optional[str]

        display_name : typing.Optional[str]

        guard_samples : typing.Optional[int]

        mapping : typing.Optional[typing.Dict[str, str]]

        notes : typing.Optional[str]

        origin : typing.Optional[DatasetOrigin]

        signal : typing.Optional[SignalSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetManifest
            Successful Response

        Examples
        --------
        from fern import FernApi, SourceRef

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_import(
            source=SourceRef(
                path="path",
                root_id="root_id",
            ),
        )
        """
        _response = self._raw_client.dataset_import(
            source=source,
            dataset_id=dataset_id,
            display_name=display_name,
            guard_samples=guard_samples,
            mapping=mapping,
            notes=notes,
            origin=origin,
            signal=signal,
            request_options=request_options,
        )
        return _response.data

    def dataset_import_builtin(
        self,
        *,
        name: str,
        dataset_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetManifest:
        """
        Parameters
        ----------
        name : str

        dataset_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetManifest
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_import_builtin(
            name="name",
        )
        """
        _response = self._raw_client.dataset_import_builtin(
            name=name, dataset_id=dataset_id, request_options=request_options
        )
        return _response.data

    def dataset_import_defaults(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetImportDefaults:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetImportDefaults
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_import_defaults()
        """
        _response = self._raw_client.dataset_import_defaults(request_options=request_options)
        return _response.data

    def import_roots(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[ImportRootInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ImportRootInfo]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.import_roots()
        """
        _response = self._raw_client.import_roots(request_options=request_options)
        return _response.data

    def import_root_files(
        self,
        root_id: str,
        *,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[FileEntryInfo]:
        """
        Parameters
        ----------
        root_id : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FileEntryInfo]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.import_root_files(
            root_id="root_id",
        )
        """
        _response = self._raw_client.import_root_files(root_id, path=path, request_options=request_options)
        return _response.data

    def dataset_inspect(
        self, *, path: str, root_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SourceInfoOut:
        """
        Parameters
        ----------
        path : str

        root_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SourceInfoOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_inspect(
            path="path",
            root_id="root_id",
        )
        """
        _response = self._raw_client.dataset_inspect(path=path, root_id=root_id, request_options=request_options)
        return _response.data

    def dataset_upload(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> UploadResult:
        """
        Validate the entire CSV in quarantine before publishing an import reference.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadResult
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_upload()
        """
        _response = self._raw_client.dataset_upload(file=file, request_options=request_options)
        return _response.data

    def dataset_get(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetManifest:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetManifest
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_get(
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.dataset_get(dataset_id, request_options=request_options)
        return _response.data

    def dataset_analysis(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetAnalysis:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetAnalysis
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_analysis(
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.dataset_analysis(dataset_id, version=version, request_options=request_options)
        return _response.data

    def dataset_diagnostics_latest(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[DiagnosticReport]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[DiagnosticReport]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_diagnostics_latest(
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.dataset_diagnostics_latest(dataset_id, request_options=request_options)
        return _response.data

    def dataset_diagnostics_run(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DiagnosticReport:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiagnosticReport
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_diagnostics_run(
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.dataset_diagnostics_run(
            dataset_id, version=version, request_options=request_options
        )
        return _response.data

    def dataset_update(
        self,
        dataset_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        origin: typing.Optional[DatasetOrigin] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetManifest:
        """
        Parameters
        ----------
        dataset_id : str

        display_name : typing.Optional[str]

        notes : typing.Optional[str]

        origin : typing.Optional[DatasetOrigin]

        signal : typing.Optional[SignalSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetManifest
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_update(
            dataset_id="dataset_id",
        )
        """
        _response = self._raw_client.dataset_update(
            dataset_id,
            display_name=display_name,
            notes=notes,
            origin=origin,
            signal=signal,
            request_options=request_options,
        )
        return _response.data

    def dataset_preprocess(
        self,
        dataset_id: str,
        *,
        params: PreprocessingParams,
        base_version: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetVersion:
        """
        Parameters
        ----------
        dataset_id : str

        params : PreprocessingParams

        base_version : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetVersion
            Successful Response

        Examples
        --------
        from fern import FernApi, PreprocessingParams

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_preprocess(
            dataset_id="dataset_id",
            params=PreprocessingParams(),
        )
        """
        _response = self._raw_client.dataset_preprocess(
            dataset_id, params=params, base_version=base_version, version=version, request_options=request_options
        )
        return _response.data

    def dataset_preprocess_preview(
        self,
        dataset_id: str,
        *,
        params: PreprocessingParams,
        base_version: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PreprocessPreview:
        """
        Parameters
        ----------
        dataset_id : str

        params : PreprocessingParams

        base_version : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreprocessPreview
            Successful Response

        Examples
        --------
        from fern import FernApi, PreprocessingParams

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.datasets.dataset_preprocess_preview(
            dataset_id="dataset_id",
            params=PreprocessingParams(),
        )
        """
        _response = self._raw_client.dataset_preprocess_preview(
            dataset_id, params=params, base_version=base_version, version=version, request_options=request_options
        )
        return _response.data


class AsyncDatasetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDatasetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDatasetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDatasetsClient
        """
        return self._raw_client

    async def datasets_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DatasetManifest]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DatasetManifest]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.datasets_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.datasets_list(request_options=request_options)
        return _response.data

    async def datasets_builtin(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BuiltinDatasetInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BuiltinDatasetInfo]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.datasets_builtin()


        asyncio.run(main())
        """
        _response = await self._raw_client.datasets_builtin(request_options=request_options)
        return _response.data

    async def dataset_csv_create(
        self,
        *,
        dataset_id: str,
        display_name: str,
        expected_sha256: str,
        source: SourceRef,
        options: typing.Optional[CsvOptions] = OMIT,
        origin: typing.Optional[DatasetOrigin] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        split: typing.Optional[DatasetImportDefaults] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetManifest:
        """
        Parameters
        ----------
        dataset_id : str

        display_name : str

        expected_sha256 : str

        source : SourceRef

        options : typing.Optional[CsvOptions]

        origin : typing.Optional[DatasetOrigin]

        signal : typing.Optional[SignalSpec]

        split : typing.Optional[DatasetImportDefaults]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetManifest
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SourceRef

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_csv_create(
                dataset_id="dataset_id",
                display_name="display_name",
                expected_sha256="expected_sha256",
                source=SourceRef(
                    path="path",
                    root_id="root_id",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_csv_create(
            dataset_id=dataset_id,
            display_name=display_name,
            expected_sha256=expected_sha256,
            source=source,
            options=options,
            origin=origin,
            signal=signal,
            split=split,
            request_options=request_options,
        )
        return _response.data

    async def dataset_csv_preview(
        self,
        *,
        source: SourceRef,
        options: typing.Optional[CsvOptions] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        split: typing.Optional[DatasetImportDefaults] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CsvInspection:
        """
        Parameters
        ----------
        source : SourceRef

        options : typing.Optional[CsvOptions]

        signal : typing.Optional[SignalSpec]

        split : typing.Optional[DatasetImportDefaults]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CsvInspection
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SourceRef

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_csv_preview(
                source=SourceRef(
                    path="path",
                    root_id="root_id",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_csv_preview(
            source=source, options=options, signal=signal, split=split, request_options=request_options
        )
        return _response.data

    async def dataset_import(
        self,
        *,
        source: SourceRef,
        dataset_id: typing.Optional[str] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        guard_samples: typing.Optional[int] = OMIT,
        mapping: typing.Optional[typing.Dict[str, str]] = OMIT,
        notes: typing.Optional[str] = OMIT,
        origin: typing.Optional[DatasetOrigin] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetManifest:
        """
        Parameters
        ----------
        source : SourceRef

        dataset_id : typing.Optional[str]

        display_name : typing.Optional[str]

        guard_samples : typing.Optional[int]

        mapping : typing.Optional[typing.Dict[str, str]]

        notes : typing.Optional[str]

        origin : typing.Optional[DatasetOrigin]

        signal : typing.Optional[SignalSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetManifest
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SourceRef

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_import(
                source=SourceRef(
                    path="path",
                    root_id="root_id",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_import(
            source=source,
            dataset_id=dataset_id,
            display_name=display_name,
            guard_samples=guard_samples,
            mapping=mapping,
            notes=notes,
            origin=origin,
            signal=signal,
            request_options=request_options,
        )
        return _response.data

    async def dataset_import_builtin(
        self,
        *,
        name: str,
        dataset_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetManifest:
        """
        Parameters
        ----------
        name : str

        dataset_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetManifest
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_import_builtin(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_import_builtin(
            name=name, dataset_id=dataset_id, request_options=request_options
        )
        return _response.data

    async def dataset_import_defaults(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetImportDefaults:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetImportDefaults
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_import_defaults()


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_import_defaults(request_options=request_options)
        return _response.data

    async def import_roots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ImportRootInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ImportRootInfo]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.import_roots()


        asyncio.run(main())
        """
        _response = await self._raw_client.import_roots(request_options=request_options)
        return _response.data

    async def import_root_files(
        self,
        root_id: str,
        *,
        path: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[FileEntryInfo]:
        """
        Parameters
        ----------
        root_id : str

        path : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FileEntryInfo]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.import_root_files(
                root_id="root_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.import_root_files(root_id, path=path, request_options=request_options)
        return _response.data

    async def dataset_inspect(
        self, *, path: str, root_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> SourceInfoOut:
        """
        Parameters
        ----------
        path : str

        root_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SourceInfoOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_inspect(
                path="path",
                root_id="root_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_inspect(path=path, root_id=root_id, request_options=request_options)
        return _response.data

    async def dataset_upload(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> UploadResult:
        """
        Validate the entire CSV in quarantine before publishing an import reference.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadResult
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_upload()


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_upload(file=file, request_options=request_options)
        return _response.data

    async def dataset_get(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatasetManifest:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetManifest
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_get(
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_get(dataset_id, request_options=request_options)
        return _response.data

    async def dataset_analysis(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetAnalysis:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetAnalysis
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_analysis(
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_analysis(
            dataset_id, version=version, request_options=request_options
        )
        return _response.data

    async def dataset_diagnostics_latest(
        self, dataset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[DiagnosticReport]:
        """
        Parameters
        ----------
        dataset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[DiagnosticReport]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_diagnostics_latest(
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_diagnostics_latest(dataset_id, request_options=request_options)
        return _response.data

    async def dataset_diagnostics_run(
        self,
        dataset_id: str,
        *,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DiagnosticReport:
        """
        Parameters
        ----------
        dataset_id : str

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiagnosticReport
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_diagnostics_run(
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_diagnostics_run(
            dataset_id, version=version, request_options=request_options
        )
        return _response.data

    async def dataset_update(
        self,
        dataset_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        origin: typing.Optional[DatasetOrigin] = OMIT,
        signal: typing.Optional[SignalSpec] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetManifest:
        """
        Parameters
        ----------
        dataset_id : str

        display_name : typing.Optional[str]

        notes : typing.Optional[str]

        origin : typing.Optional[DatasetOrigin]

        signal : typing.Optional[SignalSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetManifest
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_update(
                dataset_id="dataset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_update(
            dataset_id,
            display_name=display_name,
            notes=notes,
            origin=origin,
            signal=signal,
            request_options=request_options,
        )
        return _response.data

    async def dataset_preprocess(
        self,
        dataset_id: str,
        *,
        params: PreprocessingParams,
        base_version: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DatasetVersion:
        """
        Parameters
        ----------
        dataset_id : str

        params : PreprocessingParams

        base_version : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatasetVersion
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PreprocessingParams

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_preprocess(
                dataset_id="dataset_id",
                params=PreprocessingParams(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_preprocess(
            dataset_id, params=params, base_version=base_version, version=version, request_options=request_options
        )
        return _response.data

    async def dataset_preprocess_preview(
        self,
        dataset_id: str,
        *,
        params: PreprocessingParams,
        base_version: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PreprocessPreview:
        """
        Parameters
        ----------
        dataset_id : str

        params : PreprocessingParams

        base_version : typing.Optional[str]

        version : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreprocessPreview
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PreprocessingParams

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.datasets.dataset_preprocess_preview(
                dataset_id="dataset_id",
                params=PreprocessingParams(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dataset_preprocess_preview(
            dataset_id, params=params, base_version=base_version, version=version, request_options=request_options
        )
        return _response.data
