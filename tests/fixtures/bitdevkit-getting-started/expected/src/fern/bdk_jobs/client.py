

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.job_batch_completion_policy import JobBatchCompletionPolicy
from ..types.job_batch_dispatch_item import JobBatchDispatchItem
from ..types.job_dispatch_options import JobDispatchOptions
from ..types.job_maintenance_report import JobMaintenanceReport
from ..types.job_occurrence_status import JobOccurrenceStatus
from ..types.job_scheduler_batch_model import JobSchedulerBatchModel
from ..types.job_scheduler_job_model import JobSchedulerJobModel
from ..types.job_scheduler_occurrence_model import JobSchedulerOccurrenceModel
from ..types.job_scheduler_recurring_trigger_model import JobSchedulerRecurringTriggerModel
from ..types.job_scheduler_trigger_model import JobSchedulerTriggerModel
from ..types.property_bag import PropertyBag
from ..types.result_of_job_batch_dispatch_result import ResultOfJobBatchDispatchResult
from ..types.result_of_job_bulk_operation_result import ResultOfJobBulkOperationResult
from ..types.result_of_job_dispatch_result import ResultOfJobDispatchResult
from ..types.result_of_job_scheduler_dashboard_navigation_model import ResultOfJobSchedulerDashboardNavigationModel
from ..types.result_of_job_scheduler_dashboard_overview_model import ResultOfJobSchedulerDashboardOverviewModel
from ..types.result_of_job_scheduler_dashboard_summary_model import ResultOfJobSchedulerDashboardSummaryModel
from ..types.result_of_job_scheduler_metrics_model import ResultOfJobSchedulerMetricsModel
from ..types.result_of_job_scheduler_timeline_model import ResultOfJobSchedulerTimelineModel
from ..types.result_paged_of_job_scheduler_batch_child_occurrence_model import (
    ResultPagedOfJobSchedulerBatchChildOccurrenceModel,
)
from ..types.result_paged_of_job_scheduler_batch_history_model import ResultPagedOfJobSchedulerBatchHistoryModel
from ..types.result_paged_of_job_scheduler_batch_model import ResultPagedOfJobSchedulerBatchModel
from ..types.result_paged_of_job_scheduler_dependency_model import ResultPagedOfJobSchedulerDependencyModel
from ..types.result_paged_of_job_scheduler_execution_history_model import ResultPagedOfJobSchedulerExecutionHistoryModel
from ..types.result_paged_of_job_scheduler_execution_model import ResultPagedOfJobSchedulerExecutionModel
from ..types.result_paged_of_job_scheduler_job_model import ResultPagedOfJobSchedulerJobModel
from ..types.result_paged_of_job_scheduler_lease_model import ResultPagedOfJobSchedulerLeaseModel
from ..types.result_paged_of_job_scheduler_occurrence_model import ResultPagedOfJobSchedulerOccurrenceModel
from ..types.result_paged_of_job_scheduler_recurring_trigger_model import ResultPagedOfJobSchedulerRecurringTriggerModel
from ..types.result_paged_of_job_scheduler_retry_model import ResultPagedOfJobSchedulerRetryModel
from ..types.result_paged_of_job_scheduler_server_model import ResultPagedOfJobSchedulerServerModel
from ..types.result_paged_of_job_scheduler_trigger_model import ResultPagedOfJobSchedulerTriggerModel
from .raw_client import AsyncRawBdkJobsClient, RawBdkJobsClient


OMIT = typing.cast(typing.Any, ...)


class BdkJobsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBdkJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBdkJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBdkJobsClient
        """
        return self._raw_client

    def getjob(self, job_name: str, *, request_options: typing.Optional[RequestOptions] = None) -> JobSchedulerJobModel:
        """
        Retrieves a single registered job definition with operational state.

        Parameters
        ----------
        job_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerJobModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getjob(
            job_name="jobName",
        )
        """
        _response = self._raw_client.getjob(job_name, request_options=request_options)
        return _response.data

    def gettrigger(
        self, job_name: str, trigger_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobSchedulerTriggerModel:
        """
        Retrieves a single registered trigger with operational state.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerTriggerModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.gettrigger(
            job_name="jobName",
            trigger_name="triggerName",
        )
        """
        _response = self._raw_client.gettrigger(job_name, trigger_name, request_options=request_options)
        return _response.data

    def dispatchjob(
        self,
        job_name: str,
        *,
        data: typing.Optional[typing.Any] = OMIT,
        options: typing.Optional[JobDispatchOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobDispatchResult:
        """
        Dispatches a registered job using its configured manual trigger.

        Parameters
        ----------
        job_name : str

        data : typing.Optional[typing.Any]

        options : typing.Optional[JobDispatchOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobDispatchResult
            Accepted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.dispatchjob(
            job_name="jobName",
        )
        """
        _response = self._raw_client.dispatchjob(job_name, data=data, options=options, request_options=request_options)
        return _response.data

    def enablejob(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Enables a registered job through durable runtime state.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.enablejob(
            job_name="jobName",
        )
        """
        _response = self._raw_client.enablejob(job_name, reason=reason, request_options=request_options)
        return _response.data

    def disablejob(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Disables a registered job through durable runtime state.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.disablejob(
            job_name="jobName",
        )
        """
        _response = self._raw_client.disablejob(job_name, reason=reason, request_options=request_options)
        return _response.data

    def pausejob(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Pauses a registered job without mutating its code-first definition.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.pausejob(
            job_name="jobName",
        )
        """
        _response = self._raw_client.pausejob(job_name, reason=reason, request_options=request_options)
        return _response.data

    def resumejob(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Resumes a previously paused job.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.resumejob(
            job_name="jobName",
        )
        """
        _response = self._raw_client.resumejob(job_name, reason=reason, request_options=request_options)
        return _response.data

    def pausetrigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Pauses a registered trigger without mutating its code-first definition.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.pausetrigger(
            job_name="jobName",
            trigger_name="triggerName",
        )
        """
        _response = self._raw_client.pausetrigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    def resumetrigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Resumes a previously paused trigger.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.resumetrigger(
            job_name="jobName",
            trigger_name="triggerName",
        )
        """
        _response = self._raw_client.resumetrigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    def enabletrigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Enables a registered trigger through durable runtime state.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.enabletrigger(
            job_name="jobName",
            trigger_name="triggerName",
        )
        """
        _response = self._raw_client.enabletrigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    def disabletrigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Disables a registered trigger through durable runtime state.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.disabletrigger(
            job_name="jobName",
            trigger_name="triggerName",
        )
        """
        _response = self._raw_client.disabletrigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    def get_occurrence_details(
        self, occurrence_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobSchedulerOccurrenceModel:
        """
        Retrieves one materialized occurrence by its internal occurrence identifier.

        Parameters
        ----------
        occurrence_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerOccurrenceModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.get_occurrence_details(
            occurrence_id="occurrenceId",
        )
        """
        _response = self._raw_client.get_occurrence_details(occurrence_id, request_options=request_options)
        return _response.data

    def get_occurrence_history(
        self, occurrence_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerExecutionHistoryModel:
        """
        Retrieves execution history for one occurrence.

        Parameters
        ----------
        occurrence_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerExecutionHistoryModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.get_occurrence_history(
            occurrence_id="occurrenceId",
        )
        """
        _response = self._raw_client.get_occurrence_history(occurrence_id, request_options=request_options)
        return _response.data

    def pauseoccurrence(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Pauses an eligible occurrence before a new attempt starts.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.pauseoccurrence(
            occurrence_id="occurrenceId",
        )
        """
        _response = self._raw_client.pauseoccurrence(occurrence_id, reason=reason, request_options=request_options)
        return _response.data

    def resumeoccurrence(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Resumes a previously paused occurrence.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.resumeoccurrence(
            occurrence_id="occurrenceId",
        )
        """
        _response = self._raw_client.resumeoccurrence(occurrence_id, reason=reason, request_options=request_options)
        return _response.data

    def canceloccurrence(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Requests cancellation of an occurrence.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.canceloccurrence(
            occurrence_id="occurrenceId",
        )
        """
        _response = self._raw_client.canceloccurrence(occurrence_id, reason=reason, request_options=request_options)
        return _response.data

    def interruptoccurrence(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Requests interruption of a running occurrence.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.interruptoccurrence(
            occurrence_id="occurrenceId",
        )
        """
        _response = self._raw_client.interruptoccurrence(occurrence_id, reason=reason, request_options=request_options)
        return _response.data

    def retryoccurrence(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Requests retry of an eligible failed occurrence.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.retryoccurrence(
            occurrence_id="occurrenceId",
        )
        """
        _response = self._raw_client.retryoccurrence(occurrence_id, reason=reason, request_options=request_options)
        return _response.data

    def archiveoccurrence(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Archives a terminal occurrence.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.archiveoccurrence(
            occurrence_id="occurrenceId",
        )
        """
        _response = self._raw_client.archiveoccurrence(occurrence_id, reason=reason, request_options=request_options)
        return _response.data

    def releaseoccurrencelease(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Releases an active occurrence lease so the occurrence can be repaired or recovered.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.releaseoccurrencelease(
            occurrence_id="occurrenceId",
        )
        """
        _response = self._raw_client.releaseoccurrencelease(
            occurrence_id, reason=reason, request_options=request_options
        )
        return _response.data

    def retryoccurrences(
        self,
        *,
        occurrence_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBulkOperationResult:
        """
        Retries the selected eligible failed occurrences as one bulk operation.

        Parameters
        ----------
        occurrence_ids : typing.Optional[typing.Sequence[str]]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBulkOperationResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.retryoccurrences()
        """
        _response = self._raw_client.retryoccurrences(
            occurrence_ids=occurrence_ids, reason=reason, request_options=request_options
        )
        return _response.data

    def canceloccurrences(
        self,
        *,
        occurrence_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBulkOperationResult:
        """
        Cancels the selected eligible occurrences as one bulk operation.

        Parameters
        ----------
        occurrence_ids : typing.Optional[typing.Sequence[str]]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBulkOperationResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.canceloccurrences()
        """
        _response = self._raw_client.canceloccurrences(
            occurrence_ids=occurrence_ids, reason=reason, request_options=request_options
        )
        return _response.data

    def archiveoccurrences(
        self,
        *,
        occurrence_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBulkOperationResult:
        """
        Archives the selected eligible retained occurrences as one bulk operation.

        Parameters
        ----------
        occurrence_ids : typing.Optional[typing.Sequence[str]]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBulkOperationResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.archiveoccurrences()
        """
        _response = self._raw_client.archiveoccurrences(
            occurrence_ids=occurrence_ids, reason=reason, request_options=request_options
        )
        return _response.data

    def getbatches(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerBatchModel:
        """
        Retrieves job batches with paging, filtering, and sorting.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerBatchModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getbatches()
        """
        _response = self._raw_client.getbatches(request_options=request_options)
        return _response.data

    def createbatch(
        self,
        *,
        batch_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        completion_policy: typing.Optional[JobBatchCompletionPolicy] = OMIT,
        correlation_id: typing.Optional[str] = OMIT,
        causation_id: typing.Optional[str] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        properties: typing.Optional[PropertyBag] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBatchDispatchResult:
        """
        Creates an empty or described durable batch record.

        Parameters
        ----------
        batch_id : typing.Optional[str]

        description : typing.Optional[str]

        completion_policy : typing.Optional[JobBatchCompletionPolicy]

        correlation_id : typing.Optional[str]

        causation_id : typing.Optional[str]

        idempotency_key : typing.Optional[str]

        properties : typing.Optional[PropertyBag]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBatchDispatchResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.createbatch()
        """
        _response = self._raw_client.createbatch(
            batch_id=batch_id,
            description=description,
            completion_policy=completion_policy,
            correlation_id=correlation_id,
            causation_id=causation_id,
            idempotency_key=idempotency_key,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    def getbatch(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobSchedulerBatchModel:
        """
        Retrieves a single job batch.

        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerBatchModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getbatch(
            batch_id="batchId",
        )
        """
        _response = self._raw_client.getbatch(batch_id, request_options=request_options)
        return _response.data

    def getbatchoccurrences(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerBatchChildOccurrenceModel:
        """
        Retrieves child occurrences for a specific batch.

        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerBatchChildOccurrenceModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getbatchoccurrences(
            batch_id="batchId",
        )
        """
        _response = self._raw_client.getbatchoccurrences(batch_id, request_options=request_options)
        return _response.data

    def getbatchhistory(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerBatchHistoryModel:
        """
        Retrieves append-only history for a specific batch.

        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerBatchHistoryModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getbatchhistory(
            batch_id="batchId",
        )
        """
        _response = self._raw_client.getbatchhistory(batch_id, request_options=request_options)
        return _response.data

    def dispatchbatch(
        self,
        *,
        items: typing.Optional[typing.Sequence[JobBatchDispatchItem]] = OMIT,
        batch_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        completion_policy: typing.Optional[JobBatchCompletionPolicy] = OMIT,
        correlation_id: typing.Optional[str] = OMIT,
        causation_id: typing.Optional[str] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        properties: typing.Optional[PropertyBag] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBatchDispatchResult:
        """
        Creates a batch and dispatches child occurrences as one accepted operation.

        Parameters
        ----------
        items : typing.Optional[typing.Sequence[JobBatchDispatchItem]]

        batch_id : typing.Optional[str]

        description : typing.Optional[str]

        completion_policy : typing.Optional[JobBatchCompletionPolicy]

        correlation_id : typing.Optional[str]

        causation_id : typing.Optional[str]

        idempotency_key : typing.Optional[str]

        properties : typing.Optional[PropertyBag]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBatchDispatchResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.dispatchbatch()
        """
        _response = self._raw_client.dispatchbatch(
            items=items,
            batch_id=batch_id,
            description=description,
            completion_policy=completion_policy,
            correlation_id=correlation_id,
            causation_id=causation_id,
            idempotency_key=idempotency_key,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    def attachtobatch(
        self,
        batch_id_: str,
        *,
        items: typing.Optional[typing.Sequence[JobBatchDispatchItem]] = OMIT,
        batch_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        completion_policy: typing.Optional[JobBatchCompletionPolicy] = OMIT,
        correlation_id: typing.Optional[str] = OMIT,
        causation_id: typing.Optional[str] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        properties: typing.Optional[PropertyBag] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBatchDispatchResult:
        """
        Attaches additional child occurrences to an existing batch.

        Parameters
        ----------
        batch_id_ : str

        items : typing.Optional[typing.Sequence[JobBatchDispatchItem]]

        batch_id : typing.Optional[str]

        description : typing.Optional[str]

        completion_policy : typing.Optional[JobBatchCompletionPolicy]

        correlation_id : typing.Optional[str]

        causation_id : typing.Optional[str]

        idempotency_key : typing.Optional[str]

        properties : typing.Optional[PropertyBag]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBatchDispatchResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.attachtobatch(
            batch_id_="batchId",
        )
        """
        _response = self._raw_client.attachtobatch(
            batch_id_,
            items=items,
            batch_id=batch_id,
            description=description,
            completion_policy=completion_policy,
            correlation_id=correlation_id,
            causation_id=causation_id,
            idempotency_key=idempotency_key,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    def retrybatch(
        self,
        batch_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBulkOperationResult:
        """
        Retries eligible failed child occurrences for a batch.

        Parameters
        ----------
        batch_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBulkOperationResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.retrybatch(
            batch_id="batchId",
        )
        """
        _response = self._raw_client.retrybatch(batch_id, reason=reason, request_options=request_options)
        return _response.data

    def cancelbatch(
        self,
        batch_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBulkOperationResult:
        """
        Cancels eligible child occurrences for a batch.

        Parameters
        ----------
        batch_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBulkOperationResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.cancelbatch(
            batch_id="batchId",
        )
        """
        _response = self._raw_client.cancelbatch(batch_id, reason=reason, request_options=request_options)
        return _response.data

    def pausebatch(
        self,
        batch_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Pauses eligible child occurrences for a batch.

        Parameters
        ----------
        batch_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.pausebatch(
            batch_id="batchId",
        )
        """
        _response = self._raw_client.pausebatch(batch_id, reason=reason, request_options=request_options)
        return _response.data

    def resumebatch(self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Resumes eligible child occurrences for a batch.

        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.resumebatch(
            batch_id="batchId",
        )
        """
        _response = self._raw_client.resumebatch(batch_id, request_options=request_options)
        return _response.data

    def archivebatch(
        self,
        batch_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Archives a batch and eligible retained child occurrences.

        Parameters
        ----------
        batch_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.archivebatch(
            batch_id="batchId",
        )
        """
        _response = self._raw_client.archivebatch(batch_id, reason=reason, request_options=request_options)
        return _response.data

    def purgehistory(
        self,
        *,
        retention_window: typing.Optional[str] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMaintenanceReport:
        """
        Purges archived execution history older than the configured retention window.

        Parameters
        ----------
        retention_window : typing.Optional[str]

        dry_run : typing.Optional[bool]

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMaintenanceReport
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.purgehistory()
        """
        _response = self._raw_client.purgehistory(
            retention_window=retention_window, dry_run=dry_run, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    def releaseexpiredleases(
        self,
        *,
        dry_run: typing.Optional[bool] = OMIT,
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMaintenanceReport:
        """
        Releases expired leases and repairs the affected occurrences.

        Parameters
        ----------
        dry_run : typing.Optional[bool]

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMaintenanceReport
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.releaseexpiredleases()
        """
        _response = self._raw_client.releaseexpiredleases(
            dry_run=dry_run, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    def recoverstuckoccurrences(
        self,
        *,
        stuck_for: typing.Optional[str] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMaintenanceReport:
        """
        Recovers stale occurrences that no longer have a valid active lease.

        Parameters
        ----------
        stuck_for : typing.Optional[str]

        dry_run : typing.Optional[bool]

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMaintenanceReport
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.recoverstuckoccurrences()
        """
        _response = self._raw_client.recoverstuckoccurrences(
            stuck_for=stuck_for, dry_run=dry_run, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    def detectorphanedruntimestate(
        self,
        *,
        dry_run: typing.Optional[bool] = OMIT,
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMaintenanceReport:
        """
        Detects runtime-state rows that no longer correspond to active code-first registrations.

        Parameters
        ----------
        dry_run : typing.Optional[bool]

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMaintenanceReport
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.detectorphanedruntimestate()
        """
        _response = self._raw_client.detectorphanedruntimestate(
            dry_run=dry_run, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    def getdashboardsummary(
        self,
        *,
        from_: typing.Optional[dt.datetime] = None,
        to: typing.Optional[dt.datetime] = None,
        from_utc: typing.Optional[dt.datetime] = None,
        to_utc: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobSchedulerDashboardSummaryModel:
        """
        Retrieves aggregate counts and summary diagnostics for the jobs dashboard.

        Parameters
        ----------
        from_ : typing.Optional[dt.datetime]

        to : typing.Optional[dt.datetime]

        from_utc : typing.Optional[dt.datetime]

        to_utc : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobSchedulerDashboardSummaryModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getdashboardsummary()
        """
        _response = self._raw_client.getdashboardsummary(
            from_=from_, to=to, from_utc=from_utc, to_utc=to_utc, request_options=request_options
        )
        return _response.data

    def getdashboardtimeline(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultOfJobSchedulerTimelineModel:
        """
        Retrieves timeline buckets for occurrences or executions.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobSchedulerTimelineModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getdashboardtimeline()
        """
        _response = self._raw_client.getdashboardtimeline(request_options=request_options)
        return _response.data

    def get_dashboard(
        self,
        *,
        from_: typing.Optional[dt.datetime] = None,
        to: typing.Optional[dt.datetime] = None,
        from_utc: typing.Optional[dt.datetime] = None,
        to_utc: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobSchedulerDashboardSummaryModel:
        """
        Retrieves the primary dashboard summary projection.

        Parameters
        ----------
        from_ : typing.Optional[dt.datetime]

        to : typing.Optional[dt.datetime]

        from_utc : typing.Optional[dt.datetime]

        to_utc : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobSchedulerDashboardSummaryModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.get_dashboard()
        """
        _response = self._raw_client.get_dashboard(
            from_=from_, to=to, from_utc=from_utc, to_utc=to_utc, request_options=request_options
        )
        return _response.data

    def get_dashboard_navigation(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultOfJobSchedulerDashboardNavigationModel:
        """
        Retrieves dashboard navigation metadata derived from the dashboard summary projection.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobSchedulerDashboardNavigationModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.get_dashboard_navigation()
        """
        _response = self._raw_client.get_dashboard_navigation(request_options=request_options)
        return _response.data

    def get_dashboard_overview(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultOfJobSchedulerDashboardOverviewModel:
        """
        Retrieves dashboard overview data derived from the dashboard summary projection.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobSchedulerDashboardOverviewModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.get_dashboard_overview()
        """
        _response = self._raw_client.get_dashboard_overview(request_options=request_options)
        return _response.data

    def getjobs(
        self,
        *,
        include_orphaned_runtime_state: bool,
        skip: int,
        take: int,
        sort_descending: bool,
        job_name: typing.Optional[str] = None,
        group: typing.Optional[str] = None,
        module: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        paused: typing.Optional[bool] = None,
        sort_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultPagedOfJobSchedulerJobModel:
        """
        Retrieves registered jobs with operational overlay, paging, filtering, and sorting.

        Parameters
        ----------
        include_orphaned_runtime_state : bool

        skip : int

        take : int

        sort_descending : bool

        job_name : typing.Optional[str]

        group : typing.Optional[str]

        module : typing.Optional[str]

        enabled : typing.Optional[bool]

        paused : typing.Optional[bool]

        sort_by : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerJobModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getjobs(
            include_orphaned_runtime_state=True,
            skip=1,
            take=1,
            sort_descending=True,
        )
        """
        _response = self._raw_client.getjobs(
            include_orphaned_runtime_state=include_orphaned_runtime_state,
            skip=skip,
            take=take,
            sort_descending=sort_descending,
            job_name=job_name,
            group=group,
            module=module,
            enabled=enabled,
            paused=paused,
            sort_by=sort_by,
            request_options=request_options,
        )
        return _response.data

    def gettriggers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerTriggerModel:
        """
        Retrieves job triggers with paging, filtering, and sorting.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerTriggerModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.gettriggers()
        """
        _response = self._raw_client.gettriggers(request_options=request_options)
        return _response.data

    def getrecurringtriggers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerRecurringTriggerModel:
        """
        Retrieves recurring job triggers with paging, filtering, and sorting.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerRecurringTriggerModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getrecurringtriggers()
        """
        _response = self._raw_client.getrecurringtriggers(request_options=request_options)
        return _response.data

    def getoccurrences(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerOccurrenceModel:
        """
        Retrieves materialized job occurrences with paging, filtering, and sorting.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerOccurrenceModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getoccurrences()
        """
        _response = self._raw_client.getoccurrences(request_options=request_options)
        return _response.data

    def purgeoccurrences(
        self,
        *,
        dry_run: bool,
        batch_size: int,
        older_than: typing.Optional[dt.datetime] = None,
        statuses: typing.Optional[typing.Union[JobOccurrenceStatus, typing.Sequence[JobOccurrenceStatus]]] = None,
        job_name: typing.Optional[str] = None,
        trigger_name: typing.Optional[str] = None,
        is_archived: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMaintenanceReport:
        """
        Purges retained terminal occurrences by age and optional status, job, trigger, and archive filters.

        Parameters
        ----------
        dry_run : bool

        batch_size : int

        older_than : typing.Optional[dt.datetime]

        statuses : typing.Optional[typing.Union[JobOccurrenceStatus, typing.Sequence[JobOccurrenceStatus]]]

        job_name : typing.Optional[str]

        trigger_name : typing.Optional[str]

        is_archived : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMaintenanceReport
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.purgeoccurrences(
            dry_run=True,
            batch_size=1,
        )
        """
        _response = self._raw_client.purgeoccurrences(
            dry_run=dry_run,
            batch_size=batch_size,
            older_than=older_than,
            statuses=statuses,
            job_name=job_name,
            trigger_name=trigger_name,
            is_archived=is_archived,
            request_options=request_options,
        )
        return _response.data

    def getretries(
        self,
        *,
        skip: int,
        take: int,
        sort_descending: bool,
        job_name: typing.Optional[str] = None,
        trigger_name: typing.Optional[str] = None,
        correlation_id: typing.Optional[str] = None,
        scheduler_instance_id: typing.Optional[str] = None,
        has_remaining_attempts: typing.Optional[bool] = None,
        sort_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultPagedOfJobSchedulerRetryModel:
        """
        Retrieves retry-scheduled or retryable occurrences.

        Parameters
        ----------
        skip : int

        take : int

        sort_descending : bool

        job_name : typing.Optional[str]

        trigger_name : typing.Optional[str]

        correlation_id : typing.Optional[str]

        scheduler_instance_id : typing.Optional[str]

        has_remaining_attempts : typing.Optional[bool]

        sort_by : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerRetryModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getretries(
            skip=1,
            take=1,
            sort_descending=True,
        )
        """
        _response = self._raw_client.getretries(
            skip=skip,
            take=take,
            sort_descending=sort_descending,
            job_name=job_name,
            trigger_name=trigger_name,
            correlation_id=correlation_id,
            scheduler_instance_id=scheduler_instance_id,
            has_remaining_attempts=has_remaining_attempts,
            sort_by=sort_by,
            request_options=request_options,
        )
        return _response.data

    def getdependencies(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerDependencyModel:
        """
        Retrieves persisted occurrence dependency links with prerequisite and dependent state.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerDependencyModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getdependencies()
        """
        _response = self._raw_client.getdependencies(request_options=request_options)
        return _response.data

    def getexecutions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerExecutionModel:
        """
        Retrieves execution attempts with paging, filtering, and sorting.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerExecutionModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getexecutions()
        """
        _response = self._raw_client.getexecutions(request_options=request_options)
        return _response.data

    def gethistory(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerExecutionHistoryModel:
        """
        Retrieves retained execution history with paging, filtering, and sorting.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerExecutionHistoryModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.gethistory()
        """
        _response = self._raw_client.gethistory(request_options=request_options)
        return _response.data

    def getleases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerLeaseModel:
        """
        Retrieves active and expired occurrence lease diagnostics.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerLeaseModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getleases()
        """
        _response = self._raw_client.getleases(request_options=request_options)
        return _response.data

    def getservers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerServerModel:
        """
        Retrieves observed scheduler server instances.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerServerModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getservers()
        """
        _response = self._raw_client.getservers(request_options=request_options)
        return _response.data

    def getmetrics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultOfJobSchedulerMetricsModel:
        """
        Retrieves aggregate jobs metrics for operational monitoring.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobSchedulerMetricsModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.getmetrics()
        """
        _response = self._raw_client.getmetrics(request_options=request_options)
        return _response.data

    def list_recurring_jobs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerRecurringTriggerModel:
        """
        Retrieves recurring job triggers using the spec-shaped operational route.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerRecurringTriggerModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.list_recurring_jobs()
        """
        _response = self._raw_client.list_recurring_jobs(request_options=request_options)
        return _response.data

    def get_recurring_trigger_details(
        self, job_name: str, trigger_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobSchedulerRecurringTriggerModel:
        """
        Retrieves a single recurring trigger using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerRecurringTriggerModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.get_recurring_trigger_details(
            job_name="jobName",
            trigger_name="triggerName",
        )
        """
        _response = self._raw_client.get_recurring_trigger_details(
            job_name, trigger_name, request_options=request_options
        )
        return _response.data

    def list_job_triggers(
        self, job_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerTriggerModel:
        """
        Retrieves triggers for a specific job using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerTriggerModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.list_job_triggers(
            job_name="jobName",
        )
        """
        _response = self._raw_client.list_job_triggers(job_name, request_options=request_options)
        return _response.data

    def get_trigger_details(
        self, job_name: str, trigger_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobSchedulerTriggerModel:
        """
        Retrieves a single trigger using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerTriggerModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.get_trigger_details(
            job_name="jobName",
            trigger_name="triggerName",
        )
        """
        _response = self._raw_client.get_trigger_details(job_name, trigger_name, request_options=request_options)
        return _response.data

    def get_job_details(
        self, job_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobSchedulerJobModel:
        """
        Retrieves a single registered job definition with operational state using the spec-shaped route.

        Parameters
        ----------
        job_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerJobModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.get_job_details(
            job_name="jobName",
        )
        """
        _response = self._raw_client.get_job_details(job_name, request_options=request_options)
        return _response.data

    def dispatch_a_job(
        self,
        job_name: str,
        *,
        data: typing.Optional[typing.Any] = OMIT,
        options: typing.Optional[JobDispatchOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobDispatchResult:
        """
        Dispatches a registered job using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        data : typing.Optional[typing.Any]

        options : typing.Optional[JobDispatchOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobDispatchResult
            Accepted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.dispatch_a_job(
            job_name="jobName",
        )
        """
        _response = self._raw_client.dispatch_a_job(
            job_name, data=data, options=options, request_options=request_options
        )
        return _response.data

    def enable_a_job(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Enables a registered job using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.enable_a_job(
            job_name="jobName",
        )
        """
        _response = self._raw_client.enable_a_job(job_name, reason=reason, request_options=request_options)
        return _response.data

    def disable_a_job(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Disables a registered job using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.disable_a_job(
            job_name="jobName",
        )
        """
        _response = self._raw_client.disable_a_job(job_name, reason=reason, request_options=request_options)
        return _response.data

    def pause_a_job(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Pauses a registered job using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.pause_a_job(
            job_name="jobName",
        )
        """
        _response = self._raw_client.pause_a_job(job_name, reason=reason, request_options=request_options)
        return _response.data

    def resume_a_job(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Resumes a previously paused job using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.resume_a_job(
            job_name="jobName",
        )
        """
        _response = self._raw_client.resume_a_job(job_name, reason=reason, request_options=request_options)
        return _response.data

    def pause_a_trigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Pauses a registered trigger using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.pause_a_trigger(
            job_name="jobName",
            trigger_name="triggerName",
        )
        """
        _response = self._raw_client.pause_a_trigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    def resume_a_trigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Resumes a previously paused trigger using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.resume_a_trigger(
            job_name="jobName",
            trigger_name="triggerName",
        )
        """
        _response = self._raw_client.resume_a_trigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    def enable_a_trigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Enables a registered trigger using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.enable_a_trigger(
            job_name="jobName",
            trigger_name="triggerName",
        )
        """
        _response = self._raw_client.enable_a_trigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    def disable_a_trigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Disables a registered trigger using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_jobs.disable_a_trigger(
            job_name="jobName",
            trigger_name="triggerName",
        )
        """
        _response = self._raw_client.disable_a_trigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data


class AsyncBdkJobsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBdkJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBdkJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBdkJobsClient
        """
        return self._raw_client

    async def getjob(
        self, job_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobSchedulerJobModel:
        """
        Retrieves a single registered job definition with operational state.

        Parameters
        ----------
        job_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerJobModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getjob(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getjob(job_name, request_options=request_options)
        return _response.data

    async def gettrigger(
        self, job_name: str, trigger_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobSchedulerTriggerModel:
        """
        Retrieves a single registered trigger with operational state.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerTriggerModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.gettrigger(
                job_name="jobName",
                trigger_name="triggerName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gettrigger(job_name, trigger_name, request_options=request_options)
        return _response.data

    async def dispatchjob(
        self,
        job_name: str,
        *,
        data: typing.Optional[typing.Any] = OMIT,
        options: typing.Optional[JobDispatchOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobDispatchResult:
        """
        Dispatches a registered job using its configured manual trigger.

        Parameters
        ----------
        job_name : str

        data : typing.Optional[typing.Any]

        options : typing.Optional[JobDispatchOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobDispatchResult
            Accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.dispatchjob(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dispatchjob(
            job_name, data=data, options=options, request_options=request_options
        )
        return _response.data

    async def enablejob(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Enables a registered job through durable runtime state.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.enablejob(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enablejob(job_name, reason=reason, request_options=request_options)
        return _response.data

    async def disablejob(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Disables a registered job through durable runtime state.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.disablejob(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disablejob(job_name, reason=reason, request_options=request_options)
        return _response.data

    async def pausejob(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Pauses a registered job without mutating its code-first definition.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.pausejob(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pausejob(job_name, reason=reason, request_options=request_options)
        return _response.data

    async def resumejob(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Resumes a previously paused job.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.resumejob(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resumejob(job_name, reason=reason, request_options=request_options)
        return _response.data

    async def pausetrigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Pauses a registered trigger without mutating its code-first definition.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.pausetrigger(
                job_name="jobName",
                trigger_name="triggerName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pausetrigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    async def resumetrigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Resumes a previously paused trigger.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.resumetrigger(
                job_name="jobName",
                trigger_name="triggerName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resumetrigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    async def enabletrigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Enables a registered trigger through durable runtime state.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.enabletrigger(
                job_name="jobName",
                trigger_name="triggerName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enabletrigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    async def disabletrigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Disables a registered trigger through durable runtime state.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.disabletrigger(
                job_name="jobName",
                trigger_name="triggerName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disabletrigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    async def get_occurrence_details(
        self, occurrence_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobSchedulerOccurrenceModel:
        """
        Retrieves one materialized occurrence by its internal occurrence identifier.

        Parameters
        ----------
        occurrence_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerOccurrenceModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.get_occurrence_details(
                occurrence_id="occurrenceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_occurrence_details(occurrence_id, request_options=request_options)
        return _response.data

    async def get_occurrence_history(
        self, occurrence_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerExecutionHistoryModel:
        """
        Retrieves execution history for one occurrence.

        Parameters
        ----------
        occurrence_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerExecutionHistoryModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.get_occurrence_history(
                occurrence_id="occurrenceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_occurrence_history(occurrence_id, request_options=request_options)
        return _response.data

    async def pauseoccurrence(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Pauses an eligible occurrence before a new attempt starts.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.pauseoccurrence(
                occurrence_id="occurrenceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pauseoccurrence(
            occurrence_id, reason=reason, request_options=request_options
        )
        return _response.data

    async def resumeoccurrence(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Resumes a previously paused occurrence.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.resumeoccurrence(
                occurrence_id="occurrenceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resumeoccurrence(
            occurrence_id, reason=reason, request_options=request_options
        )
        return _response.data

    async def canceloccurrence(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Requests cancellation of an occurrence.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.canceloccurrence(
                occurrence_id="occurrenceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.canceloccurrence(
            occurrence_id, reason=reason, request_options=request_options
        )
        return _response.data

    async def interruptoccurrence(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Requests interruption of a running occurrence.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.interruptoccurrence(
                occurrence_id="occurrenceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.interruptoccurrence(
            occurrence_id, reason=reason, request_options=request_options
        )
        return _response.data

    async def retryoccurrence(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Requests retry of an eligible failed occurrence.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.retryoccurrence(
                occurrence_id="occurrenceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retryoccurrence(
            occurrence_id, reason=reason, request_options=request_options
        )
        return _response.data

    async def archiveoccurrence(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Archives a terminal occurrence.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.archiveoccurrence(
                occurrence_id="occurrenceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.archiveoccurrence(
            occurrence_id, reason=reason, request_options=request_options
        )
        return _response.data

    async def releaseoccurrencelease(
        self,
        occurrence_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Releases an active occurrence lease so the occurrence can be repaired or recovered.

        Parameters
        ----------
        occurrence_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.releaseoccurrencelease(
                occurrence_id="occurrenceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.releaseoccurrencelease(
            occurrence_id, reason=reason, request_options=request_options
        )
        return _response.data

    async def retryoccurrences(
        self,
        *,
        occurrence_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBulkOperationResult:
        """
        Retries the selected eligible failed occurrences as one bulk operation.

        Parameters
        ----------
        occurrence_ids : typing.Optional[typing.Sequence[str]]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBulkOperationResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.retryoccurrences()


        asyncio.run(main())
        """
        _response = await self._raw_client.retryoccurrences(
            occurrence_ids=occurrence_ids, reason=reason, request_options=request_options
        )
        return _response.data

    async def canceloccurrences(
        self,
        *,
        occurrence_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBulkOperationResult:
        """
        Cancels the selected eligible occurrences as one bulk operation.

        Parameters
        ----------
        occurrence_ids : typing.Optional[typing.Sequence[str]]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBulkOperationResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.canceloccurrences()


        asyncio.run(main())
        """
        _response = await self._raw_client.canceloccurrences(
            occurrence_ids=occurrence_ids, reason=reason, request_options=request_options
        )
        return _response.data

    async def archiveoccurrences(
        self,
        *,
        occurrence_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBulkOperationResult:
        """
        Archives the selected eligible retained occurrences as one bulk operation.

        Parameters
        ----------
        occurrence_ids : typing.Optional[typing.Sequence[str]]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBulkOperationResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.archiveoccurrences()


        asyncio.run(main())
        """
        _response = await self._raw_client.archiveoccurrences(
            occurrence_ids=occurrence_ids, reason=reason, request_options=request_options
        )
        return _response.data

    async def getbatches(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerBatchModel:
        """
        Retrieves job batches with paging, filtering, and sorting.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerBatchModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getbatches()


        asyncio.run(main())
        """
        _response = await self._raw_client.getbatches(request_options=request_options)
        return _response.data

    async def createbatch(
        self,
        *,
        batch_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        completion_policy: typing.Optional[JobBatchCompletionPolicy] = OMIT,
        correlation_id: typing.Optional[str] = OMIT,
        causation_id: typing.Optional[str] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        properties: typing.Optional[PropertyBag] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBatchDispatchResult:
        """
        Creates an empty or described durable batch record.

        Parameters
        ----------
        batch_id : typing.Optional[str]

        description : typing.Optional[str]

        completion_policy : typing.Optional[JobBatchCompletionPolicy]

        correlation_id : typing.Optional[str]

        causation_id : typing.Optional[str]

        idempotency_key : typing.Optional[str]

        properties : typing.Optional[PropertyBag]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBatchDispatchResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.createbatch()


        asyncio.run(main())
        """
        _response = await self._raw_client.createbatch(
            batch_id=batch_id,
            description=description,
            completion_policy=completion_policy,
            correlation_id=correlation_id,
            causation_id=causation_id,
            idempotency_key=idempotency_key,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    async def getbatch(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobSchedulerBatchModel:
        """
        Retrieves a single job batch.

        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerBatchModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getbatch(
                batch_id="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getbatch(batch_id, request_options=request_options)
        return _response.data

    async def getbatchoccurrences(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerBatchChildOccurrenceModel:
        """
        Retrieves child occurrences for a specific batch.

        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerBatchChildOccurrenceModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getbatchoccurrences(
                batch_id="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getbatchoccurrences(batch_id, request_options=request_options)
        return _response.data

    async def getbatchhistory(
        self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerBatchHistoryModel:
        """
        Retrieves append-only history for a specific batch.

        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerBatchHistoryModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getbatchhistory(
                batch_id="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getbatchhistory(batch_id, request_options=request_options)
        return _response.data

    async def dispatchbatch(
        self,
        *,
        items: typing.Optional[typing.Sequence[JobBatchDispatchItem]] = OMIT,
        batch_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        completion_policy: typing.Optional[JobBatchCompletionPolicy] = OMIT,
        correlation_id: typing.Optional[str] = OMIT,
        causation_id: typing.Optional[str] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        properties: typing.Optional[PropertyBag] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBatchDispatchResult:
        """
        Creates a batch and dispatches child occurrences as one accepted operation.

        Parameters
        ----------
        items : typing.Optional[typing.Sequence[JobBatchDispatchItem]]

        batch_id : typing.Optional[str]

        description : typing.Optional[str]

        completion_policy : typing.Optional[JobBatchCompletionPolicy]

        correlation_id : typing.Optional[str]

        causation_id : typing.Optional[str]

        idempotency_key : typing.Optional[str]

        properties : typing.Optional[PropertyBag]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBatchDispatchResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.dispatchbatch()


        asyncio.run(main())
        """
        _response = await self._raw_client.dispatchbatch(
            items=items,
            batch_id=batch_id,
            description=description,
            completion_policy=completion_policy,
            correlation_id=correlation_id,
            causation_id=causation_id,
            idempotency_key=idempotency_key,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    async def attachtobatch(
        self,
        batch_id_: str,
        *,
        items: typing.Optional[typing.Sequence[JobBatchDispatchItem]] = OMIT,
        batch_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        completion_policy: typing.Optional[JobBatchCompletionPolicy] = OMIT,
        correlation_id: typing.Optional[str] = OMIT,
        causation_id: typing.Optional[str] = OMIT,
        idempotency_key: typing.Optional[str] = OMIT,
        properties: typing.Optional[PropertyBag] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBatchDispatchResult:
        """
        Attaches additional child occurrences to an existing batch.

        Parameters
        ----------
        batch_id_ : str

        items : typing.Optional[typing.Sequence[JobBatchDispatchItem]]

        batch_id : typing.Optional[str]

        description : typing.Optional[str]

        completion_policy : typing.Optional[JobBatchCompletionPolicy]

        correlation_id : typing.Optional[str]

        causation_id : typing.Optional[str]

        idempotency_key : typing.Optional[str]

        properties : typing.Optional[PropertyBag]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBatchDispatchResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.attachtobatch(
                batch_id_="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.attachtobatch(
            batch_id_,
            items=items,
            batch_id=batch_id,
            description=description,
            completion_policy=completion_policy,
            correlation_id=correlation_id,
            causation_id=causation_id,
            idempotency_key=idempotency_key,
            properties=properties,
            request_options=request_options,
        )
        return _response.data

    async def retrybatch(
        self,
        batch_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBulkOperationResult:
        """
        Retries eligible failed child occurrences for a batch.

        Parameters
        ----------
        batch_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBulkOperationResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.retrybatch(
                batch_id="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrybatch(batch_id, reason=reason, request_options=request_options)
        return _response.data

    async def cancelbatch(
        self,
        batch_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobBulkOperationResult:
        """
        Cancels eligible child occurrences for a batch.

        Parameters
        ----------
        batch_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobBulkOperationResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.cancelbatch(
                batch_id="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancelbatch(batch_id, reason=reason, request_options=request_options)
        return _response.data

    async def pausebatch(
        self,
        batch_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Pauses eligible child occurrences for a batch.

        Parameters
        ----------
        batch_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.pausebatch(
                batch_id="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pausebatch(batch_id, reason=reason, request_options=request_options)
        return _response.data

    async def resumebatch(self, batch_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Resumes eligible child occurrences for a batch.

        Parameters
        ----------
        batch_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.resumebatch(
                batch_id="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resumebatch(batch_id, request_options=request_options)
        return _response.data

    async def archivebatch(
        self,
        batch_id: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Archives a batch and eligible retained child occurrences.

        Parameters
        ----------
        batch_id : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.archivebatch(
                batch_id="batchId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.archivebatch(batch_id, reason=reason, request_options=request_options)
        return _response.data

    async def purgehistory(
        self,
        *,
        retention_window: typing.Optional[str] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMaintenanceReport:
        """
        Purges archived execution history older than the configured retention window.

        Parameters
        ----------
        retention_window : typing.Optional[str]

        dry_run : typing.Optional[bool]

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMaintenanceReport
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.purgehistory()


        asyncio.run(main())
        """
        _response = await self._raw_client.purgehistory(
            retention_window=retention_window, dry_run=dry_run, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    async def releaseexpiredleases(
        self,
        *,
        dry_run: typing.Optional[bool] = OMIT,
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMaintenanceReport:
        """
        Releases expired leases and repairs the affected occurrences.

        Parameters
        ----------
        dry_run : typing.Optional[bool]

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMaintenanceReport
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.releaseexpiredleases()


        asyncio.run(main())
        """
        _response = await self._raw_client.releaseexpiredleases(
            dry_run=dry_run, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    async def recoverstuckoccurrences(
        self,
        *,
        stuck_for: typing.Optional[str] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMaintenanceReport:
        """
        Recovers stale occurrences that no longer have a valid active lease.

        Parameters
        ----------
        stuck_for : typing.Optional[str]

        dry_run : typing.Optional[bool]

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMaintenanceReport
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.recoverstuckoccurrences()


        asyncio.run(main())
        """
        _response = await self._raw_client.recoverstuckoccurrences(
            stuck_for=stuck_for, dry_run=dry_run, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    async def detectorphanedruntimestate(
        self,
        *,
        dry_run: typing.Optional[bool] = OMIT,
        batch_size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMaintenanceReport:
        """
        Detects runtime-state rows that no longer correspond to active code-first registrations.

        Parameters
        ----------
        dry_run : typing.Optional[bool]

        batch_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMaintenanceReport
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.detectorphanedruntimestate()


        asyncio.run(main())
        """
        _response = await self._raw_client.detectorphanedruntimestate(
            dry_run=dry_run, batch_size=batch_size, request_options=request_options
        )
        return _response.data

    async def getdashboardsummary(
        self,
        *,
        from_: typing.Optional[dt.datetime] = None,
        to: typing.Optional[dt.datetime] = None,
        from_utc: typing.Optional[dt.datetime] = None,
        to_utc: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobSchedulerDashboardSummaryModel:
        """
        Retrieves aggregate counts and summary diagnostics for the jobs dashboard.

        Parameters
        ----------
        from_ : typing.Optional[dt.datetime]

        to : typing.Optional[dt.datetime]

        from_utc : typing.Optional[dt.datetime]

        to_utc : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobSchedulerDashboardSummaryModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getdashboardsummary()


        asyncio.run(main())
        """
        _response = await self._raw_client.getdashboardsummary(
            from_=from_, to=to, from_utc=from_utc, to_utc=to_utc, request_options=request_options
        )
        return _response.data

    async def getdashboardtimeline(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultOfJobSchedulerTimelineModel:
        """
        Retrieves timeline buckets for occurrences or executions.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobSchedulerTimelineModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getdashboardtimeline()


        asyncio.run(main())
        """
        _response = await self._raw_client.getdashboardtimeline(request_options=request_options)
        return _response.data

    async def get_dashboard(
        self,
        *,
        from_: typing.Optional[dt.datetime] = None,
        to: typing.Optional[dt.datetime] = None,
        from_utc: typing.Optional[dt.datetime] = None,
        to_utc: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobSchedulerDashboardSummaryModel:
        """
        Retrieves the primary dashboard summary projection.

        Parameters
        ----------
        from_ : typing.Optional[dt.datetime]

        to : typing.Optional[dt.datetime]

        from_utc : typing.Optional[dt.datetime]

        to_utc : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobSchedulerDashboardSummaryModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.get_dashboard()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dashboard(
            from_=from_, to=to, from_utc=from_utc, to_utc=to_utc, request_options=request_options
        )
        return _response.data

    async def get_dashboard_navigation(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultOfJobSchedulerDashboardNavigationModel:
        """
        Retrieves dashboard navigation metadata derived from the dashboard summary projection.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobSchedulerDashboardNavigationModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.get_dashboard_navigation()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dashboard_navigation(request_options=request_options)
        return _response.data

    async def get_dashboard_overview(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultOfJobSchedulerDashboardOverviewModel:
        """
        Retrieves dashboard overview data derived from the dashboard summary projection.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobSchedulerDashboardOverviewModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.get_dashboard_overview()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dashboard_overview(request_options=request_options)
        return _response.data

    async def getjobs(
        self,
        *,
        include_orphaned_runtime_state: bool,
        skip: int,
        take: int,
        sort_descending: bool,
        job_name: typing.Optional[str] = None,
        group: typing.Optional[str] = None,
        module: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        paused: typing.Optional[bool] = None,
        sort_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultPagedOfJobSchedulerJobModel:
        """
        Retrieves registered jobs with operational overlay, paging, filtering, and sorting.

        Parameters
        ----------
        include_orphaned_runtime_state : bool

        skip : int

        take : int

        sort_descending : bool

        job_name : typing.Optional[str]

        group : typing.Optional[str]

        module : typing.Optional[str]

        enabled : typing.Optional[bool]

        paused : typing.Optional[bool]

        sort_by : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerJobModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getjobs(
                include_orphaned_runtime_state=True,
                skip=1,
                take=1,
                sort_descending=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getjobs(
            include_orphaned_runtime_state=include_orphaned_runtime_state,
            skip=skip,
            take=take,
            sort_descending=sort_descending,
            job_name=job_name,
            group=group,
            module=module,
            enabled=enabled,
            paused=paused,
            sort_by=sort_by,
            request_options=request_options,
        )
        return _response.data

    async def gettriggers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerTriggerModel:
        """
        Retrieves job triggers with paging, filtering, and sorting.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerTriggerModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.gettriggers()


        asyncio.run(main())
        """
        _response = await self._raw_client.gettriggers(request_options=request_options)
        return _response.data

    async def getrecurringtriggers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerRecurringTriggerModel:
        """
        Retrieves recurring job triggers with paging, filtering, and sorting.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerRecurringTriggerModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getrecurringtriggers()


        asyncio.run(main())
        """
        _response = await self._raw_client.getrecurringtriggers(request_options=request_options)
        return _response.data

    async def getoccurrences(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerOccurrenceModel:
        """
        Retrieves materialized job occurrences with paging, filtering, and sorting.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerOccurrenceModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getoccurrences()


        asyncio.run(main())
        """
        _response = await self._raw_client.getoccurrences(request_options=request_options)
        return _response.data

    async def purgeoccurrences(
        self,
        *,
        dry_run: bool,
        batch_size: int,
        older_than: typing.Optional[dt.datetime] = None,
        statuses: typing.Optional[typing.Union[JobOccurrenceStatus, typing.Sequence[JobOccurrenceStatus]]] = None,
        job_name: typing.Optional[str] = None,
        trigger_name: typing.Optional[str] = None,
        is_archived: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> JobMaintenanceReport:
        """
        Purges retained terminal occurrences by age and optional status, job, trigger, and archive filters.

        Parameters
        ----------
        dry_run : bool

        batch_size : int

        older_than : typing.Optional[dt.datetime]

        statuses : typing.Optional[typing.Union[JobOccurrenceStatus, typing.Sequence[JobOccurrenceStatus]]]

        job_name : typing.Optional[str]

        trigger_name : typing.Optional[str]

        is_archived : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobMaintenanceReport
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.purgeoccurrences(
                dry_run=True,
                batch_size=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.purgeoccurrences(
            dry_run=dry_run,
            batch_size=batch_size,
            older_than=older_than,
            statuses=statuses,
            job_name=job_name,
            trigger_name=trigger_name,
            is_archived=is_archived,
            request_options=request_options,
        )
        return _response.data

    async def getretries(
        self,
        *,
        skip: int,
        take: int,
        sort_descending: bool,
        job_name: typing.Optional[str] = None,
        trigger_name: typing.Optional[str] = None,
        correlation_id: typing.Optional[str] = None,
        scheduler_instance_id: typing.Optional[str] = None,
        has_remaining_attempts: typing.Optional[bool] = None,
        sort_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultPagedOfJobSchedulerRetryModel:
        """
        Retrieves retry-scheduled or retryable occurrences.

        Parameters
        ----------
        skip : int

        take : int

        sort_descending : bool

        job_name : typing.Optional[str]

        trigger_name : typing.Optional[str]

        correlation_id : typing.Optional[str]

        scheduler_instance_id : typing.Optional[str]

        has_remaining_attempts : typing.Optional[bool]

        sort_by : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerRetryModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getretries(
                skip=1,
                take=1,
                sort_descending=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getretries(
            skip=skip,
            take=take,
            sort_descending=sort_descending,
            job_name=job_name,
            trigger_name=trigger_name,
            correlation_id=correlation_id,
            scheduler_instance_id=scheduler_instance_id,
            has_remaining_attempts=has_remaining_attempts,
            sort_by=sort_by,
            request_options=request_options,
        )
        return _response.data

    async def getdependencies(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerDependencyModel:
        """
        Retrieves persisted occurrence dependency links with prerequisite and dependent state.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerDependencyModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getdependencies()


        asyncio.run(main())
        """
        _response = await self._raw_client.getdependencies(request_options=request_options)
        return _response.data

    async def getexecutions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerExecutionModel:
        """
        Retrieves execution attempts with paging, filtering, and sorting.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerExecutionModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getexecutions()


        asyncio.run(main())
        """
        _response = await self._raw_client.getexecutions(request_options=request_options)
        return _response.data

    async def gethistory(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerExecutionHistoryModel:
        """
        Retrieves retained execution history with paging, filtering, and sorting.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerExecutionHistoryModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.gethistory()


        asyncio.run(main())
        """
        _response = await self._raw_client.gethistory(request_options=request_options)
        return _response.data

    async def getleases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerLeaseModel:
        """
        Retrieves active and expired occurrence lease diagnostics.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerLeaseModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getleases()


        asyncio.run(main())
        """
        _response = await self._raw_client.getleases(request_options=request_options)
        return _response.data

    async def getservers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerServerModel:
        """
        Retrieves observed scheduler server instances.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerServerModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getservers()


        asyncio.run(main())
        """
        _response = await self._raw_client.getservers(request_options=request_options)
        return _response.data

    async def getmetrics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultOfJobSchedulerMetricsModel:
        """
        Retrieves aggregate jobs metrics for operational monitoring.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobSchedulerMetricsModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.getmetrics()


        asyncio.run(main())
        """
        _response = await self._raw_client.getmetrics(request_options=request_options)
        return _response.data

    async def list_recurring_jobs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerRecurringTriggerModel:
        """
        Retrieves recurring job triggers using the spec-shaped operational route.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerRecurringTriggerModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.list_recurring_jobs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_recurring_jobs(request_options=request_options)
        return _response.data

    async def get_recurring_trigger_details(
        self, job_name: str, trigger_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobSchedulerRecurringTriggerModel:
        """
        Retrieves a single recurring trigger using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerRecurringTriggerModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.get_recurring_trigger_details(
                job_name="jobName",
                trigger_name="triggerName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_recurring_trigger_details(
            job_name, trigger_name, request_options=request_options
        )
        return _response.data

    async def list_job_triggers(
        self, job_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResultPagedOfJobSchedulerTriggerModel:
        """
        Retrieves triggers for a specific job using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultPagedOfJobSchedulerTriggerModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.list_job_triggers(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_job_triggers(job_name, request_options=request_options)
        return _response.data

    async def get_trigger_details(
        self, job_name: str, trigger_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobSchedulerTriggerModel:
        """
        Retrieves a single trigger using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerTriggerModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.get_trigger_details(
                job_name="jobName",
                trigger_name="triggerName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_trigger_details(job_name, trigger_name, request_options=request_options)
        return _response.data

    async def get_job_details(
        self, job_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> JobSchedulerJobModel:
        """
        Retrieves a single registered job definition with operational state using the spec-shaped route.

        Parameters
        ----------
        job_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        JobSchedulerJobModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.get_job_details(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_job_details(job_name, request_options=request_options)
        return _response.data

    async def dispatch_a_job(
        self,
        job_name: str,
        *,
        data: typing.Optional[typing.Any] = OMIT,
        options: typing.Optional[JobDispatchOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResultOfJobDispatchResult:
        """
        Dispatches a registered job using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        data : typing.Optional[typing.Any]

        options : typing.Optional[JobDispatchOptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResultOfJobDispatchResult
            Accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.dispatch_a_job(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dispatch_a_job(
            job_name, data=data, options=options, request_options=request_options
        )
        return _response.data

    async def enable_a_job(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Enables a registered job using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.enable_a_job(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_a_job(job_name, reason=reason, request_options=request_options)
        return _response.data

    async def disable_a_job(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Disables a registered job using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.disable_a_job(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_a_job(job_name, reason=reason, request_options=request_options)
        return _response.data

    async def pause_a_job(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Pauses a registered job using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.pause_a_job(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pause_a_job(job_name, reason=reason, request_options=request_options)
        return _response.data

    async def resume_a_job(
        self,
        job_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Resumes a previously paused job using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.resume_a_job(
                job_name="jobName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resume_a_job(job_name, reason=reason, request_options=request_options)
        return _response.data

    async def pause_a_trigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Pauses a registered trigger using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.pause_a_trigger(
                job_name="jobName",
                trigger_name="triggerName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pause_a_trigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    async def resume_a_trigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Resumes a previously paused trigger using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.resume_a_trigger(
                job_name="jobName",
                trigger_name="triggerName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resume_a_trigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    async def enable_a_trigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Enables a registered trigger using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.enable_a_trigger(
                job_name="jobName",
                trigger_name="triggerName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_a_trigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data

    async def disable_a_trigger(
        self,
        job_name: str,
        trigger_name: str,
        *,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Disables a registered trigger using the spec-shaped operational route.

        Parameters
        ----------
        job_name : str

        trigger_name : str

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_jobs.disable_a_trigger(
                job_name="jobName",
                trigger_name="triggerName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_a_trigger(
            job_name, trigger_name, reason=reason, request_options=request_options
        )
        return _response.data
