

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.analysis_method import AnalysisMethod
from ..types.model_list_response import ModelListResponse
from ..types.model_status_response import ModelStatusResponse
from ..types.vision_model import VisionModel
from .raw_client import AsyncRawModelsClient, RawModelsClient


OMIT = typing.cast(typing.Any, ...)


class ModelsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawModelsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawModelsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawModelsClient
        """
        return self._raw_client

    def list_age_group_models(
        self, *, active_only: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelListResponse:
        """
        List available age group models.

        This endpoint returns all age group models with their status,
        sample counts, and threshold information.

        Parameters
        ----------
        active_only : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelListResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.models.list_age_group_models()
        """
        _response = self._raw_client.list_age_group_models(active_only=active_only, request_options=request_options)
        return _response.data

    def auto_create_age_groups(
        self, *, force_recreate: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Automatically create age group models based on data distribution.

        This endpoint analyzes the available drawing data and creates
        appropriate age group models with sufficient sample sizes.

        Parameters
        ----------
        force_recreate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.models.auto_create_age_groups()
        """
        _response = self._raw_client.auto_create_age_groups(
            force_recreate=force_recreate, request_options=request_options
        )
        return _response.data

    def get_creation_status(
        self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get model creation job status.

        Parameters
        ----------
        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.models.get_creation_status(
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_creation_status(job_id, request_options=request_options)
        return _response.data

    def analyze_specific_age_group(
        self, age_min: float, age_max: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Analyze data sufficiency for a specific age group.

        This endpoint provides detailed analysis of data availability,
        quality, and distribution for a single age group.

        Parameters
        ----------
        age_min : float

        age_max : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.models.analyze_specific_age_group(
            age_min=1.1,
            age_max=1.1,
        )
        """
        _response = self._raw_client.analyze_specific_age_group(age_min, age_max, request_options=request_options)
        return _response.data

    def analyze_data_sufficiency(
        self, *, age_groups: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Analyze data sufficiency for age groups.

        This endpoint analyzes the available data for specified age groups
        and provides warnings about insufficient data, unbalanced distributions,
        and other data quality issues.

        Args:
            age_groups: Comma-separated list of age ranges (e.g., "3-4,4-5,5-6")
                       If not provided, analyzes all existing age group models

        Parameters
        ----------
        age_groups : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.models.analyze_data_sufficiency()
        """
        _response = self._raw_client.analyze_data_sufficiency(age_groups=age_groups, request_options=request_options)
        return _response.data

    def merge_age_groups(
        self,
        *,
        merged_group: typing.Sequence[float],
        original_groups: typing.Sequence[typing.Sequence[float]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Merge age groups to improve data sufficiency.

        This endpoint deactivates the original age group models and creates
        a new merged age group model with combined data.

        Parameters
        ----------
        merged_group : typing.Sequence[float]

        original_groups : typing.Sequence[typing.Sequence[float]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.models.merge_age_groups(
            merged_group=[1.1],
            original_groups=[[1.1]],
        )
        """
        _response = self._raw_client.merge_age_groups(
            merged_group=merged_group, original_groups=original_groups, request_options=request_options
        )
        return _response.data

    def get_data_warnings(
        self, *, severity: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get data sufficiency warnings for all age groups.

        This endpoint returns warnings about data quality issues,
        optionally filtered by severity level.

        Parameters
        ----------
        severity : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.models.get_data_warnings()
        """
        _response = self._raw_client.get_data_warnings(severity=severity, request_options=request_options)
        return _response.data

    def get_model_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> ModelStatusResponse:
        """
        Get model training and system status.

        This endpoint provides an overview of the model management system,
        including counts of models in different states and overall system health.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.models.get_model_status()
        """
        _response = self._raw_client.get_model_status(request_options=request_options)
        return _response.data

    def train_age_group_model(
        self,
        *,
        age_max: float,
        age_min: float,
        min_samples: typing.Optional[int] = OMIT,
        model_type: typing.Optional[AnalysisMethod] = OMIT,
        vision_model: typing.Optional[VisionModel] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Train new age group model.

        This endpoint starts training a new autoencoder model for the specified
        age range. Training is performed in the background and progress can be
        tracked using the returned job ID.

        Parameters
        ----------
        age_max : float

        age_min : float

        min_samples : typing.Optional[int]
            Minimum samples required for training

        model_type : typing.Optional[AnalysisMethod]

        vision_model : typing.Optional[VisionModel]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.models.train_age_group_model(
            age_max=1.1,
            age_min=1.1,
        )
        """
        _response = self._raw_client.train_age_group_model(
            age_max=age_max,
            age_min=age_min,
            min_samples=min_samples,
            model_type=model_type,
            vision_model=vision_model,
            request_options=request_options,
        )
        return _response.data

    def get_training_status(
        self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get training job status.

        Parameters
        ----------
        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.models.get_training_status(
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_training_status(job_id, request_options=request_options)
        return _response.data

    def delete_model(self, model_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Delete (deactivate) an age group model.

        This endpoint deactivates a model rather than permanently deleting it
        to preserve analysis history.

        Parameters
        ----------
        model_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.models.delete_model(
            model_id=1,
        )
        """
        _response = self._raw_client.delete_model(model_id, request_options=request_options)
        return _response.data

    def update_model_threshold(
        self,
        model_id: int,
        *,
        threshold: float,
        percentile: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Update model threshold.

        This endpoint allows updating the anomaly detection threshold
        for a specific age group model. The threshold can be set directly
        or calculated from a percentile of validation data.

        Parameters
        ----------
        model_id : int

        threshold : float
            New threshold value

        percentile : typing.Optional[float]
            Percentile for automatic threshold calculation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.models.update_model_threshold(
            model_id=1,
            threshold=1.1,
        )
        """
        _response = self._raw_client.update_model_threshold(
            model_id, threshold=threshold, percentile=percentile, request_options=request_options
        )
        return _response.data


class AsyncModelsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawModelsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawModelsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawModelsClient
        """
        return self._raw_client

    async def list_age_group_models(
        self, *, active_only: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ModelListResponse:
        """
        List available age group models.

        This endpoint returns all age group models with their status,
        sample counts, and threshold information.

        Parameters
        ----------
        active_only : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.models.list_age_group_models()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_age_group_models(
            active_only=active_only, request_options=request_options
        )
        return _response.data

    async def auto_create_age_groups(
        self, *, force_recreate: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Automatically create age group models based on data distribution.

        This endpoint analyzes the available drawing data and creates
        appropriate age group models with sufficient sample sizes.

        Parameters
        ----------
        force_recreate : typing.Optional[bool]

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.models.auto_create_age_groups()


        asyncio.run(main())
        """
        _response = await self._raw_client.auto_create_age_groups(
            force_recreate=force_recreate, request_options=request_options
        )
        return _response.data

    async def get_creation_status(
        self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get model creation job status.

        Parameters
        ----------
        job_id : str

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.models.get_creation_status(
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_creation_status(job_id, request_options=request_options)
        return _response.data

    async def analyze_specific_age_group(
        self, age_min: float, age_max: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Analyze data sufficiency for a specific age group.

        This endpoint provides detailed analysis of data availability,
        quality, and distribution for a single age group.

        Parameters
        ----------
        age_min : float

        age_max : float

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.models.analyze_specific_age_group(
                age_min=1.1,
                age_max=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_specific_age_group(age_min, age_max, request_options=request_options)
        return _response.data

    async def analyze_data_sufficiency(
        self, *, age_groups: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Analyze data sufficiency for age groups.

        This endpoint analyzes the available data for specified age groups
        and provides warnings about insufficient data, unbalanced distributions,
        and other data quality issues.

        Args:
            age_groups: Comma-separated list of age ranges (e.g., "3-4,4-5,5-6")
                       If not provided, analyzes all existing age group models

        Parameters
        ----------
        age_groups : typing.Optional[str]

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.models.analyze_data_sufficiency()


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_data_sufficiency(
            age_groups=age_groups, request_options=request_options
        )
        return _response.data

    async def merge_age_groups(
        self,
        *,
        merged_group: typing.Sequence[float],
        original_groups: typing.Sequence[typing.Sequence[float]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Merge age groups to improve data sufficiency.

        This endpoint deactivates the original age group models and creates
        a new merged age group model with combined data.

        Parameters
        ----------
        merged_group : typing.Sequence[float]

        original_groups : typing.Sequence[typing.Sequence[float]]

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.models.merge_age_groups(
                merged_group=[1.1],
                original_groups=[[1.1]],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.merge_age_groups(
            merged_group=merged_group, original_groups=original_groups, request_options=request_options
        )
        return _response.data

    async def get_data_warnings(
        self, *, severity: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get data sufficiency warnings for all age groups.

        This endpoint returns warnings about data quality issues,
        optionally filtered by severity level.

        Parameters
        ----------
        severity : typing.Optional[str]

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.models.get_data_warnings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_data_warnings(severity=severity, request_options=request_options)
        return _response.data

    async def get_model_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> ModelStatusResponse:
        """
        Get model training and system status.

        This endpoint provides an overview of the model management system,
        including counts of models in different states and overall system health.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.models.get_model_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_model_status(request_options=request_options)
        return _response.data

    async def train_age_group_model(
        self,
        *,
        age_max: float,
        age_min: float,
        min_samples: typing.Optional[int] = OMIT,
        model_type: typing.Optional[AnalysisMethod] = OMIT,
        vision_model: typing.Optional[VisionModel] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Train new age group model.

        This endpoint starts training a new autoencoder model for the specified
        age range. Training is performed in the background and progress can be
        tracked using the returned job ID.

        Parameters
        ----------
        age_max : float

        age_min : float

        min_samples : typing.Optional[int]
            Minimum samples required for training

        model_type : typing.Optional[AnalysisMethod]

        vision_model : typing.Optional[VisionModel]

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.models.train_age_group_model(
                age_max=1.1,
                age_min=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.train_age_group_model(
            age_max=age_max,
            age_min=age_min,
            min_samples=min_samples,
            model_type=model_type,
            vision_model=vision_model,
            request_options=request_options,
        )
        return _response.data

    async def get_training_status(
        self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get training job status.

        Parameters
        ----------
        job_id : str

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.models.get_training_status(
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_training_status(job_id, request_options=request_options)
        return _response.data

    async def delete_model(
        self, model_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete (deactivate) an age group model.

        This endpoint deactivates a model rather than permanently deleting it
        to preserve analysis history.

        Parameters
        ----------
        model_id : int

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.models.delete_model(
                model_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_model(model_id, request_options=request_options)
        return _response.data

    async def update_model_threshold(
        self,
        model_id: int,
        *,
        threshold: float,
        percentile: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Update model threshold.

        This endpoint allows updating the anomaly detection threshold
        for a specific age group model. The threshold can be set directly
        or calculated from a percentile of validation data.

        Parameters
        ----------
        model_id : int

        threshold : float
            New threshold value

        percentile : typing.Optional[float]
            Percentile for automatic threshold calculation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.models.update_model_threshold(
                model_id=1,
                threshold=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_model_threshold(
            model_id, threshold=threshold, percentile=percentile, request_options=request_options
        )
        return _response.data
