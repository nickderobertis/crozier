

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.paginated_response_preset_response import PaginatedResponsePresetResponse
from ..types.preset_default_response import PresetDefaultResponse
from ..types.preset_response import PresetResponse
from ..types.source_weights import SourceWeights
from .raw_client import AsyncRawPresetsClient, RawPresetsClient


OMIT = typing.cast(typing.Any, ...)


class PresetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPresetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPresetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPresetsClient
        """
        return self._raw_client

    def list_presets(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedResponsePresetResponse:
        """
        List classroom presets for the current user (paginated).

        Parameters
        ----------
        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResponsePresetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.presets.list_presets()
        """
        _response = self._raw_client.list_presets(page=page, limit=limit, request_options=request_options)
        return _response.data

    def create_preset(
        self,
        *,
        name: str,
        subject: str,
        year_level: str,
        country: str,
        is_default: typing.Optional[bool] = OMIT,
        curriculum_framework: typing.Optional[str] = OMIT,
        state_region: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        teaching_language: typing.Optional[str] = OMIT,
        class_size: typing.Optional[int] = OMIT,
        eal_d_students: typing.Optional[int] = OMIT,
        reading_support_students: typing.Optional[int] = OMIT,
        extension_students: typing.Optional[int] = OMIT,
        student_interests: typing.Optional[typing.Sequence[str]] = OMIT,
        language_backgrounds: typing.Optional[typing.Sequence[str]] = OMIT,
        average_reading_level: typing.Optional[str] = OMIT,
        source_weights: typing.Optional[SourceWeights] = OMIT,
        additional_notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresetResponse:
        """
        Create a new classroom preset.

        Parameters
        ----------
        name : str

        subject : str

        year_level : str

        country : str

        is_default : typing.Optional[bool]

        curriculum_framework : typing.Optional[str]

        state_region : typing.Optional[str]

        city : typing.Optional[str]

        teaching_language : typing.Optional[str]

        class_size : typing.Optional[int]

        eal_d_students : typing.Optional[int]

        reading_support_students : typing.Optional[int]

        extension_students : typing.Optional[int]

        student_interests : typing.Optional[typing.Sequence[str]]

        language_backgrounds : typing.Optional[typing.Sequence[str]]

        average_reading_level : typing.Optional[str]

        source_weights : typing.Optional[SourceWeights]

        additional_notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.presets.create_preset(
            name="name",
            subject="subject",
            year_level="year_level",
            country="country",
        )
        """
        _response = self._raw_client.create_preset(
            name=name,
            subject=subject,
            year_level=year_level,
            country=country,
            is_default=is_default,
            curriculum_framework=curriculum_framework,
            state_region=state_region,
            city=city,
            teaching_language=teaching_language,
            class_size=class_size,
            eal_d_students=eal_d_students,
            reading_support_students=reading_support_students,
            extension_students=extension_students,
            student_interests=student_interests,
            language_backgrounds=language_backgrounds,
            average_reading_level=average_reading_level,
            source_weights=source_weights,
            additional_notes=additional_notes,
            request_options=request_options,
        )
        return _response.data

    def get_preset(self, preset_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> PresetResponse:
        """
        Get a single classroom preset by id.

        Parameters
        ----------
        preset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.presets.get_preset(
            preset_id="preset_id",
        )
        """
        _response = self._raw_client.get_preset(preset_id, request_options=request_options)
        return _response.data

    def update_preset(
        self,
        preset_id: str,
        *,
        name: str,
        subject: str,
        year_level: str,
        country: str,
        is_default: typing.Optional[bool] = OMIT,
        curriculum_framework: typing.Optional[str] = OMIT,
        state_region: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        teaching_language: typing.Optional[str] = OMIT,
        class_size: typing.Optional[int] = OMIT,
        eal_d_students: typing.Optional[int] = OMIT,
        reading_support_students: typing.Optional[int] = OMIT,
        extension_students: typing.Optional[int] = OMIT,
        student_interests: typing.Optional[typing.Sequence[str]] = OMIT,
        language_backgrounds: typing.Optional[typing.Sequence[str]] = OMIT,
        average_reading_level: typing.Optional[str] = OMIT,
        source_weights: typing.Optional[SourceWeights] = OMIT,
        additional_notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresetResponse:
        """
        Full update of a classroom preset.

        Parameters
        ----------
        preset_id : str

        name : str

        subject : str

        year_level : str

        country : str

        is_default : typing.Optional[bool]

        curriculum_framework : typing.Optional[str]

        state_region : typing.Optional[str]

        city : typing.Optional[str]

        teaching_language : typing.Optional[str]

        class_size : typing.Optional[int]

        eal_d_students : typing.Optional[int]

        reading_support_students : typing.Optional[int]

        extension_students : typing.Optional[int]

        student_interests : typing.Optional[typing.Sequence[str]]

        language_backgrounds : typing.Optional[typing.Sequence[str]]

        average_reading_level : typing.Optional[str]

        source_weights : typing.Optional[SourceWeights]

        additional_notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.presets.update_preset(
            preset_id="preset_id",
            name="name",
            subject="subject",
            year_level="year_level",
            country="country",
        )
        """
        _response = self._raw_client.update_preset(
            preset_id,
            name=name,
            subject=subject,
            year_level=year_level,
            country=country,
            is_default=is_default,
            curriculum_framework=curriculum_framework,
            state_region=state_region,
            city=city,
            teaching_language=teaching_language,
            class_size=class_size,
            eal_d_students=eal_d_students,
            reading_support_students=reading_support_students,
            extension_students=extension_students,
            student_interests=student_interests,
            language_backgrounds=language_backgrounds,
            average_reading_level=average_reading_level,
            source_weights=source_weights,
            additional_notes=additional_notes,
            request_options=request_options,
        )
        return _response.data

    def delete_preset(self, preset_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a classroom preset. Returns 409 if it is the default.

        Parameters
        ----------
        preset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.presets.delete_preset(
            preset_id="preset_id",
        )
        """
        _response = self._raw_client.delete_preset(preset_id, request_options=request_options)
        return _response.data

    def set_default_preset(
        self, preset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PresetDefaultResponse:
        """
        Set a classroom preset as the default (atomic swap).

        Parameters
        ----------
        preset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresetDefaultResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.presets.set_default_preset(
            preset_id="preset_id",
        )
        """
        _response = self._raw_client.set_default_preset(preset_id, request_options=request_options)
        return _response.data


class AsyncPresetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPresetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPresetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPresetsClient
        """
        return self._raw_client

    async def list_presets(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedResponsePresetResponse:
        """
        List classroom presets for the current user (paginated).

        Parameters
        ----------
        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResponsePresetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.presets.list_presets()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_presets(page=page, limit=limit, request_options=request_options)
        return _response.data

    async def create_preset(
        self,
        *,
        name: str,
        subject: str,
        year_level: str,
        country: str,
        is_default: typing.Optional[bool] = OMIT,
        curriculum_framework: typing.Optional[str] = OMIT,
        state_region: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        teaching_language: typing.Optional[str] = OMIT,
        class_size: typing.Optional[int] = OMIT,
        eal_d_students: typing.Optional[int] = OMIT,
        reading_support_students: typing.Optional[int] = OMIT,
        extension_students: typing.Optional[int] = OMIT,
        student_interests: typing.Optional[typing.Sequence[str]] = OMIT,
        language_backgrounds: typing.Optional[typing.Sequence[str]] = OMIT,
        average_reading_level: typing.Optional[str] = OMIT,
        source_weights: typing.Optional[SourceWeights] = OMIT,
        additional_notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresetResponse:
        """
        Create a new classroom preset.

        Parameters
        ----------
        name : str

        subject : str

        year_level : str

        country : str

        is_default : typing.Optional[bool]

        curriculum_framework : typing.Optional[str]

        state_region : typing.Optional[str]

        city : typing.Optional[str]

        teaching_language : typing.Optional[str]

        class_size : typing.Optional[int]

        eal_d_students : typing.Optional[int]

        reading_support_students : typing.Optional[int]

        extension_students : typing.Optional[int]

        student_interests : typing.Optional[typing.Sequence[str]]

        language_backgrounds : typing.Optional[typing.Sequence[str]]

        average_reading_level : typing.Optional[str]

        source_weights : typing.Optional[SourceWeights]

        additional_notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.presets.create_preset(
                name="name",
                subject="subject",
                year_level="year_level",
                country="country",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_preset(
            name=name,
            subject=subject,
            year_level=year_level,
            country=country,
            is_default=is_default,
            curriculum_framework=curriculum_framework,
            state_region=state_region,
            city=city,
            teaching_language=teaching_language,
            class_size=class_size,
            eal_d_students=eal_d_students,
            reading_support_students=reading_support_students,
            extension_students=extension_students,
            student_interests=student_interests,
            language_backgrounds=language_backgrounds,
            average_reading_level=average_reading_level,
            source_weights=source_weights,
            additional_notes=additional_notes,
            request_options=request_options,
        )
        return _response.data

    async def get_preset(
        self, preset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PresetResponse:
        """
        Get a single classroom preset by id.

        Parameters
        ----------
        preset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.presets.get_preset(
                preset_id="preset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_preset(preset_id, request_options=request_options)
        return _response.data

    async def update_preset(
        self,
        preset_id: str,
        *,
        name: str,
        subject: str,
        year_level: str,
        country: str,
        is_default: typing.Optional[bool] = OMIT,
        curriculum_framework: typing.Optional[str] = OMIT,
        state_region: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        teaching_language: typing.Optional[str] = OMIT,
        class_size: typing.Optional[int] = OMIT,
        eal_d_students: typing.Optional[int] = OMIT,
        reading_support_students: typing.Optional[int] = OMIT,
        extension_students: typing.Optional[int] = OMIT,
        student_interests: typing.Optional[typing.Sequence[str]] = OMIT,
        language_backgrounds: typing.Optional[typing.Sequence[str]] = OMIT,
        average_reading_level: typing.Optional[str] = OMIT,
        source_weights: typing.Optional[SourceWeights] = OMIT,
        additional_notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresetResponse:
        """
        Full update of a classroom preset.

        Parameters
        ----------
        preset_id : str

        name : str

        subject : str

        year_level : str

        country : str

        is_default : typing.Optional[bool]

        curriculum_framework : typing.Optional[str]

        state_region : typing.Optional[str]

        city : typing.Optional[str]

        teaching_language : typing.Optional[str]

        class_size : typing.Optional[int]

        eal_d_students : typing.Optional[int]

        reading_support_students : typing.Optional[int]

        extension_students : typing.Optional[int]

        student_interests : typing.Optional[typing.Sequence[str]]

        language_backgrounds : typing.Optional[typing.Sequence[str]]

        average_reading_level : typing.Optional[str]

        source_weights : typing.Optional[SourceWeights]

        additional_notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.presets.update_preset(
                preset_id="preset_id",
                name="name",
                subject="subject",
                year_level="year_level",
                country="country",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_preset(
            preset_id,
            name=name,
            subject=subject,
            year_level=year_level,
            country=country,
            is_default=is_default,
            curriculum_framework=curriculum_framework,
            state_region=state_region,
            city=city,
            teaching_language=teaching_language,
            class_size=class_size,
            eal_d_students=eal_d_students,
            reading_support_students=reading_support_students,
            extension_students=extension_students,
            student_interests=student_interests,
            language_backgrounds=language_backgrounds,
            average_reading_level=average_reading_level,
            source_weights=source_weights,
            additional_notes=additional_notes,
            request_options=request_options,
        )
        return _response.data

    async def delete_preset(self, preset_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a classroom preset. Returns 409 if it is the default.

        Parameters
        ----------
        preset_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.presets.delete_preset(
                preset_id="preset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_preset(preset_id, request_options=request_options)
        return _response.data

    async def set_default_preset(
        self, preset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PresetDefaultResponse:
        """
        Set a classroom preset as the default (atomic swap).

        Parameters
        ----------
        preset_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresetDefaultResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.presets.set_default_preset(
                preset_id="preset_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_default_preset(preset_id, request_options=request_options)
        return _response.data
