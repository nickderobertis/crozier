

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.training_environment import TrainingEnvironment
from ..types.training_job_response import TrainingJobResponse
from ..types.training_report_response import TrainingReportResponse
from .raw_client import AsyncRawTrainingClient, RawTrainingClient


OMIT = typing.cast(typing.Any, ...)


class TrainingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTrainingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTrainingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTrainingClient
        """
        return self._raw_client

    def deploy_trained_model(
        self,
        *,
        age_group_max: float,
        age_group_min: float,
        model_parameters_path: str,
        replace_existing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Deploy trained model parameters to production system.

        This endpoint loads trained model parameters and creates a new
        age group model for production use.

        Parameters
        ----------
        age_group_max : float

        age_group_min : float

        model_parameters_path : str
            Path to trained model parameters

        replace_existing : typing.Optional[bool]
            Whether to replace existing model for age group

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
        client.training.deploy_trained_model(
            age_group_max=1.1,
            age_group_min=1.1,
            model_parameters_path="model_parameters_path",
        )
        """
        _response = self._raw_client.deploy_trained_model(
            age_group_max=age_group_max,
            age_group_min=age_group_min,
            model_parameters_path=model_parameters_path,
            replace_existing=replace_existing,
            request_options=request_options,
        )
        return _response.data

    def get_training_environments_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get status of available training environments.

        This endpoint returns information about local and SageMaker
        training environments, including availability and configuration.

        Parameters
        ----------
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
        client.training.get_training_environments_status()
        """
        _response = self._raw_client.get_training_environments_status(request_options=request_options)
        return _response.data

    def list_training_jobs(
        self,
        *,
        environment: typing.Optional[TrainingEnvironment] = None,
        status: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[TrainingJobResponse]:
        """
        List training jobs with optional filtering.

        This endpoint returns a list of training jobs, optionally filtered
        by environment (local/sagemaker) and status.

        Parameters
        ----------
        environment : typing.Optional[TrainingEnvironment]

        status : typing.Optional[str]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TrainingJobResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.training.list_training_jobs()
        """
        _response = self._raw_client.list_training_jobs(
            environment=environment, status=status, limit=limit, request_options=request_options
        )
        return _response.data

    def submit_training_job(
        self,
        *,
        dataset_folder: str,
        environment: TrainingEnvironment,
        job_name: str,
        metadata_file: str,
        batch_size: typing.Optional[int] = OMIT,
        epochs: typing.Optional[int] = OMIT,
        instance_count: typing.Optional[int] = OMIT,
        instance_type: typing.Optional[str] = OMIT,
        learning_rate: typing.Optional[float] = OMIT,
        test_split: typing.Optional[float] = OMIT,
        train_split: typing.Optional[float] = OMIT,
        validation_split: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TrainingJobResponse:
        """
        Submit a new training job to either local or SageMaker environment.

        This endpoint creates and submits a training job based on the specified
        environment. For SageMaker jobs, it handles container building, data upload,
        and job submission. For local jobs, it starts training immediately.

        Parameters
        ----------
        dataset_folder : str
            Path to folder containing drawings

        environment : TrainingEnvironment

        job_name : str
            Unique name for the training job

        metadata_file : str
            Path to metadata CSV/JSON file

        batch_size : typing.Optional[int]

        epochs : typing.Optional[int]

        instance_count : typing.Optional[int]

        instance_type : typing.Optional[str]
            SageMaker instance type

        learning_rate : typing.Optional[float]

        test_split : typing.Optional[float]

        train_split : typing.Optional[float]

        validation_split : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrainingJobResponse
            Successful Response

        Examples
        --------
        from fern import FernApi, TrainingEnvironment

        client = FernApi()
        client.training.submit_training_job(
            dataset_folder="dataset_folder",
            environment=TrainingEnvironment.LOCAL,
            job_name="job_name",
            metadata_file="metadata_file",
        )
        """
        _response = self._raw_client.submit_training_job(
            dataset_folder=dataset_folder,
            environment=environment,
            job_name=job_name,
            metadata_file=metadata_file,
            batch_size=batch_size,
            epochs=epochs,
            instance_count=instance_count,
            instance_type=instance_type,
            learning_rate=learning_rate,
            test_split=test_split,
            train_split=train_split,
            validation_split=validation_split,
            request_options=request_options,
        )
        return _response.data

    def get_training_job_status(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Get detailed status of a specific training job.

        This endpoint returns comprehensive information about a training job,
        including progress, metrics, and environment-specific details.

        Parameters
        ----------
        job_id : int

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
        client.training.get_training_job_status(
            job_id=1,
        )
        """
        _response = self._raw_client.get_training_job_status(job_id, request_options=request_options)
        return _response.data

    def cancel_training_job(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Cancel a running training job.

        This endpoint attempts to cancel a training job. For local jobs,
        it stops the training process. For SageMaker jobs, it stops the
        SageMaker training job.

        Parameters
        ----------
        job_id : int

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
        client.training.cancel_training_job(
            job_id=1,
        )
        """
        _response = self._raw_client.cancel_training_job(job_id, request_options=request_options)
        return _response.data

    def get_training_reports(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TrainingReportResponse]:
        """
        Get training reports for a specific job.

        This endpoint returns all training reports associated with a job,
        including metrics, model paths, and performance summaries.

        Parameters
        ----------
        job_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TrainingReportResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.training.get_training_reports(
            job_id=1,
        )
        """
        _response = self._raw_client.get_training_reports(job_id, request_options=request_options)
        return _response.data

    def deploy_exported_model(
        self,
        *,
        model_export_path: str,
        age_group_min: float,
        age_group_max: float,
        replace_existing: typing.Optional[bool] = None,
        validate_before_deployment: typing.Optional[bool] = None,
        backup_existing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Deploy exported model to production environment.

        This endpoint deploys an exported model to the production system,
        making it available for anomaly detection in the specified age group.

        Parameters
        ----------
        model_export_path : str

        age_group_min : float

        age_group_max : float

        replace_existing : typing.Optional[bool]

        validate_before_deployment : typing.Optional[bool]

        backup_existing : typing.Optional[bool]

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
        client.training.deploy_exported_model(
            model_export_path="model_export_path",
            age_group_min=1.1,
            age_group_max=1.1,
        )
        """
        _response = self._raw_client.deploy_exported_model(
            model_export_path=model_export_path,
            age_group_min=age_group_min,
            age_group_max=age_group_max,
            replace_existing=replace_existing,
            validate_before_deployment=validate_before_deployment,
            backup_existing=backup_existing,
            request_options=request_options,
        )
        return _response.data

    def list_deployed_models(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        List all deployed models in production.

        This endpoint returns information about all models currently
        deployed and active in the production system.

        Parameters
        ----------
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
        client.training.list_deployed_models()
        """
        _response = self._raw_client.list_deployed_models(request_options=request_options)
        return _response.data

    def export_model_from_training_job(
        self,
        *,
        training_job_id: int,
        age_group_min: float,
        age_group_max: float,
        export_format: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export trained model from training job in production-compatible format.

        This endpoint exports a trained model from a completed training job,
        creating a production-ready model file with metadata and validation.

        Parameters
        ----------
        training_job_id : int

        age_group_min : float

        age_group_max : float

        export_format : typing.Optional[str]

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
        client.training.export_model_from_training_job(
            training_job_id=1,
            age_group_min=1.1,
            age_group_max=1.1,
        )
        """
        _response = self._raw_client.export_model_from_training_job(
            training_job_id=training_job_id,
            age_group_min=age_group_min,
            age_group_max=age_group_max,
            export_format=export_format,
            request_options=request_options,
        )
        return _response.data

    def list_exported_models(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        List all exported models with their metadata.

        This endpoint returns a list of all models that have been exported,
        including their metadata, export timestamps, and file information.

        Parameters
        ----------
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
        client.training.list_exported_models()
        """
        _response = self._raw_client.list_exported_models(request_options=request_options)
        return _response.data

    def validate_exported_model(
        self, *, model_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Validate exported model for compatibility and integrity.

        This endpoint performs comprehensive validation of an exported model,
        checking file integrity, compatibility, and performance metrics.

        Parameters
        ----------
        model_id : str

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
        client.training.validate_exported_model(
            model_id="model_id",
        )
        """
        _response = self._raw_client.validate_exported_model(model_id=model_id, request_options=request_options)
        return _response.data

    def undeploy_model(self, model_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Undeploy (deactivate) a deployed model.

        This endpoint deactivates a deployed model, removing it from
        active use in the production system.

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
        client.training.undeploy_model(
            model_id=1,
        )
        """
        _response = self._raw_client.undeploy_model(model_id, request_options=request_options)
        return _response.data

    def setup_sagemaker_environment(
        self,
        *,
        s3bucket: str,
        ecr_repository: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Setup SageMaker training environment.

        This endpoint helps set up the necessary AWS resources for
        SageMaker training, including IAM roles and container repositories.

        Parameters
        ----------
        s3bucket : str

        ecr_repository : typing.Optional[str]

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
        client.training.setup_sagemaker_environment(
            s3bucket="s3_bucket",
        )
        """
        _response = self._raw_client.setup_sagemaker_environment(
            s3bucket=s3bucket, ecr_repository=ecr_repository, request_options=request_options
        )
        return _response.data


class AsyncTrainingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTrainingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTrainingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTrainingClient
        """
        return self._raw_client

    async def deploy_trained_model(
        self,
        *,
        age_group_max: float,
        age_group_min: float,
        model_parameters_path: str,
        replace_existing: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Deploy trained model parameters to production system.

        This endpoint loads trained model parameters and creates a new
        age group model for production use.

        Parameters
        ----------
        age_group_max : float

        age_group_min : float

        model_parameters_path : str
            Path to trained model parameters

        replace_existing : typing.Optional[bool]
            Whether to replace existing model for age group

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
            await client.training.deploy_trained_model(
                age_group_max=1.1,
                age_group_min=1.1,
                model_parameters_path="model_parameters_path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deploy_trained_model(
            age_group_max=age_group_max,
            age_group_min=age_group_min,
            model_parameters_path=model_parameters_path,
            replace_existing=replace_existing,
            request_options=request_options,
        )
        return _response.data

    async def get_training_environments_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get status of available training environments.

        This endpoint returns information about local and SageMaker
        training environments, including availability and configuration.

        Parameters
        ----------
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
            await client.training.get_training_environments_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_training_environments_status(request_options=request_options)
        return _response.data

    async def list_training_jobs(
        self,
        *,
        environment: typing.Optional[TrainingEnvironment] = None,
        status: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[TrainingJobResponse]:
        """
        List training jobs with optional filtering.

        This endpoint returns a list of training jobs, optionally filtered
        by environment (local/sagemaker) and status.

        Parameters
        ----------
        environment : typing.Optional[TrainingEnvironment]

        status : typing.Optional[str]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TrainingJobResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.training.list_training_jobs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_training_jobs(
            environment=environment, status=status, limit=limit, request_options=request_options
        )
        return _response.data

    async def submit_training_job(
        self,
        *,
        dataset_folder: str,
        environment: TrainingEnvironment,
        job_name: str,
        metadata_file: str,
        batch_size: typing.Optional[int] = OMIT,
        epochs: typing.Optional[int] = OMIT,
        instance_count: typing.Optional[int] = OMIT,
        instance_type: typing.Optional[str] = OMIT,
        learning_rate: typing.Optional[float] = OMIT,
        test_split: typing.Optional[float] = OMIT,
        train_split: typing.Optional[float] = OMIT,
        validation_split: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TrainingJobResponse:
        """
        Submit a new training job to either local or SageMaker environment.

        This endpoint creates and submits a training job based on the specified
        environment. For SageMaker jobs, it handles container building, data upload,
        and job submission. For local jobs, it starts training immediately.

        Parameters
        ----------
        dataset_folder : str
            Path to folder containing drawings

        environment : TrainingEnvironment

        job_name : str
            Unique name for the training job

        metadata_file : str
            Path to metadata CSV/JSON file

        batch_size : typing.Optional[int]

        epochs : typing.Optional[int]

        instance_count : typing.Optional[int]

        instance_type : typing.Optional[str]
            SageMaker instance type

        learning_rate : typing.Optional[float]

        test_split : typing.Optional[float]

        train_split : typing.Optional[float]

        validation_split : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrainingJobResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TrainingEnvironment

        client = AsyncFernApi()


        async def main() -> None:
            await client.training.submit_training_job(
                dataset_folder="dataset_folder",
                environment=TrainingEnvironment.LOCAL,
                job_name="job_name",
                metadata_file="metadata_file",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_training_job(
            dataset_folder=dataset_folder,
            environment=environment,
            job_name=job_name,
            metadata_file=metadata_file,
            batch_size=batch_size,
            epochs=epochs,
            instance_count=instance_count,
            instance_type=instance_type,
            learning_rate=learning_rate,
            test_split=test_split,
            train_split=train_split,
            validation_split=validation_split,
            request_options=request_options,
        )
        return _response.data

    async def get_training_job_status(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Get detailed status of a specific training job.

        This endpoint returns comprehensive information about a training job,
        including progress, metrics, and environment-specific details.

        Parameters
        ----------
        job_id : int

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
            await client.training.get_training_job_status(
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_training_job_status(job_id, request_options=request_options)
        return _response.data

    async def cancel_training_job(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Cancel a running training job.

        This endpoint attempts to cancel a training job. For local jobs,
        it stops the training process. For SageMaker jobs, it stops the
        SageMaker training job.

        Parameters
        ----------
        job_id : int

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
            await client.training.cancel_training_job(
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_training_job(job_id, request_options=request_options)
        return _response.data

    async def get_training_reports(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TrainingReportResponse]:
        """
        Get training reports for a specific job.

        This endpoint returns all training reports associated with a job,
        including metrics, model paths, and performance summaries.

        Parameters
        ----------
        job_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TrainingReportResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.training.get_training_reports(
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_training_reports(job_id, request_options=request_options)
        return _response.data

    async def deploy_exported_model(
        self,
        *,
        model_export_path: str,
        age_group_min: float,
        age_group_max: float,
        replace_existing: typing.Optional[bool] = None,
        validate_before_deployment: typing.Optional[bool] = None,
        backup_existing: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Deploy exported model to production environment.

        This endpoint deploys an exported model to the production system,
        making it available for anomaly detection in the specified age group.

        Parameters
        ----------
        model_export_path : str

        age_group_min : float

        age_group_max : float

        replace_existing : typing.Optional[bool]

        validate_before_deployment : typing.Optional[bool]

        backup_existing : typing.Optional[bool]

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
            await client.training.deploy_exported_model(
                model_export_path="model_export_path",
                age_group_min=1.1,
                age_group_max=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deploy_exported_model(
            model_export_path=model_export_path,
            age_group_min=age_group_min,
            age_group_max=age_group_max,
            replace_existing=replace_existing,
            validate_before_deployment=validate_before_deployment,
            backup_existing=backup_existing,
            request_options=request_options,
        )
        return _response.data

    async def list_deployed_models(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        List all deployed models in production.

        This endpoint returns information about all models currently
        deployed and active in the production system.

        Parameters
        ----------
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
            await client.training.list_deployed_models()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_deployed_models(request_options=request_options)
        return _response.data

    async def export_model_from_training_job(
        self,
        *,
        training_job_id: int,
        age_group_min: float,
        age_group_max: float,
        export_format: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export trained model from training job in production-compatible format.

        This endpoint exports a trained model from a completed training job,
        creating a production-ready model file with metadata and validation.

        Parameters
        ----------
        training_job_id : int

        age_group_min : float

        age_group_max : float

        export_format : typing.Optional[str]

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
            await client.training.export_model_from_training_job(
                training_job_id=1,
                age_group_min=1.1,
                age_group_max=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export_model_from_training_job(
            training_job_id=training_job_id,
            age_group_min=age_group_min,
            age_group_max=age_group_max,
            export_format=export_format,
            request_options=request_options,
        )
        return _response.data

    async def list_exported_models(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        List all exported models with their metadata.

        This endpoint returns a list of all models that have been exported,
        including their metadata, export timestamps, and file information.

        Parameters
        ----------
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
            await client.training.list_exported_models()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_exported_models(request_options=request_options)
        return _response.data

    async def validate_exported_model(
        self, *, model_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Validate exported model for compatibility and integrity.

        This endpoint performs comprehensive validation of an exported model,
        checking file integrity, compatibility, and performance metrics.

        Parameters
        ----------
        model_id : str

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
            await client.training.validate_exported_model(
                model_id="model_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_exported_model(model_id=model_id, request_options=request_options)
        return _response.data

    async def undeploy_model(
        self, model_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Undeploy (deactivate) a deployed model.

        This endpoint deactivates a deployed model, removing it from
        active use in the production system.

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
            await client.training.undeploy_model(
                model_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.undeploy_model(model_id, request_options=request_options)
        return _response.data

    async def setup_sagemaker_environment(
        self,
        *,
        s3bucket: str,
        ecr_repository: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Setup SageMaker training environment.

        This endpoint helps set up the necessary AWS resources for
        SageMaker training, including IAM roles and container repositories.

        Parameters
        ----------
        s3bucket : str

        ecr_repository : typing.Optional[str]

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
            await client.training.setup_sagemaker_environment(
                s3bucket="s3_bucket",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.setup_sagemaker_environment(
            s3bucket=s3bucket, ecr_repository=ecr_repository, request_options=request_options
        )
        return _response.data
