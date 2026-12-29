

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.validation_analyze_response import ValidationAnalyzeResponse
from ..types.validation_job_response import ValidationJobResponse
from ..types.validation_level import ValidationLevel
from ..types.validation_level_update_response import ValidationLevelUpdateResponse
from ..types.validation_response import ValidationResponse
from ..types.validation_results_response import ValidationResultsResponse
from ..types.validation_stats_response import ValidationStatsResponse
from .raw_client import AsyncRawValidationClient, RawValidationClient


OMIT = typing.cast(typing.Any, ...)


class ValidationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawValidationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawValidationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawValidationClient
        """
        return self._raw_client

    def analyze_single_image(
        self,
        *,
        image_id: int,
        validation_level: typing.Optional[ValidationLevel] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ValidationAnalyzeResponse:
        """
        Perform quality and content validation on a single image.

        Parameters
        ----------
        image_id : int
            ID of the image to validate

        validation_level : typing.Optional[ValidationLevel]
            Level of validation to perform

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidationAnalyzeResponse
            Image analyzed successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.validation.analyze_single_image(
            image_id=1,
        )
        """
        _response = self._raw_client.analyze_single_image(
            image_id=image_id, validation_level=validation_level, request_options=request_options
        )
        return _response.data

    def create_batch_validation(
        self,
        *,
        image_ids: typing.Sequence[int],
        validation_level: typing.Optional[ValidationLevel] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ValidationJobResponse:
        """
        Create a batch validation job for multiple images.

        Parameters
        ----------
        image_ids : typing.Sequence[int]
            List of image IDs to validate

        validation_level : typing.Optional[ValidationLevel]
            Level of validation to perform

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidationJobResponse
            Validation job created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.validation.create_batch_validation(
            image_ids=[1, 2, 3],
        )
        """
        _response = self._raw_client.create_batch_validation(
            image_ids=image_ids, validation_level=validation_level, request_options=request_options
        )
        return _response.data

    def validate_job_images(
        self,
        job_id: int,
        *,
        level: typing.Optional[ValidationLevel] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ValidationResponse:
        """
        Validate all images in a crawl job.

        Parameters
        ----------
        job_id : int

        level : typing.Optional[ValidationLevel]
            Validation level to use (fast/medium/slow maps to basic/standard/strict)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidationResponse
            Validation started successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.validation.validate_job_images(
            job_id=1,
        )
        """
        _response = self._raw_client.validate_job_images(job_id, level=level, request_options=request_options)
        return _response.data

    def get_validation_results(
        self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ValidationResultsResponse:
        """
        Retrieve results for a specific validation job.

        Parameters
        ----------
        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidationResultsResponse
            Successfully retrieved validation results

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.validation.get_validation_results(
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_validation_results(job_id, request_options=request_options)
        return _response.data

    def get_dataset_validation_stats(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ValidationStatsResponse:
        """
        Retrieve validation statistics for a dataset.

        Parameters
        ----------
        dataset_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidationStatsResponse
            Successfully retrieved validation statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.validation.get_dataset_validation_stats(
            dataset_id=1,
        )
        """
        _response = self._raw_client.get_dataset_validation_stats(dataset_id, request_options=request_options)
        return _response.data

    def update_validation_level(
        self,
        *,
        dataset_id: int,
        validation_level: ValidationLevel,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ValidationLevelUpdateResponse:
        """
        Update the default validation level for a dataset.

        Parameters
        ----------
        dataset_id : int
            Dataset ID

        validation_level : ValidationLevel
            New validation level

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidationLevelUpdateResponse
            Validation level updated successfully

        Examples
        --------
        from fern import FernApi, ValidationLevel

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.validation.update_validation_level(
            dataset_id=1,
            validation_level=ValidationLevel.BASIC,
        )
        """
        _response = self._raw_client.update_validation_level(
            dataset_id=dataset_id, validation_level=validation_level, request_options=request_options
        )
        return _response.data


class AsyncValidationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawValidationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawValidationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawValidationClient
        """
        return self._raw_client

    async def analyze_single_image(
        self,
        *,
        image_id: int,
        validation_level: typing.Optional[ValidationLevel] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ValidationAnalyzeResponse:
        """
        Perform quality and content validation on a single image.

        Parameters
        ----------
        image_id : int
            ID of the image to validate

        validation_level : typing.Optional[ValidationLevel]
            Level of validation to perform

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidationAnalyzeResponse
            Image analyzed successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.validation.analyze_single_image(
                image_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_single_image(
            image_id=image_id, validation_level=validation_level, request_options=request_options
        )
        return _response.data

    async def create_batch_validation(
        self,
        *,
        image_ids: typing.Sequence[int],
        validation_level: typing.Optional[ValidationLevel] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ValidationJobResponse:
        """
        Create a batch validation job for multiple images.

        Parameters
        ----------
        image_ids : typing.Sequence[int]
            List of image IDs to validate

        validation_level : typing.Optional[ValidationLevel]
            Level of validation to perform

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidationJobResponse
            Validation job created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.validation.create_batch_validation(
                image_ids=[1, 2, 3],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_batch_validation(
            image_ids=image_ids, validation_level=validation_level, request_options=request_options
        )
        return _response.data

    async def validate_job_images(
        self,
        job_id: int,
        *,
        level: typing.Optional[ValidationLevel] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ValidationResponse:
        """
        Validate all images in a crawl job.

        Parameters
        ----------
        job_id : int

        level : typing.Optional[ValidationLevel]
            Validation level to use (fast/medium/slow maps to basic/standard/strict)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidationResponse
            Validation started successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.validation.validate_job_images(
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_job_images(job_id, level=level, request_options=request_options)
        return _response.data

    async def get_validation_results(
        self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ValidationResultsResponse:
        """
        Retrieve results for a specific validation job.

        Parameters
        ----------
        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidationResultsResponse
            Successfully retrieved validation results

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.validation.get_validation_results(
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_validation_results(job_id, request_options=request_options)
        return _response.data

    async def get_dataset_validation_stats(
        self, dataset_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ValidationStatsResponse:
        """
        Retrieve validation statistics for a dataset.

        Parameters
        ----------
        dataset_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidationStatsResponse
            Successfully retrieved validation statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.validation.get_dataset_validation_stats(
                dataset_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dataset_validation_stats(dataset_id, request_options=request_options)
        return _response.data

    async def update_validation_level(
        self,
        *,
        dataset_id: int,
        validation_level: ValidationLevel,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ValidationLevelUpdateResponse:
        """
        Update the default validation level for a dataset.

        Parameters
        ----------
        dataset_id : int
            Dataset ID

        validation_level : ValidationLevel
            New validation level

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidationLevelUpdateResponse
            Validation level updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ValidationLevel

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.validation.update_validation_level(
                dataset_id=1,
                validation_level=ValidationLevel.BASIC,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_validation_level(
            dataset_id=dataset_id, validation_level=validation_level, request_options=request_options
        )
        return _response.data
