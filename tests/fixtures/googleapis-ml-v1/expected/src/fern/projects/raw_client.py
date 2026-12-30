

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.google_api_http_body import GoogleApiHttpBody
from ..types.google_cloud_ml_v1accelerator_config import GoogleCloudMlV1AcceleratorConfig
from ..types.google_cloud_ml_v1auto_scaling import GoogleCloudMlV1AutoScaling
from ..types.google_cloud_ml_v1container_spec import GoogleCloudMlV1ContainerSpec
from ..types.google_cloud_ml_v1explanation_config import GoogleCloudMlV1ExplanationConfig
from ..types.google_cloud_ml_v1get_config_response import GoogleCloudMlV1GetConfigResponse
from ..types.google_cloud_ml_v1job import GoogleCloudMlV1Job
from ..types.google_cloud_ml_v1job_state import GoogleCloudMlV1JobState
from ..types.google_cloud_ml_v1list_jobs_response import GoogleCloudMlV1ListJobsResponse
from ..types.google_cloud_ml_v1list_locations_response import GoogleCloudMlV1ListLocationsResponse
from ..types.google_cloud_ml_v1list_models_response import GoogleCloudMlV1ListModelsResponse
from ..types.google_cloud_ml_v1list_optimal_trials_response import GoogleCloudMlV1ListOptimalTrialsResponse
from ..types.google_cloud_ml_v1list_studies_response import GoogleCloudMlV1ListStudiesResponse
from ..types.google_cloud_ml_v1list_trials_response import GoogleCloudMlV1ListTrialsResponse
from ..types.google_cloud_ml_v1list_versions_response import GoogleCloudMlV1ListVersionsResponse
from ..types.google_cloud_ml_v1manual_scaling import GoogleCloudMlV1ManualScaling
from ..types.google_cloud_ml_v1measurement import GoogleCloudMlV1Measurement
from ..types.google_cloud_ml_v1model import GoogleCloudMlV1Model
from ..types.google_cloud_ml_v1prediction_input import GoogleCloudMlV1PredictionInput
from ..types.google_cloud_ml_v1prediction_output import GoogleCloudMlV1PredictionOutput
from ..types.google_cloud_ml_v1request_logging_config import GoogleCloudMlV1RequestLoggingConfig
from ..types.google_cloud_ml_v1route_map import GoogleCloudMlV1RouteMap
from ..types.google_cloud_ml_v1study import GoogleCloudMlV1Study
from ..types.google_cloud_ml_v1study_config import GoogleCloudMlV1StudyConfig
from ..types.google_cloud_ml_v1study_state import GoogleCloudMlV1StudyState
from ..types.google_cloud_ml_v1training_input import GoogleCloudMlV1TrainingInput
from ..types.google_cloud_ml_v1training_output import GoogleCloudMlV1TrainingOutput
from ..types.google_cloud_ml_v1trial import GoogleCloudMlV1Trial
from ..types.google_cloud_ml_v1trial_parameter import GoogleCloudMlV1TrialParameter
from ..types.google_cloud_ml_v1trial_state import GoogleCloudMlV1TrialState
from ..types.google_cloud_ml_v1version import GoogleCloudMlV1Version
from ..types.google_cloud_ml_v1version_framework import GoogleCloudMlV1VersionFramework
from ..types.google_cloud_ml_v1version_state import GoogleCloudMlV1VersionState
from ..types.google_iam_v1policy import GoogleIamV1Policy
from ..types.google_iam_v1test_iam_permissions_response import GoogleIamV1TestIamPermissionsResponse
from ..types.google_longrunning_list_operations_response import GoogleLongrunningListOperationsResponse
from ..types.google_longrunning_operation import GoogleLongrunningOperation
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from .types.ml_projects_explain_request_alt import MlProjectsExplainRequestAlt
from .types.ml_projects_explain_request_xgafv import MlProjectsExplainRequestXgafv
from .types.ml_projects_get_config_request_alt import MlProjectsGetConfigRequestAlt
from .types.ml_projects_get_config_request_xgafv import MlProjectsGetConfigRequestXgafv
from .types.ml_projects_jobs_create_request_alt import MlProjectsJobsCreateRequestAlt
from .types.ml_projects_jobs_create_request_xgafv import MlProjectsJobsCreateRequestXgafv
from .types.ml_projects_jobs_list_request_alt import MlProjectsJobsListRequestAlt
from .types.ml_projects_jobs_list_request_xgafv import MlProjectsJobsListRequestXgafv
from .types.ml_projects_locations_list_request_alt import MlProjectsLocationsListRequestAlt
from .types.ml_projects_locations_list_request_xgafv import MlProjectsLocationsListRequestXgafv
from .types.ml_projects_locations_studies_create_request_alt import MlProjectsLocationsStudiesCreateRequestAlt
from .types.ml_projects_locations_studies_create_request_xgafv import MlProjectsLocationsStudiesCreateRequestXgafv
from .types.ml_projects_locations_studies_list_request_alt import MlProjectsLocationsStudiesListRequestAlt
from .types.ml_projects_locations_studies_list_request_xgafv import MlProjectsLocationsStudiesListRequestXgafv
from .types.ml_projects_locations_studies_trials_add_measurement_request_alt import (
    MlProjectsLocationsStudiesTrialsAddMeasurementRequestAlt,
)
from .types.ml_projects_locations_studies_trials_add_measurement_request_xgafv import (
    MlProjectsLocationsStudiesTrialsAddMeasurementRequestXgafv,
)
from .types.ml_projects_locations_studies_trials_check_early_stopping_state_request_alt import (
    MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestAlt,
)
from .types.ml_projects_locations_studies_trials_check_early_stopping_state_request_xgafv import (
    MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestXgafv,
)
from .types.ml_projects_locations_studies_trials_complete_request_alt import (
    MlProjectsLocationsStudiesTrialsCompleteRequestAlt,
)
from .types.ml_projects_locations_studies_trials_complete_request_xgafv import (
    MlProjectsLocationsStudiesTrialsCompleteRequestXgafv,
)
from .types.ml_projects_locations_studies_trials_create_request_alt import (
    MlProjectsLocationsStudiesTrialsCreateRequestAlt,
)
from .types.ml_projects_locations_studies_trials_create_request_xgafv import (
    MlProjectsLocationsStudiesTrialsCreateRequestXgafv,
)
from .types.ml_projects_locations_studies_trials_list_optimal_trials_request_alt import (
    MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestAlt,
)
from .types.ml_projects_locations_studies_trials_list_optimal_trials_request_xgafv import (
    MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestXgafv,
)
from .types.ml_projects_locations_studies_trials_list_request_alt import MlProjectsLocationsStudiesTrialsListRequestAlt
from .types.ml_projects_locations_studies_trials_list_request_xgafv import (
    MlProjectsLocationsStudiesTrialsListRequestXgafv,
)
from .types.ml_projects_locations_studies_trials_stop_request_alt import MlProjectsLocationsStudiesTrialsStopRequestAlt
from .types.ml_projects_locations_studies_trials_stop_request_xgafv import (
    MlProjectsLocationsStudiesTrialsStopRequestXgafv,
)
from .types.ml_projects_locations_studies_trials_suggest_request_alt import (
    MlProjectsLocationsStudiesTrialsSuggestRequestAlt,
)
from .types.ml_projects_locations_studies_trials_suggest_request_xgafv import (
    MlProjectsLocationsStudiesTrialsSuggestRequestXgafv,
)
from .types.ml_projects_models_create_request_alt import MlProjectsModelsCreateRequestAlt
from .types.ml_projects_models_create_request_xgafv import MlProjectsModelsCreateRequestXgafv
from .types.ml_projects_models_get_iam_policy_request_alt import MlProjectsModelsGetIamPolicyRequestAlt
from .types.ml_projects_models_get_iam_policy_request_xgafv import MlProjectsModelsGetIamPolicyRequestXgafv
from .types.ml_projects_models_list_request_alt import MlProjectsModelsListRequestAlt
from .types.ml_projects_models_list_request_xgafv import MlProjectsModelsListRequestXgafv
from .types.ml_projects_models_set_iam_policy_request_alt import MlProjectsModelsSetIamPolicyRequestAlt
from .types.ml_projects_models_set_iam_policy_request_xgafv import MlProjectsModelsSetIamPolicyRequestXgafv
from .types.ml_projects_models_test_iam_permissions_request_alt import MlProjectsModelsTestIamPermissionsRequestAlt
from .types.ml_projects_models_test_iam_permissions_request_xgafv import MlProjectsModelsTestIamPermissionsRequestXgafv
from .types.ml_projects_models_versions_create_request_alt import MlProjectsModelsVersionsCreateRequestAlt
from .types.ml_projects_models_versions_create_request_xgafv import MlProjectsModelsVersionsCreateRequestXgafv
from .types.ml_projects_models_versions_delete_request_alt import MlProjectsModelsVersionsDeleteRequestAlt
from .types.ml_projects_models_versions_delete_request_xgafv import MlProjectsModelsVersionsDeleteRequestXgafv
from .types.ml_projects_models_versions_list_request_alt import MlProjectsModelsVersionsListRequestAlt
from .types.ml_projects_models_versions_list_request_xgafv import MlProjectsModelsVersionsListRequestXgafv
from .types.ml_projects_models_versions_patch_request_alt import MlProjectsModelsVersionsPatchRequestAlt
from .types.ml_projects_models_versions_patch_request_xgafv import MlProjectsModelsVersionsPatchRequestXgafv
from .types.ml_projects_models_versions_set_default_request_alt import MlProjectsModelsVersionsSetDefaultRequestAlt
from .types.ml_projects_models_versions_set_default_request_xgafv import MlProjectsModelsVersionsSetDefaultRequestXgafv
from .types.ml_projects_operations_cancel_request_alt import MlProjectsOperationsCancelRequestAlt
from .types.ml_projects_operations_cancel_request_xgafv import MlProjectsOperationsCancelRequestXgafv
from .types.ml_projects_operations_get_request_alt import MlProjectsOperationsGetRequestAlt
from .types.ml_projects_operations_get_request_xgafv import MlProjectsOperationsGetRequestXgafv
from .types.ml_projects_operations_list_request_alt import MlProjectsOperationsListRequestAlt
from .types.ml_projects_operations_list_request_xgafv import MlProjectsOperationsListRequestXgafv
from .types.ml_projects_predict_request_alt import MlProjectsPredictRequestAlt
from .types.ml_projects_predict_request_xgafv import MlProjectsPredictRequestXgafv
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawProjectsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def ml_projects_operations_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsOperationsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsOperationsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleLongrunningOperation]:
        """
        Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.

        Parameters
        ----------
        name : str
            The name of the operation resource.

        xgafv : typing.Optional[MlProjectsOperationsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsOperationsGetRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_models_versions_delete(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsVersionsDeleteRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsVersionsDeleteRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleLongrunningOperation]:
        """
        Deletes a model version. Each model can have multiple versions deployed and in use at any given time. Use this method to remove a single version. Note: You cannot delete the version that is set as the default version of the model unless it is the only remaining version.

        Parameters
        ----------
        name : str
            Required. The name of the version. You can get the names of all the versions of a model by calling projects.models.versions.list.

        xgafv : typing.Optional[MlProjectsModelsVersionsDeleteRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsVersionsDeleteRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}",
            method="DELETE",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_models_versions_patch(
        self,
        name_: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsVersionsPatchRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsVersionsPatchRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        update_mask: typing.Optional[str] = None,
        accelerator_config: typing.Optional[GoogleCloudMlV1AcceleratorConfig] = OMIT,
        auto_scaling: typing.Optional[GoogleCloudMlV1AutoScaling] = OMIT,
        container: typing.Optional[GoogleCloudMlV1ContainerSpec] = OMIT,
        create_time: typing.Optional[str] = OMIT,
        deployment_uri: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        explanation_config: typing.Optional[GoogleCloudMlV1ExplanationConfig] = OMIT,
        framework: typing.Optional[GoogleCloudMlV1VersionFramework] = OMIT,
        is_default: typing.Optional[bool] = OMIT,
        labels: typing.Optional[typing.Dict[str, str]] = OMIT,
        last_migration_model_id: typing.Optional[str] = OMIT,
        last_migration_time: typing.Optional[str] = OMIT,
        last_use_time: typing.Optional[str] = OMIT,
        machine_type: typing.Optional[str] = OMIT,
        manual_scaling: typing.Optional[GoogleCloudMlV1ManualScaling] = OMIT,
        name: typing.Optional[str] = OMIT,
        package_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        prediction_class: typing.Optional[str] = OMIT,
        python_version: typing.Optional[str] = OMIT,
        request_logging_config: typing.Optional[GoogleCloudMlV1RequestLoggingConfig] = OMIT,
        routes: typing.Optional[GoogleCloudMlV1RouteMap] = OMIT,
        runtime_version: typing.Optional[str] = OMIT,
        service_account: typing.Optional[str] = OMIT,
        state: typing.Optional[GoogleCloudMlV1VersionState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleLongrunningOperation]:
        """
        Updates the specified Version resource. Currently the only update-able fields are `description`, `requestLoggingConfig`, `autoScaling.minNodes`, and `manualScaling.nodes`.

        Parameters
        ----------
        name_ : str
            Required. The name of the model.

        xgafv : typing.Optional[MlProjectsModelsVersionsPatchRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsVersionsPatchRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        update_mask : typing.Optional[str]
            Required. Specifies the path, relative to `Version`, of the field to update. Must be present and non-empty. For example, to change the description of a version to "foo", the `update_mask` parameter would be specified as `description`, and the `PATCH` request body would specify the new value, as follows: ``` { "description": "foo" } ``` Currently the only supported update mask fields are `description`, `requestLoggingConfig`, `autoScaling.minNodes`, and `manualScaling.nodes`. However, you can only update `manualScaling.nodes` if the version uses a [Compute Engine (N1) machine type](/ml-engine/docs/machine-types-online-prediction).

        accelerator_config : typing.Optional[GoogleCloudMlV1AcceleratorConfig]
            Optional. Accelerator config for using GPUs for online prediction (beta). Only specify this field if you have specified a Compute Engine (N1) machine type in the `machineType` field. Learn more about [using GPUs for online prediction](/ml-engine/docs/machine-types-online-prediction#gpus).

        auto_scaling : typing.Optional[GoogleCloudMlV1AutoScaling]
            Automatically scale the number of nodes used to serve the model in response to increases and decreases in traffic. Care should be taken to ramp up traffic according to the model's ability to scale or you will start seeing increases in latency and 429 response codes.

        container : typing.Optional[GoogleCloudMlV1ContainerSpec]
            Optional. Specifies a custom container to use for serving predictions. If you specify this field, then `machineType` is required. If you specify this field, then `deploymentUri` is optional. If you specify this field, then you must not specify `runtimeVersion`, `packageUris`, `framework`, `pythonVersion`, or `predictionClass`.

        create_time : typing.Optional[str]
            Output only. The time the version was created.

        deployment_uri : typing.Optional[str]
            The Cloud Storage URI of a directory containing trained model artifacts to be used to create the model version. See the [guide to deploying models](/ai-platform/prediction/docs/deploying-models) for more information. The total number of files under this directory must not exceed 1000. During projects.models.versions.create, AI Platform Prediction copies all files from the specified directory to a location managed by the service. From then on, AI Platform Prediction uses these copies of the model artifacts to serve predictions, not the original files in Cloud Storage, so this location is useful only as a historical record. If you specify container, then this field is optional. Otherwise, it is required. Learn [how to use this field with a custom container](/ai-platform/prediction/docs/custom-container-requirements#artifacts).

        description : typing.Optional[str]
            Optional. The description specified for the version when it was created.

        error_message : typing.Optional[str]
            Output only. The details of a failure or a cancellation.

        etag : typing.Optional[str]
            `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a model from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform model updates in order to avoid race conditions: An `etag` is returned in the response to `GetVersion`, and systems are expected to put that etag in the request to `UpdateVersion` to ensure that their change will be applied to the model as intended.

        explanation_config : typing.Optional[GoogleCloudMlV1ExplanationConfig]
            Optional. Configures explainability features on the model's version. Some explanation features require additional metadata to be loaded as part of the model payload.

        framework : typing.Optional[GoogleCloudMlV1VersionFramework]
            Optional. The machine learning framework AI Platform uses to train this version of the model. Valid values are `TENSORFLOW`, `SCIKIT_LEARN`, `XGBOOST`. If you do not specify a framework, AI Platform will analyze files in the deployment_uri to determine a framework. If you choose `SCIKIT_LEARN` or `XGBOOST`, you must also set the runtime version of the model to 1.4 or greater. Do **not** specify a framework if you're deploying a [custom prediction routine](/ai-platform/prediction/docs/custom-prediction-routines) or if you're using a [custom container](/ai-platform/prediction/docs/use-custom-container).

        is_default : typing.Optional[bool]
            Output only. If true, this version will be used to handle prediction requests that do not specify a version. You can change the default version by calling projects.methods.versions.setDefault.

        labels : typing.Optional[typing.Dict[str, str]]
            Optional. One or more labels that you can add, to organize your model versions. Each label is a key-value pair, where both the key and the value are arbitrary strings that you supply. For more information, see the documentation on using labels. Note that this field is not updatable for mls1* models.

        last_migration_model_id : typing.Optional[str]
            Output only. The [AI Platform (Unified) `Model`](https://cloud.google.com/ai-platform-unified/docs/reference/rest/v1beta1/projects.locations.models) ID for the last [model migration](https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified).

        last_migration_time : typing.Optional[str]
            Output only. The last time this version was successfully [migrated to AI Platform (Unified)](https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified).

        last_use_time : typing.Optional[str]
            Output only. The time the version was last used for prediction.

        machine_type : typing.Optional[str]
            Optional. The type of machine on which to serve the model. Currently only applies to online prediction service. To learn about valid values for this field, read [Choosing a machine type for online prediction](/ai-platform/prediction/docs/machine-types-online-prediction). If this field is not specified and you are using a [regional endpoint](/ai-platform/prediction/docs/regional-endpoints), then the machine type defaults to `n1-standard-2`. If this field is not specified and you are using the global endpoint (`ml.googleapis.com`), then the machine type defaults to `mls1-c1-m2`.

        manual_scaling : typing.Optional[GoogleCloudMlV1ManualScaling]
            Manually select the number of nodes to use for serving the model. You should generally use `auto_scaling` with an appropriate `min_nodes` instead, but this option is available if you want more predictable billing. Beware that latency and error rates will increase if the traffic exceeds that capability of the system to serve it based on the selected number of nodes.

        name : typing.Optional[str]
            Required. The name specified for the version when it was created. The version name must be unique within the model it is created in.

        package_uris : typing.Optional[typing.Sequence[str]]
            Optional. Cloud Storage paths (`gs://…`) of packages for [custom prediction routines](/ml-engine/docs/tensorflow/custom-prediction-routines) or [scikit-learn pipelines with custom code](/ml-engine/docs/scikit/exporting-for-prediction#custom-pipeline-code). For a custom prediction routine, one of these packages must contain your Predictor class (see [`predictionClass`](#Version.FIELDS.prediction_class)). Additionally, include any dependencies used by your Predictor or scikit-learn pipeline uses that are not already included in your selected [runtime version](/ml-engine/docs/tensorflow/runtime-version-list). If you specify this field, you must also set [`runtimeVersion`](#Version.FIELDS.runtime_version) to 1.4 or greater.

        prediction_class : typing.Optional[str]
            Optional. The fully qualified name (module_name.class_name) of a class that implements the Predictor interface described in this reference field. The module containing this class should be included in a package provided to the [`packageUris` field](#Version.FIELDS.package_uris). Specify this field if and only if you are deploying a [custom prediction routine (beta)](/ml-engine/docs/tensorflow/custom-prediction-routines). If you specify this field, you must set [`runtimeVersion`](#Version.FIELDS.runtime_version) to 1.4 or greater and you must set `machineType` to a [legacy (MLS1) machine type](/ml-engine/docs/machine-types-online-prediction). The following code sample provides the Predictor interface: class Predictor(object): \"""Interface for constructing custom predictors.\""" def predict(self, instances, **kwargs): \"""Performs custom prediction. Instances are the decoded values from the request. They have already been deserialized from JSON. Args: instances: A list of prediction input instances. **kwargs: A dictionary of keyword args provided as additional fields on the predict request body. Returns: A list of outputs containing the prediction results. This list must be JSON serializable. \""" raise NotImplementedError() @classmethod def from_path(cls, model_dir): \"""Creates an instance of Predictor using the given path. Loading of the predictor should be done in this method. Args: model_dir: The local directory that contains the exported model file along with any additional files uploaded when creating the version resource. Returns: An instance implementing this Predictor class. \""" raise NotImplementedError() Learn more about [the Predictor interface and custom prediction routines](/ml-engine/docs/tensorflow/custom-prediction-routines).

        python_version : typing.Optional[str]
            Required. The version of Python used in prediction. The following Python versions are available: * Python '3.7' is available when `runtime_version` is set to '1.15' or later. * Python '3.5' is available when `runtime_version` is set to a version from '1.4' to '1.14'. * Python '2.7' is available when `runtime_version` is set to '1.15' or earlier. Read more about the Python versions available for [each runtime version](/ml-engine/docs/runtime-version-list).

        request_logging_config : typing.Optional[GoogleCloudMlV1RequestLoggingConfig]
            Optional. *Only* specify this field in a projects.models.versions.patch request. Specifying it in a projects.models.versions.create request has no effect. Configures the request-response pair logging on predictions from this Version.

        routes : typing.Optional[GoogleCloudMlV1RouteMap]
            Optional. Specifies paths on a custom container's HTTP server where AI Platform Prediction sends certain requests. If you specify this field, then you must also specify the `container` field. If you specify the `container` field and do not specify this field, it defaults to the following: ```json { "predict": "/v1/models/MODEL/versions/VERSION:predict", "health": "/v1/models/MODEL/versions/VERSION" } ``` See RouteMap for more details about these default values.

        runtime_version : typing.Optional[str]
            Required. The AI Platform runtime version to use for this deployment. For more information, see the [runtime version list](/ml-engine/docs/runtime-version-list) and [how to manage runtime versions](/ml-engine/docs/versioning).

        service_account : typing.Optional[str]
            Optional. Specifies the service account for resource access control. If you specify this field, then you must also specify either the `containerSpec` or the `predictionClass` field. Learn more about [using a custom service account](/ai-platform/prediction/docs/custom-service-account).

        state : typing.Optional[GoogleCloudMlV1VersionState]
            Output only. The state of a version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name_)}",
            method="PATCH",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "updateMask": update_mask,
            },
            json={
                "acceleratorConfig": convert_and_respect_annotation_metadata(
                    object_=accelerator_config, annotation=GoogleCloudMlV1AcceleratorConfig, direction="write"
                ),
                "autoScaling": convert_and_respect_annotation_metadata(
                    object_=auto_scaling, annotation=GoogleCloudMlV1AutoScaling, direction="write"
                ),
                "container": convert_and_respect_annotation_metadata(
                    object_=container, annotation=GoogleCloudMlV1ContainerSpec, direction="write"
                ),
                "createTime": create_time,
                "deploymentUri": deployment_uri,
                "description": description,
                "errorMessage": error_message,
                "etag": etag,
                "explanationConfig": convert_and_respect_annotation_metadata(
                    object_=explanation_config, annotation=GoogleCloudMlV1ExplanationConfig, direction="write"
                ),
                "framework": framework,
                "isDefault": is_default,
                "labels": labels,
                "lastMigrationModelId": last_migration_model_id,
                "lastMigrationTime": last_migration_time,
                "lastUseTime": last_use_time,
                "machineType": machine_type,
                "manualScaling": convert_and_respect_annotation_metadata(
                    object_=manual_scaling, annotation=GoogleCloudMlV1ManualScaling, direction="write"
                ),
                "name": name,
                "packageUris": package_uris,
                "predictionClass": prediction_class,
                "pythonVersion": python_version,
                "requestLoggingConfig": convert_and_respect_annotation_metadata(
                    object_=request_logging_config, annotation=GoogleCloudMlV1RequestLoggingConfig, direction="write"
                ),
                "routes": convert_and_respect_annotation_metadata(
                    object_=routes, annotation=GoogleCloudMlV1RouteMap, direction="write"
                ),
                "runtimeVersion": runtime_version,
                "serviceAccount": service_account,
                "state": state,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_operations_list(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsOperationsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsOperationsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleLongrunningListOperationsResponse]:
        """
        Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.

        Parameters
        ----------
        name : str
            The name of the operation's parent resource.

        xgafv : typing.Optional[MlProjectsOperationsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsOperationsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        filter : typing.Optional[str]
            The standard list filter.

        page_size : typing.Optional[int]
            The standard list page size.

        page_token : typing.Optional[str]
            The standard list page token.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleLongrunningListOperationsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}/operations",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "filter": filter,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningListOperationsResponse,
                    parse_obj_as(
                        type_=GoogleLongrunningListOperationsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_locations_studies_trials_add_measurement(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsAddMeasurementRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsAddMeasurementRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        measurement: typing.Optional[GoogleCloudMlV1Measurement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1Trial]:
        """
        Adds a measurement of the objective metrics to a trial. This measurement is assumed to have been taken before the trial is complete.

        Parameters
        ----------
        name : str
            Required. The trial name.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsAddMeasurementRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsAddMeasurementRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        measurement : typing.Optional[GoogleCloudMlV1Measurement]
            Required. The measurement to be added to a trial.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1Trial]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:addMeasurement",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "measurement": convert_and_respect_annotation_metadata(
                    object_=measurement, annotation=GoogleCloudMlV1Measurement, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Trial,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Trial,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_operations_cancel(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsOperationsCancelRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsOperationsCancelRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleProtobufEmpty]:
        """
        Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`.

        Parameters
        ----------
        name : str
            The name of the operation resource to be cancelled.

        xgafv : typing.Optional[MlProjectsOperationsCancelRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsOperationsCancelRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleProtobufEmpty]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:cancel",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_locations_studies_trials_check_early_stopping_state(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleLongrunningOperation]:
        """
        Checks whether a trial should stop or not. Returns a long-running operation. When the operation is successful, it will contain a CheckTrialEarlyStoppingStateResponse.

        Parameters
        ----------
        name : str
            Required. The trial name.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:checkEarlyStoppingState",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_locations_studies_trials_complete(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsCompleteRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsCompleteRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        final_measurement: typing.Optional[GoogleCloudMlV1Measurement] = OMIT,
        infeasible_reason: typing.Optional[str] = OMIT,
        trial_infeasible: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1Trial]:
        """
        Marks a trial as complete.

        Parameters
        ----------
        name : str
            Required. The trial name.metat

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsCompleteRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsCompleteRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        final_measurement : typing.Optional[GoogleCloudMlV1Measurement]
            Optional. If provided, it will be used as the completed trial's final_measurement; Otherwise, the service will auto-select a previously reported measurement as the final-measurement

        infeasible_reason : typing.Optional[str]
            Optional. A human readable reason why the trial was infeasible. This should only be provided if `trial_infeasible` is true.

        trial_infeasible : typing.Optional[bool]
            Optional. True if the trial cannot be run with the given Parameter, and final_measurement will be ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1Trial]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:complete",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "finalMeasurement": convert_and_respect_annotation_metadata(
                    object_=final_measurement, annotation=GoogleCloudMlV1Measurement, direction="write"
                ),
                "infeasibleReason": infeasible_reason,
                "trialInfeasible": trial_infeasible,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Trial,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Trial,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_explain(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsExplainRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsExplainRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        http_body: typing.Optional[GoogleApiHttpBody] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleApiHttpBody]:
        """
        Performs explanation on the data in the request. {% dynamic include "/ai-platform/includes/___explain-request" %}

        Parameters
        ----------
        name : str
            Required. The resource name of a model or a version. Authorization: requires the `predict` permission on the specified resource.

        xgafv : typing.Optional[MlProjectsExplainRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsExplainRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        http_body : typing.Optional[GoogleApiHttpBody]
            Required. The explanation request body.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleApiHttpBody]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:explain",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "httpBody": convert_and_respect_annotation_metadata(
                    object_=http_body, annotation=GoogleApiHttpBody, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleApiHttpBody,
                    parse_obj_as(
                        type_=GoogleApiHttpBody,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_get_config(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsGetConfigRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsGetConfigRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1GetConfigResponse]:
        """
        Get the service account information associated with your project. You need this information in order to grant the service account permissions for the Google Cloud Storage location where you put your model training code for training the model with Google Cloud Machine Learning.

        Parameters
        ----------
        name : str
            Required. The project name.

        xgafv : typing.Optional[MlProjectsGetConfigRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsGetConfigRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1GetConfigResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:getConfig",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1GetConfigResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1GetConfigResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_predict(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsPredictRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsPredictRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        http_body: typing.Optional[GoogleApiHttpBody] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleApiHttpBody]:
        """
        Performs online prediction on the data in the request. {% dynamic include "/ai-platform/includes/___predict-request" %}

        Parameters
        ----------
        name : str
            Required. The resource name of a model or a version. Authorization: requires the `predict` permission on the specified resource.

        xgafv : typing.Optional[MlProjectsPredictRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsPredictRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        http_body : typing.Optional[GoogleApiHttpBody]
             Required. The prediction request body. Refer to the [request body details section](#request-body-details) for more information on how to structure your request.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleApiHttpBody]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:predict",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "httpBody": convert_and_respect_annotation_metadata(
                    object_=http_body, annotation=GoogleApiHttpBody, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleApiHttpBody,
                    parse_obj_as(
                        type_=GoogleApiHttpBody,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_models_versions_set_default(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsVersionsSetDefaultRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsVersionsSetDefaultRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1Version]:
        """
        Designates a version to be the default for the model. The default version is used for prediction requests made against the model that don't specify a version. The first version to be created for a model is automatically set as the default. You must make any subsequent changes to the default version setting manually using this method.

        Parameters
        ----------
        name : str
            Required. The name of the version to make the default for the model. You can get the names of all the versions of a model by calling projects.models.versions.list.

        xgafv : typing.Optional[MlProjectsModelsVersionsSetDefaultRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsVersionsSetDefaultRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1Version]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:setDefault",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Version,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Version,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_locations_studies_trials_stop(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsStopRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsStopRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1Trial]:
        """
        Stops a trial.

        Parameters
        ----------
        name : str
            Required. The trial name.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsStopRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsStopRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1Trial]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:stop",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Trial,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Trial,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_jobs_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsJobsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsJobsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1ListJobsResponse]:
        """
        Lists the jobs in the project. If there are no jobs that match the request parameters, the list request returns an empty response body: {}.

        Parameters
        ----------
        parent : str
            Required. The name of the project for which to list jobs.

        xgafv : typing.Optional[MlProjectsJobsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsJobsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        filter : typing.Optional[str]
            Optional. Specifies the subset of jobs to retrieve. You can filter on the value of one or more attributes of the job object. For example, retrieve jobs with a job identifier that starts with 'census': gcloud ai-platform jobs list --filter='jobId:census*' List all failed jobs with names that start with 'rnn': gcloud ai-platform jobs list --filter='jobId:rnn* AND state:FAILED' For more examples, see the guide to monitoring jobs.

        page_size : typing.Optional[int]
            Optional. The number of jobs to retrieve per "page" of results. If there are more remaining results than this number, the response message will contain a valid value in the `next_page_token` field. The default value is 20, and the maximum page size is 100.

        page_token : typing.Optional[str]
            Optional. A page token to request the next page of results. You get the token from the `next_page_token` field of the response from the previous call.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1ListJobsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/jobs",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "filter": filter,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListJobsResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListJobsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_jobs_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsJobsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsJobsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        create_time: typing.Optional[str] = OMIT,
        end_time: typing.Optional[str] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        job_id: typing.Optional[str] = OMIT,
        job_position: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Dict[str, str]] = OMIT,
        prediction_input: typing.Optional[GoogleCloudMlV1PredictionInput] = OMIT,
        prediction_output: typing.Optional[GoogleCloudMlV1PredictionOutput] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        state: typing.Optional[GoogleCloudMlV1JobState] = OMIT,
        training_input: typing.Optional[GoogleCloudMlV1TrainingInput] = OMIT,
        training_output: typing.Optional[GoogleCloudMlV1TrainingOutput] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1Job]:
        """
        Creates a training or a batch prediction job.

        Parameters
        ----------
        parent : str
            Required. The project name.

        xgafv : typing.Optional[MlProjectsJobsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsJobsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        create_time : typing.Optional[str]
            Output only. When the job was created.

        end_time : typing.Optional[str]
            Output only. When the job processing was completed.

        error_message : typing.Optional[str]
            Output only. The details of a failure or a cancellation.

        etag : typing.Optional[str]
            `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a job from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform job updates in order to avoid race conditions: An `etag` is returned in the response to `GetJob`, and systems are expected to put that etag in the request to `UpdateJob` to ensure that their change will be applied to the same version of the job.

        job_id : typing.Optional[str]
            Required. The user-specified id of the job.

        job_position : typing.Optional[str]
            Output only. It's only effect when the job is in QUEUED state. If it's positive, it indicates the job's position in the job scheduler. It's 0 when the job is already scheduled.

        labels : typing.Optional[typing.Dict[str, str]]
            Optional. One or more labels that you can add, to organize your jobs. Each label is a key-value pair, where both the key and the value are arbitrary strings that you supply. For more information, see the documentation on using labels.

        prediction_input : typing.Optional[GoogleCloudMlV1PredictionInput]
            Input parameters to create a prediction job.

        prediction_output : typing.Optional[GoogleCloudMlV1PredictionOutput]
            The current prediction job result.

        start_time : typing.Optional[str]
            Output only. When the job processing was started.

        state : typing.Optional[GoogleCloudMlV1JobState]
            Output only. The detailed state of a job.

        training_input : typing.Optional[GoogleCloudMlV1TrainingInput]
            Input parameters to create a training job.

        training_output : typing.Optional[GoogleCloudMlV1TrainingOutput]
            The current training job result.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1Job]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/jobs",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "createTime": create_time,
                "endTime": end_time,
                "errorMessage": error_message,
                "etag": etag,
                "jobId": job_id,
                "jobPosition": job_position,
                "labels": labels,
                "predictionInput": convert_and_respect_annotation_metadata(
                    object_=prediction_input, annotation=GoogleCloudMlV1PredictionInput, direction="write"
                ),
                "predictionOutput": convert_and_respect_annotation_metadata(
                    object_=prediction_output, annotation=GoogleCloudMlV1PredictionOutput, direction="write"
                ),
                "startTime": start_time,
                "state": state,
                "trainingInput": convert_and_respect_annotation_metadata(
                    object_=training_input, annotation=GoogleCloudMlV1TrainingInput, direction="write"
                ),
                "trainingOutput": convert_and_respect_annotation_metadata(
                    object_=training_output, annotation=GoogleCloudMlV1TrainingOutput, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Job,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Job,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_locations_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1ListLocationsResponse]:
        """
        List all locations that provides at least one type of CMLE capability.

        Parameters
        ----------
        parent : str
            Required. The name of the project for which available locations are to be listed (since some locations might be whitelisted for specific projects).

        xgafv : typing.Optional[MlProjectsLocationsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        page_size : typing.Optional[int]
            Optional. The number of locations to retrieve per "page" of results. If there are more remaining results than this number, the response message will contain a valid value in the `next_page_token` field. The default value is 20, and the maximum page size is 100.

        page_token : typing.Optional[str]
            Optional. A page token to request the next page of results. You get the token from the `next_page_token` field of the response from the previous call.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1ListLocationsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/locations",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListLocationsResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListLocationsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_models_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1ListModelsResponse]:
        """
        Lists the models in a project. Each project can contain multiple models, and each model can have multiple versions. If there are no models that match the request parameters, the list request returns an empty response body: {}.

        Parameters
        ----------
        parent : str
            Required. The name of the project whose models are to be listed.

        xgafv : typing.Optional[MlProjectsModelsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        filter : typing.Optional[str]
            Optional. Specifies the subset of models to retrieve.

        page_size : typing.Optional[int]
            Optional. The number of models to retrieve per "page" of results. If there are more remaining results than this number, the response message will contain a valid value in the `next_page_token` field. The default value is 20, and the maximum page size is 100.

        page_token : typing.Optional[str]
            Optional. A page token to request the next page of results. You get the token from the `next_page_token` field of the response from the previous call.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1ListModelsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/models",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "filter": filter,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListModelsResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListModelsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_models_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        default_version: typing.Optional[GoogleCloudMlV1Version] = OMIT,
        description: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Dict[str, str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        online_prediction_console_logging: typing.Optional[bool] = OMIT,
        online_prediction_logging: typing.Optional[bool] = OMIT,
        regions: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1Model]:
        """
        Creates a model which will later contain one or more versions. You must add at least one version before you can request predictions from the model. Add versions by calling projects.models.versions.create.

        Parameters
        ----------
        parent : str
            Required. The project name.

        xgafv : typing.Optional[MlProjectsModelsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        default_version : typing.Optional[GoogleCloudMlV1Version]
            Output only. The default version of the model. This version will be used to handle prediction requests that do not specify a version. You can change the default version by calling projects.models.versions.setDefault.

        description : typing.Optional[str]
            Optional. The description specified for the model when it was created.

        etag : typing.Optional[str]
            `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a model from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform model updates in order to avoid race conditions: An `etag` is returned in the response to `GetModel`, and systems are expected to put that etag in the request to `UpdateModel` to ensure that their change will be applied to the model as intended.

        labels : typing.Optional[typing.Dict[str, str]]
            Optional. One or more labels that you can add, to organize your models. Each label is a key-value pair, where both the key and the value are arbitrary strings that you supply. For more information, see the documentation on using labels. Note that this field is not updatable for mls1* models.

        name : typing.Optional[str]
            Required. The name specified for the model when it was created. The model name must be unique within the project it is created in.

        online_prediction_console_logging : typing.Optional[bool]
            Optional. If true, online prediction nodes send `stderr` and `stdout` streams to Cloud Logging. These can be more verbose than the standard access logs (see `onlinePredictionLogging`) and can incur higher cost. However, they are helpful for debugging. Note that [logs may incur a cost](/stackdriver/pricing), especially if your project receives prediction requests at a high QPS. Estimate your costs before enabling this option. Default is false.

        online_prediction_logging : typing.Optional[bool]
            Optional. If true, online prediction access logs are sent to Cloud Logging. These logs are like standard server access logs, containing information like timestamp and latency for each request. Note that [logs may incur a cost](/stackdriver/pricing), especially if your project receives prediction requests at a high queries per second rate (QPS). Estimate your costs before enabling this option. Default is false.

        regions : typing.Optional[typing.Sequence[str]]
            Optional. The list of regions where the model is going to be deployed. Only one region per model is supported. Defaults to 'us-central1' if nothing is set. See the available regions for AI Platform services. Note: * No matter where a model is deployed, it can always be accessed by users from anywhere, both for online and batch prediction. * The region for a batch prediction job is set by the region field when submitting the batch prediction job and does not take its value from this field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1Model]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/models",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "defaultVersion": convert_and_respect_annotation_metadata(
                    object_=default_version, annotation=GoogleCloudMlV1Version, direction="write"
                ),
                "description": description,
                "etag": etag,
                "labels": labels,
                "name": name,
                "onlinePredictionConsoleLogging": online_prediction_console_logging,
                "onlinePredictionLogging": online_prediction_logging,
                "regions": regions,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Model,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Model,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_locations_studies_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1ListStudiesResponse]:
        """
        Lists all the studies in a region for an associated project.

        Parameters
        ----------
        parent : str
            Required. The project and location that the study belongs to. Format: projects/{project}/locations/{location}

        xgafv : typing.Optional[MlProjectsLocationsStudiesListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1ListStudiesResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/studies",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListStudiesResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListStudiesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_locations_studies_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        study_id: typing.Optional[str] = None,
        create_time: typing.Optional[str] = OMIT,
        inactive_reason: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        state: typing.Optional[GoogleCloudMlV1StudyState] = OMIT,
        study_config: typing.Optional[GoogleCloudMlV1StudyConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1Study]:
        """
        Creates a study.

        Parameters
        ----------
        parent : str
            Required. The project and location that the study belongs to. Format: projects/{project}/locations/{location}

        xgafv : typing.Optional[MlProjectsLocationsStudiesCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        study_id : typing.Optional[str]
            Required. The ID to use for the study, which will become the final component of the study's resource name.

        create_time : typing.Optional[str]
            Output only. Time at which the study was created.

        inactive_reason : typing.Optional[str]
            Output only. A human readable reason why the Study is inactive. This should be empty if a study is ACTIVE or COMPLETED.

        name : typing.Optional[str]
            Output only. The name of a study.

        state : typing.Optional[GoogleCloudMlV1StudyState]
            Output only. The detailed state of a study.

        study_config : typing.Optional[GoogleCloudMlV1StudyConfig]
            Required. Configuration of the study.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1Study]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/studies",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "studyId": study_id,
            },
            json={
                "createTime": create_time,
                "inactiveReason": inactive_reason,
                "name": name,
                "state": state,
                "studyConfig": convert_and_respect_annotation_metadata(
                    object_=study_config, annotation=GoogleCloudMlV1StudyConfig, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Study,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Study,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_locations_studies_trials_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1ListTrialsResponse]:
        """
        Lists the trials associated with a study.

        Parameters
        ----------
        parent : str
            Required. The name of the study that the trial belongs to.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1ListTrialsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/trials",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListTrialsResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListTrialsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_locations_studies_trials_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        client_id: typing.Optional[str] = OMIT,
        end_time: typing.Optional[str] = OMIT,
        final_measurement: typing.Optional[GoogleCloudMlV1Measurement] = OMIT,
        infeasible_reason: typing.Optional[str] = OMIT,
        measurements: typing.Optional[typing.Sequence[GoogleCloudMlV1Measurement]] = OMIT,
        name: typing.Optional[str] = OMIT,
        parameters: typing.Optional[typing.Sequence[GoogleCloudMlV1TrialParameter]] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        state: typing.Optional[GoogleCloudMlV1TrialState] = OMIT,
        trial_infeasible: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1Trial]:
        """
        Adds a user provided trial to a study.

        Parameters
        ----------
        parent : str
            Required. The name of the study that the trial belongs to.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        client_id : typing.Optional[str]
            Output only. The identifier of the client that originally requested this trial.

        end_time : typing.Optional[str]
            Output only. Time at which the trial's status changed to COMPLETED.

        final_measurement : typing.Optional[GoogleCloudMlV1Measurement]
            The final measurement containing the objective value.

        infeasible_reason : typing.Optional[str]
            Output only. A human readable string describing why the trial is infeasible. This should only be set if trial_infeasible is true.

        measurements : typing.Optional[typing.Sequence[GoogleCloudMlV1Measurement]]
            A list of measurements that are strictly lexicographically ordered by their induced tuples (steps, elapsed_time). These are used for early stopping computations.

        name : typing.Optional[str]
            Output only. Name of the trial assigned by the service.

        parameters : typing.Optional[typing.Sequence[GoogleCloudMlV1TrialParameter]]
            The parameters of the trial.

        start_time : typing.Optional[str]
            Output only. Time at which the trial was started.

        state : typing.Optional[GoogleCloudMlV1TrialState]
            The detailed state of a trial.

        trial_infeasible : typing.Optional[bool]
            Output only. If true, the parameters in this trial are not attempted again.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1Trial]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/trials",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "clientId": client_id,
                "endTime": end_time,
                "finalMeasurement": convert_and_respect_annotation_metadata(
                    object_=final_measurement, annotation=GoogleCloudMlV1Measurement, direction="write"
                ),
                "infeasibleReason": infeasible_reason,
                "measurements": convert_and_respect_annotation_metadata(
                    object_=measurements, annotation=typing.Sequence[GoogleCloudMlV1Measurement], direction="write"
                ),
                "name": name,
                "parameters": convert_and_respect_annotation_metadata(
                    object_=parameters, annotation=typing.Sequence[GoogleCloudMlV1TrialParameter], direction="write"
                ),
                "startTime": start_time,
                "state": state,
                "trialInfeasible": trial_infeasible,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Trial,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Trial,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_locations_studies_trials_list_optimal_trials(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1ListOptimalTrialsResponse]:
        """
        Lists the pareto-optimal trials for multi-objective study or the optimal trials for single-objective study. The definition of pareto-optimal can be checked in wiki page. https://en.wikipedia.org/wiki/Pareto_efficiency

        Parameters
        ----------
        parent : str
            Required. The name of the study that the pareto-optimal trial belongs to.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1ListOptimalTrialsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/trials:listOptimalTrials",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListOptimalTrialsResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListOptimalTrialsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_locations_studies_trials_suggest(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsSuggestRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsSuggestRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        client_id: typing.Optional[str] = OMIT,
        suggestion_count: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleLongrunningOperation]:
        """
        Adds one or more trials to a study, with parameter values suggested by AI Platform Vizier. Returns a long-running operation associated with the generation of trial suggestions. When this long-running operation succeeds, it will contain a SuggestTrialsResponse.

        Parameters
        ----------
        parent : str
            Required. The name of the study that the trial belongs to.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsSuggestRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsSuggestRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        client_id : typing.Optional[str]
            Required. The identifier of the client that is requesting the suggestion. If multiple SuggestTrialsRequests have the same `client_id`, the service will return the identical suggested trial if the trial is pending, and provide a new trial if the last suggested trial was completed.

        suggestion_count : typing.Optional[int]
            Required. The number of suggestions requested.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/trials:suggest",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "clientId": client_id,
                "suggestionCount": suggestion_count,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_models_versions_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsVersionsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsVersionsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleCloudMlV1ListVersionsResponse]:
        """
        Gets basic information about all the versions of a model. If you expect that a model has many versions, or if you need to handle only a limited number of results at a time, you can request that the list be retrieved in batches (called pages). If there are no versions that match the request parameters, the list request returns an empty response body: {}.

        Parameters
        ----------
        parent : str
            Required. The name of the model for which to list the version.

        xgafv : typing.Optional[MlProjectsModelsVersionsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsVersionsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        filter : typing.Optional[str]
            Optional. Specifies the subset of versions to retrieve.

        page_size : typing.Optional[int]
            Optional. The number of versions to retrieve per "page" of results. If there are more remaining results than this number, the response message will contain a valid value in the `next_page_token` field. The default value is 20, and the maximum page size is 100.

        page_token : typing.Optional[str]
            Optional. A page token to request the next page of results. You get the token from the `next_page_token` field of the response from the previous call.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleCloudMlV1ListVersionsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/versions",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "filter": filter,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListVersionsResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListVersionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_models_versions_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsVersionsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsVersionsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        accelerator_config: typing.Optional[GoogleCloudMlV1AcceleratorConfig] = OMIT,
        auto_scaling: typing.Optional[GoogleCloudMlV1AutoScaling] = OMIT,
        container: typing.Optional[GoogleCloudMlV1ContainerSpec] = OMIT,
        create_time: typing.Optional[str] = OMIT,
        deployment_uri: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        explanation_config: typing.Optional[GoogleCloudMlV1ExplanationConfig] = OMIT,
        framework: typing.Optional[GoogleCloudMlV1VersionFramework] = OMIT,
        is_default: typing.Optional[bool] = OMIT,
        labels: typing.Optional[typing.Dict[str, str]] = OMIT,
        last_migration_model_id: typing.Optional[str] = OMIT,
        last_migration_time: typing.Optional[str] = OMIT,
        last_use_time: typing.Optional[str] = OMIT,
        machine_type: typing.Optional[str] = OMIT,
        manual_scaling: typing.Optional[GoogleCloudMlV1ManualScaling] = OMIT,
        name: typing.Optional[str] = OMIT,
        package_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        prediction_class: typing.Optional[str] = OMIT,
        python_version: typing.Optional[str] = OMIT,
        request_logging_config: typing.Optional[GoogleCloudMlV1RequestLoggingConfig] = OMIT,
        routes: typing.Optional[GoogleCloudMlV1RouteMap] = OMIT,
        runtime_version: typing.Optional[str] = OMIT,
        service_account: typing.Optional[str] = OMIT,
        state: typing.Optional[GoogleCloudMlV1VersionState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleLongrunningOperation]:
        """
        Creates a new version of a model from a trained TensorFlow model. If the version created in the cloud by this call is the first deployed version of the specified model, it will be made the default version of the model. When you add a version to a model that already has one or more versions, the default version does not automatically change. If you want a new version to be the default, you must call projects.models.versions.setDefault.

        Parameters
        ----------
        parent : str
            Required. The name of the model.

        xgafv : typing.Optional[MlProjectsModelsVersionsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsVersionsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        accelerator_config : typing.Optional[GoogleCloudMlV1AcceleratorConfig]
            Optional. Accelerator config for using GPUs for online prediction (beta). Only specify this field if you have specified a Compute Engine (N1) machine type in the `machineType` field. Learn more about [using GPUs for online prediction](/ml-engine/docs/machine-types-online-prediction#gpus).

        auto_scaling : typing.Optional[GoogleCloudMlV1AutoScaling]
            Automatically scale the number of nodes used to serve the model in response to increases and decreases in traffic. Care should be taken to ramp up traffic according to the model's ability to scale or you will start seeing increases in latency and 429 response codes.

        container : typing.Optional[GoogleCloudMlV1ContainerSpec]
            Optional. Specifies a custom container to use for serving predictions. If you specify this field, then `machineType` is required. If you specify this field, then `deploymentUri` is optional. If you specify this field, then you must not specify `runtimeVersion`, `packageUris`, `framework`, `pythonVersion`, or `predictionClass`.

        create_time : typing.Optional[str]
            Output only. The time the version was created.

        deployment_uri : typing.Optional[str]
            The Cloud Storage URI of a directory containing trained model artifacts to be used to create the model version. See the [guide to deploying models](/ai-platform/prediction/docs/deploying-models) for more information. The total number of files under this directory must not exceed 1000. During projects.models.versions.create, AI Platform Prediction copies all files from the specified directory to a location managed by the service. From then on, AI Platform Prediction uses these copies of the model artifacts to serve predictions, not the original files in Cloud Storage, so this location is useful only as a historical record. If you specify container, then this field is optional. Otherwise, it is required. Learn [how to use this field with a custom container](/ai-platform/prediction/docs/custom-container-requirements#artifacts).

        description : typing.Optional[str]
            Optional. The description specified for the version when it was created.

        error_message : typing.Optional[str]
            Output only. The details of a failure or a cancellation.

        etag : typing.Optional[str]
            `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a model from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform model updates in order to avoid race conditions: An `etag` is returned in the response to `GetVersion`, and systems are expected to put that etag in the request to `UpdateVersion` to ensure that their change will be applied to the model as intended.

        explanation_config : typing.Optional[GoogleCloudMlV1ExplanationConfig]
            Optional. Configures explainability features on the model's version. Some explanation features require additional metadata to be loaded as part of the model payload.

        framework : typing.Optional[GoogleCloudMlV1VersionFramework]
            Optional. The machine learning framework AI Platform uses to train this version of the model. Valid values are `TENSORFLOW`, `SCIKIT_LEARN`, `XGBOOST`. If you do not specify a framework, AI Platform will analyze files in the deployment_uri to determine a framework. If you choose `SCIKIT_LEARN` or `XGBOOST`, you must also set the runtime version of the model to 1.4 or greater. Do **not** specify a framework if you're deploying a [custom prediction routine](/ai-platform/prediction/docs/custom-prediction-routines) or if you're using a [custom container](/ai-platform/prediction/docs/use-custom-container).

        is_default : typing.Optional[bool]
            Output only. If true, this version will be used to handle prediction requests that do not specify a version. You can change the default version by calling projects.methods.versions.setDefault.

        labels : typing.Optional[typing.Dict[str, str]]
            Optional. One or more labels that you can add, to organize your model versions. Each label is a key-value pair, where both the key and the value are arbitrary strings that you supply. For more information, see the documentation on using labels. Note that this field is not updatable for mls1* models.

        last_migration_model_id : typing.Optional[str]
            Output only. The [AI Platform (Unified) `Model`](https://cloud.google.com/ai-platform-unified/docs/reference/rest/v1beta1/projects.locations.models) ID for the last [model migration](https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified).

        last_migration_time : typing.Optional[str]
            Output only. The last time this version was successfully [migrated to AI Platform (Unified)](https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified).

        last_use_time : typing.Optional[str]
            Output only. The time the version was last used for prediction.

        machine_type : typing.Optional[str]
            Optional. The type of machine on which to serve the model. Currently only applies to online prediction service. To learn about valid values for this field, read [Choosing a machine type for online prediction](/ai-platform/prediction/docs/machine-types-online-prediction). If this field is not specified and you are using a [regional endpoint](/ai-platform/prediction/docs/regional-endpoints), then the machine type defaults to `n1-standard-2`. If this field is not specified and you are using the global endpoint (`ml.googleapis.com`), then the machine type defaults to `mls1-c1-m2`.

        manual_scaling : typing.Optional[GoogleCloudMlV1ManualScaling]
            Manually select the number of nodes to use for serving the model. You should generally use `auto_scaling` with an appropriate `min_nodes` instead, but this option is available if you want more predictable billing. Beware that latency and error rates will increase if the traffic exceeds that capability of the system to serve it based on the selected number of nodes.

        name : typing.Optional[str]
            Required. The name specified for the version when it was created. The version name must be unique within the model it is created in.

        package_uris : typing.Optional[typing.Sequence[str]]
            Optional. Cloud Storage paths (`gs://…`) of packages for [custom prediction routines](/ml-engine/docs/tensorflow/custom-prediction-routines) or [scikit-learn pipelines with custom code](/ml-engine/docs/scikit/exporting-for-prediction#custom-pipeline-code). For a custom prediction routine, one of these packages must contain your Predictor class (see [`predictionClass`](#Version.FIELDS.prediction_class)). Additionally, include any dependencies used by your Predictor or scikit-learn pipeline uses that are not already included in your selected [runtime version](/ml-engine/docs/tensorflow/runtime-version-list). If you specify this field, you must also set [`runtimeVersion`](#Version.FIELDS.runtime_version) to 1.4 or greater.

        prediction_class : typing.Optional[str]
            Optional. The fully qualified name (module_name.class_name) of a class that implements the Predictor interface described in this reference field. The module containing this class should be included in a package provided to the [`packageUris` field](#Version.FIELDS.package_uris). Specify this field if and only if you are deploying a [custom prediction routine (beta)](/ml-engine/docs/tensorflow/custom-prediction-routines). If you specify this field, you must set [`runtimeVersion`](#Version.FIELDS.runtime_version) to 1.4 or greater and you must set `machineType` to a [legacy (MLS1) machine type](/ml-engine/docs/machine-types-online-prediction). The following code sample provides the Predictor interface: class Predictor(object): \"""Interface for constructing custom predictors.\""" def predict(self, instances, **kwargs): \"""Performs custom prediction. Instances are the decoded values from the request. They have already been deserialized from JSON. Args: instances: A list of prediction input instances. **kwargs: A dictionary of keyword args provided as additional fields on the predict request body. Returns: A list of outputs containing the prediction results. This list must be JSON serializable. \""" raise NotImplementedError() @classmethod def from_path(cls, model_dir): \"""Creates an instance of Predictor using the given path. Loading of the predictor should be done in this method. Args: model_dir: The local directory that contains the exported model file along with any additional files uploaded when creating the version resource. Returns: An instance implementing this Predictor class. \""" raise NotImplementedError() Learn more about [the Predictor interface and custom prediction routines](/ml-engine/docs/tensorflow/custom-prediction-routines).

        python_version : typing.Optional[str]
            Required. The version of Python used in prediction. The following Python versions are available: * Python '3.7' is available when `runtime_version` is set to '1.15' or later. * Python '3.5' is available when `runtime_version` is set to a version from '1.4' to '1.14'. * Python '2.7' is available when `runtime_version` is set to '1.15' or earlier. Read more about the Python versions available for [each runtime version](/ml-engine/docs/runtime-version-list).

        request_logging_config : typing.Optional[GoogleCloudMlV1RequestLoggingConfig]
            Optional. *Only* specify this field in a projects.models.versions.patch request. Specifying it in a projects.models.versions.create request has no effect. Configures the request-response pair logging on predictions from this Version.

        routes : typing.Optional[GoogleCloudMlV1RouteMap]
            Optional. Specifies paths on a custom container's HTTP server where AI Platform Prediction sends certain requests. If you specify this field, then you must also specify the `container` field. If you specify the `container` field and do not specify this field, it defaults to the following: ```json { "predict": "/v1/models/MODEL/versions/VERSION:predict", "health": "/v1/models/MODEL/versions/VERSION" } ``` See RouteMap for more details about these default values.

        runtime_version : typing.Optional[str]
            Required. The AI Platform runtime version to use for this deployment. For more information, see the [runtime version list](/ml-engine/docs/runtime-version-list) and [how to manage runtime versions](/ml-engine/docs/versioning).

        service_account : typing.Optional[str]
            Optional. Specifies the service account for resource access control. If you specify this field, then you must also specify either the `containerSpec` or the `predictionClass` field. Learn more about [using a custom service account](/ai-platform/prediction/docs/custom-service-account).

        state : typing.Optional[GoogleCloudMlV1VersionState]
            Output only. The state of a version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/versions",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "acceleratorConfig": convert_and_respect_annotation_metadata(
                    object_=accelerator_config, annotation=GoogleCloudMlV1AcceleratorConfig, direction="write"
                ),
                "autoScaling": convert_and_respect_annotation_metadata(
                    object_=auto_scaling, annotation=GoogleCloudMlV1AutoScaling, direction="write"
                ),
                "container": convert_and_respect_annotation_metadata(
                    object_=container, annotation=GoogleCloudMlV1ContainerSpec, direction="write"
                ),
                "createTime": create_time,
                "deploymentUri": deployment_uri,
                "description": description,
                "errorMessage": error_message,
                "etag": etag,
                "explanationConfig": convert_and_respect_annotation_metadata(
                    object_=explanation_config, annotation=GoogleCloudMlV1ExplanationConfig, direction="write"
                ),
                "framework": framework,
                "isDefault": is_default,
                "labels": labels,
                "lastMigrationModelId": last_migration_model_id,
                "lastMigrationTime": last_migration_time,
                "lastUseTime": last_use_time,
                "machineType": machine_type,
                "manualScaling": convert_and_respect_annotation_metadata(
                    object_=manual_scaling, annotation=GoogleCloudMlV1ManualScaling, direction="write"
                ),
                "name": name,
                "packageUris": package_uris,
                "predictionClass": prediction_class,
                "pythonVersion": python_version,
                "requestLoggingConfig": convert_and_respect_annotation_metadata(
                    object_=request_logging_config, annotation=GoogleCloudMlV1RequestLoggingConfig, direction="write"
                ),
                "routes": convert_and_respect_annotation_metadata(
                    object_=routes, annotation=GoogleCloudMlV1RouteMap, direction="write"
                ),
                "runtimeVersion": runtime_version,
                "serviceAccount": service_account,
                "state": state,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_models_get_iam_policy(
        self,
        resource: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsGetIamPolicyRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsGetIamPolicyRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        options_requested_policy_version: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleIamV1Policy]:
        """
        Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.

        Parameters
        ----------
        resource : str
            REQUIRED: The resource for which the policy is being requested. See [Resource names](https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field.

        xgafv : typing.Optional[MlProjectsModelsGetIamPolicyRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsGetIamPolicyRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        options_requested_policy_version : typing.Optional[int]
            Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the [IAM documentation](https://cloud.google.com/iam/help/conditions/resource-policies).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleIamV1Policy]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(resource)}:getIamPolicy",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "options.requestedPolicyVersion": options_requested_policy_version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleIamV1Policy,
                    parse_obj_as(
                        type_=GoogleIamV1Policy,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_models_set_iam_policy(
        self,
        resource: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsSetIamPolicyRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsSetIamPolicyRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        policy: typing.Optional[GoogleIamV1Policy] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleIamV1Policy]:
        """
        Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.

        Parameters
        ----------
        resource : str
            REQUIRED: The resource for which the policy is being specified. See [Resource names](https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field.

        xgafv : typing.Optional[MlProjectsModelsSetIamPolicyRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsSetIamPolicyRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        policy : typing.Optional[GoogleIamV1Policy]
            REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them.

        update_mask : typing.Optional[str]
            OPTIONAL: A FieldMask specifying which fields of the policy to modify. Only the fields in the mask will be modified. If no mask is provided, the following default mask is used: `paths: "bindings, etag"`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleIamV1Policy]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(resource)}:setIamPolicy",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "policy": convert_and_respect_annotation_metadata(
                    object_=policy, annotation=GoogleIamV1Policy, direction="write"
                ),
                "updateMask": update_mask,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleIamV1Policy,
                    parse_obj_as(
                        type_=GoogleIamV1Policy,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ml_projects_models_test_iam_permissions(
        self,
        resource: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsTestIamPermissionsRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsTestIamPermissionsRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        permissions: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleIamV1TestIamPermissionsResponse]:
        """
        Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.

        Parameters
        ----------
        resource : str
            REQUIRED: The resource for which the policy detail is being requested. See [Resource names](https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field.

        xgafv : typing.Optional[MlProjectsModelsTestIamPermissionsRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsTestIamPermissionsRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        permissions : typing.Optional[typing.Sequence[str]]
            The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see [IAM Overview](https://cloud.google.com/iam/docs/overview#permissions).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleIamV1TestIamPermissionsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(resource)}:testIamPermissions",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "permissions": permissions,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleIamV1TestIamPermissionsResponse,
                    parse_obj_as(
                        type_=GoogleIamV1TestIamPermissionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawProjectsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def ml_projects_operations_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsOperationsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsOperationsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleLongrunningOperation]:
        """
        Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.

        Parameters
        ----------
        name : str
            The name of the operation resource.

        xgafv : typing.Optional[MlProjectsOperationsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsOperationsGetRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_models_versions_delete(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsVersionsDeleteRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsVersionsDeleteRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleLongrunningOperation]:
        """
        Deletes a model version. Each model can have multiple versions deployed and in use at any given time. Use this method to remove a single version. Note: You cannot delete the version that is set as the default version of the model unless it is the only remaining version.

        Parameters
        ----------
        name : str
            Required. The name of the version. You can get the names of all the versions of a model by calling projects.models.versions.list.

        xgafv : typing.Optional[MlProjectsModelsVersionsDeleteRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsVersionsDeleteRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}",
            method="DELETE",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_models_versions_patch(
        self,
        name_: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsVersionsPatchRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsVersionsPatchRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        update_mask: typing.Optional[str] = None,
        accelerator_config: typing.Optional[GoogleCloudMlV1AcceleratorConfig] = OMIT,
        auto_scaling: typing.Optional[GoogleCloudMlV1AutoScaling] = OMIT,
        container: typing.Optional[GoogleCloudMlV1ContainerSpec] = OMIT,
        create_time: typing.Optional[str] = OMIT,
        deployment_uri: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        explanation_config: typing.Optional[GoogleCloudMlV1ExplanationConfig] = OMIT,
        framework: typing.Optional[GoogleCloudMlV1VersionFramework] = OMIT,
        is_default: typing.Optional[bool] = OMIT,
        labels: typing.Optional[typing.Dict[str, str]] = OMIT,
        last_migration_model_id: typing.Optional[str] = OMIT,
        last_migration_time: typing.Optional[str] = OMIT,
        last_use_time: typing.Optional[str] = OMIT,
        machine_type: typing.Optional[str] = OMIT,
        manual_scaling: typing.Optional[GoogleCloudMlV1ManualScaling] = OMIT,
        name: typing.Optional[str] = OMIT,
        package_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        prediction_class: typing.Optional[str] = OMIT,
        python_version: typing.Optional[str] = OMIT,
        request_logging_config: typing.Optional[GoogleCloudMlV1RequestLoggingConfig] = OMIT,
        routes: typing.Optional[GoogleCloudMlV1RouteMap] = OMIT,
        runtime_version: typing.Optional[str] = OMIT,
        service_account: typing.Optional[str] = OMIT,
        state: typing.Optional[GoogleCloudMlV1VersionState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleLongrunningOperation]:
        """
        Updates the specified Version resource. Currently the only update-able fields are `description`, `requestLoggingConfig`, `autoScaling.minNodes`, and `manualScaling.nodes`.

        Parameters
        ----------
        name_ : str
            Required. The name of the model.

        xgafv : typing.Optional[MlProjectsModelsVersionsPatchRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsVersionsPatchRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        update_mask : typing.Optional[str]
            Required. Specifies the path, relative to `Version`, of the field to update. Must be present and non-empty. For example, to change the description of a version to "foo", the `update_mask` parameter would be specified as `description`, and the `PATCH` request body would specify the new value, as follows: ``` { "description": "foo" } ``` Currently the only supported update mask fields are `description`, `requestLoggingConfig`, `autoScaling.minNodes`, and `manualScaling.nodes`. However, you can only update `manualScaling.nodes` if the version uses a [Compute Engine (N1) machine type](/ml-engine/docs/machine-types-online-prediction).

        accelerator_config : typing.Optional[GoogleCloudMlV1AcceleratorConfig]
            Optional. Accelerator config for using GPUs for online prediction (beta). Only specify this field if you have specified a Compute Engine (N1) machine type in the `machineType` field. Learn more about [using GPUs for online prediction](/ml-engine/docs/machine-types-online-prediction#gpus).

        auto_scaling : typing.Optional[GoogleCloudMlV1AutoScaling]
            Automatically scale the number of nodes used to serve the model in response to increases and decreases in traffic. Care should be taken to ramp up traffic according to the model's ability to scale or you will start seeing increases in latency and 429 response codes.

        container : typing.Optional[GoogleCloudMlV1ContainerSpec]
            Optional. Specifies a custom container to use for serving predictions. If you specify this field, then `machineType` is required. If you specify this field, then `deploymentUri` is optional. If you specify this field, then you must not specify `runtimeVersion`, `packageUris`, `framework`, `pythonVersion`, or `predictionClass`.

        create_time : typing.Optional[str]
            Output only. The time the version was created.

        deployment_uri : typing.Optional[str]
            The Cloud Storage URI of a directory containing trained model artifacts to be used to create the model version. See the [guide to deploying models](/ai-platform/prediction/docs/deploying-models) for more information. The total number of files under this directory must not exceed 1000. During projects.models.versions.create, AI Platform Prediction copies all files from the specified directory to a location managed by the service. From then on, AI Platform Prediction uses these copies of the model artifacts to serve predictions, not the original files in Cloud Storage, so this location is useful only as a historical record. If you specify container, then this field is optional. Otherwise, it is required. Learn [how to use this field with a custom container](/ai-platform/prediction/docs/custom-container-requirements#artifacts).

        description : typing.Optional[str]
            Optional. The description specified for the version when it was created.

        error_message : typing.Optional[str]
            Output only. The details of a failure or a cancellation.

        etag : typing.Optional[str]
            `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a model from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform model updates in order to avoid race conditions: An `etag` is returned in the response to `GetVersion`, and systems are expected to put that etag in the request to `UpdateVersion` to ensure that their change will be applied to the model as intended.

        explanation_config : typing.Optional[GoogleCloudMlV1ExplanationConfig]
            Optional. Configures explainability features on the model's version. Some explanation features require additional metadata to be loaded as part of the model payload.

        framework : typing.Optional[GoogleCloudMlV1VersionFramework]
            Optional. The machine learning framework AI Platform uses to train this version of the model. Valid values are `TENSORFLOW`, `SCIKIT_LEARN`, `XGBOOST`. If you do not specify a framework, AI Platform will analyze files in the deployment_uri to determine a framework. If you choose `SCIKIT_LEARN` or `XGBOOST`, you must also set the runtime version of the model to 1.4 or greater. Do **not** specify a framework if you're deploying a [custom prediction routine](/ai-platform/prediction/docs/custom-prediction-routines) or if you're using a [custom container](/ai-platform/prediction/docs/use-custom-container).

        is_default : typing.Optional[bool]
            Output only. If true, this version will be used to handle prediction requests that do not specify a version. You can change the default version by calling projects.methods.versions.setDefault.

        labels : typing.Optional[typing.Dict[str, str]]
            Optional. One or more labels that you can add, to organize your model versions. Each label is a key-value pair, where both the key and the value are arbitrary strings that you supply. For more information, see the documentation on using labels. Note that this field is not updatable for mls1* models.

        last_migration_model_id : typing.Optional[str]
            Output only. The [AI Platform (Unified) `Model`](https://cloud.google.com/ai-platform-unified/docs/reference/rest/v1beta1/projects.locations.models) ID for the last [model migration](https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified).

        last_migration_time : typing.Optional[str]
            Output only. The last time this version was successfully [migrated to AI Platform (Unified)](https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified).

        last_use_time : typing.Optional[str]
            Output only. The time the version was last used for prediction.

        machine_type : typing.Optional[str]
            Optional. The type of machine on which to serve the model. Currently only applies to online prediction service. To learn about valid values for this field, read [Choosing a machine type for online prediction](/ai-platform/prediction/docs/machine-types-online-prediction). If this field is not specified and you are using a [regional endpoint](/ai-platform/prediction/docs/regional-endpoints), then the machine type defaults to `n1-standard-2`. If this field is not specified and you are using the global endpoint (`ml.googleapis.com`), then the machine type defaults to `mls1-c1-m2`.

        manual_scaling : typing.Optional[GoogleCloudMlV1ManualScaling]
            Manually select the number of nodes to use for serving the model. You should generally use `auto_scaling` with an appropriate `min_nodes` instead, but this option is available if you want more predictable billing. Beware that latency and error rates will increase if the traffic exceeds that capability of the system to serve it based on the selected number of nodes.

        name : typing.Optional[str]
            Required. The name specified for the version when it was created. The version name must be unique within the model it is created in.

        package_uris : typing.Optional[typing.Sequence[str]]
            Optional. Cloud Storage paths (`gs://…`) of packages for [custom prediction routines](/ml-engine/docs/tensorflow/custom-prediction-routines) or [scikit-learn pipelines with custom code](/ml-engine/docs/scikit/exporting-for-prediction#custom-pipeline-code). For a custom prediction routine, one of these packages must contain your Predictor class (see [`predictionClass`](#Version.FIELDS.prediction_class)). Additionally, include any dependencies used by your Predictor or scikit-learn pipeline uses that are not already included in your selected [runtime version](/ml-engine/docs/tensorflow/runtime-version-list). If you specify this field, you must also set [`runtimeVersion`](#Version.FIELDS.runtime_version) to 1.4 or greater.

        prediction_class : typing.Optional[str]
            Optional. The fully qualified name (module_name.class_name) of a class that implements the Predictor interface described in this reference field. The module containing this class should be included in a package provided to the [`packageUris` field](#Version.FIELDS.package_uris). Specify this field if and only if you are deploying a [custom prediction routine (beta)](/ml-engine/docs/tensorflow/custom-prediction-routines). If you specify this field, you must set [`runtimeVersion`](#Version.FIELDS.runtime_version) to 1.4 or greater and you must set `machineType` to a [legacy (MLS1) machine type](/ml-engine/docs/machine-types-online-prediction). The following code sample provides the Predictor interface: class Predictor(object): \"""Interface for constructing custom predictors.\""" def predict(self, instances, **kwargs): \"""Performs custom prediction. Instances are the decoded values from the request. They have already been deserialized from JSON. Args: instances: A list of prediction input instances. **kwargs: A dictionary of keyword args provided as additional fields on the predict request body. Returns: A list of outputs containing the prediction results. This list must be JSON serializable. \""" raise NotImplementedError() @classmethod def from_path(cls, model_dir): \"""Creates an instance of Predictor using the given path. Loading of the predictor should be done in this method. Args: model_dir: The local directory that contains the exported model file along with any additional files uploaded when creating the version resource. Returns: An instance implementing this Predictor class. \""" raise NotImplementedError() Learn more about [the Predictor interface and custom prediction routines](/ml-engine/docs/tensorflow/custom-prediction-routines).

        python_version : typing.Optional[str]
            Required. The version of Python used in prediction. The following Python versions are available: * Python '3.7' is available when `runtime_version` is set to '1.15' or later. * Python '3.5' is available when `runtime_version` is set to a version from '1.4' to '1.14'. * Python '2.7' is available when `runtime_version` is set to '1.15' or earlier. Read more about the Python versions available for [each runtime version](/ml-engine/docs/runtime-version-list).

        request_logging_config : typing.Optional[GoogleCloudMlV1RequestLoggingConfig]
            Optional. *Only* specify this field in a projects.models.versions.patch request. Specifying it in a projects.models.versions.create request has no effect. Configures the request-response pair logging on predictions from this Version.

        routes : typing.Optional[GoogleCloudMlV1RouteMap]
            Optional. Specifies paths on a custom container's HTTP server where AI Platform Prediction sends certain requests. If you specify this field, then you must also specify the `container` field. If you specify the `container` field and do not specify this field, it defaults to the following: ```json { "predict": "/v1/models/MODEL/versions/VERSION:predict", "health": "/v1/models/MODEL/versions/VERSION" } ``` See RouteMap for more details about these default values.

        runtime_version : typing.Optional[str]
            Required. The AI Platform runtime version to use for this deployment. For more information, see the [runtime version list](/ml-engine/docs/runtime-version-list) and [how to manage runtime versions](/ml-engine/docs/versioning).

        service_account : typing.Optional[str]
            Optional. Specifies the service account for resource access control. If you specify this field, then you must also specify either the `containerSpec` or the `predictionClass` field. Learn more about [using a custom service account](/ai-platform/prediction/docs/custom-service-account).

        state : typing.Optional[GoogleCloudMlV1VersionState]
            Output only. The state of a version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name_)}",
            method="PATCH",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "updateMask": update_mask,
            },
            json={
                "acceleratorConfig": convert_and_respect_annotation_metadata(
                    object_=accelerator_config, annotation=GoogleCloudMlV1AcceleratorConfig, direction="write"
                ),
                "autoScaling": convert_and_respect_annotation_metadata(
                    object_=auto_scaling, annotation=GoogleCloudMlV1AutoScaling, direction="write"
                ),
                "container": convert_and_respect_annotation_metadata(
                    object_=container, annotation=GoogleCloudMlV1ContainerSpec, direction="write"
                ),
                "createTime": create_time,
                "deploymentUri": deployment_uri,
                "description": description,
                "errorMessage": error_message,
                "etag": etag,
                "explanationConfig": convert_and_respect_annotation_metadata(
                    object_=explanation_config, annotation=GoogleCloudMlV1ExplanationConfig, direction="write"
                ),
                "framework": framework,
                "isDefault": is_default,
                "labels": labels,
                "lastMigrationModelId": last_migration_model_id,
                "lastMigrationTime": last_migration_time,
                "lastUseTime": last_use_time,
                "machineType": machine_type,
                "manualScaling": convert_and_respect_annotation_metadata(
                    object_=manual_scaling, annotation=GoogleCloudMlV1ManualScaling, direction="write"
                ),
                "name": name,
                "packageUris": package_uris,
                "predictionClass": prediction_class,
                "pythonVersion": python_version,
                "requestLoggingConfig": convert_and_respect_annotation_metadata(
                    object_=request_logging_config, annotation=GoogleCloudMlV1RequestLoggingConfig, direction="write"
                ),
                "routes": convert_and_respect_annotation_metadata(
                    object_=routes, annotation=GoogleCloudMlV1RouteMap, direction="write"
                ),
                "runtimeVersion": runtime_version,
                "serviceAccount": service_account,
                "state": state,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_operations_list(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsOperationsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsOperationsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleLongrunningListOperationsResponse]:
        """
        Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.

        Parameters
        ----------
        name : str
            The name of the operation's parent resource.

        xgafv : typing.Optional[MlProjectsOperationsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsOperationsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        filter : typing.Optional[str]
            The standard list filter.

        page_size : typing.Optional[int]
            The standard list page size.

        page_token : typing.Optional[str]
            The standard list page token.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleLongrunningListOperationsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}/operations",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "filter": filter,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningListOperationsResponse,
                    parse_obj_as(
                        type_=GoogleLongrunningListOperationsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_locations_studies_trials_add_measurement(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsAddMeasurementRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsAddMeasurementRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        measurement: typing.Optional[GoogleCloudMlV1Measurement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1Trial]:
        """
        Adds a measurement of the objective metrics to a trial. This measurement is assumed to have been taken before the trial is complete.

        Parameters
        ----------
        name : str
            Required. The trial name.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsAddMeasurementRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsAddMeasurementRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        measurement : typing.Optional[GoogleCloudMlV1Measurement]
            Required. The measurement to be added to a trial.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1Trial]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:addMeasurement",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "measurement": convert_and_respect_annotation_metadata(
                    object_=measurement, annotation=GoogleCloudMlV1Measurement, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Trial,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Trial,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_operations_cancel(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsOperationsCancelRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsOperationsCancelRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleProtobufEmpty]:
        """
        Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`.

        Parameters
        ----------
        name : str
            The name of the operation resource to be cancelled.

        xgafv : typing.Optional[MlProjectsOperationsCancelRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsOperationsCancelRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleProtobufEmpty]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:cancel",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_locations_studies_trials_check_early_stopping_state(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleLongrunningOperation]:
        """
        Checks whether a trial should stop or not. Returns a long-running operation. When the operation is successful, it will contain a CheckTrialEarlyStoppingStateResponse.

        Parameters
        ----------
        name : str
            Required. The trial name.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsCheckEarlyStoppingStateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:checkEarlyStoppingState",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_locations_studies_trials_complete(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsCompleteRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsCompleteRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        final_measurement: typing.Optional[GoogleCloudMlV1Measurement] = OMIT,
        infeasible_reason: typing.Optional[str] = OMIT,
        trial_infeasible: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1Trial]:
        """
        Marks a trial as complete.

        Parameters
        ----------
        name : str
            Required. The trial name.metat

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsCompleteRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsCompleteRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        final_measurement : typing.Optional[GoogleCloudMlV1Measurement]
            Optional. If provided, it will be used as the completed trial's final_measurement; Otherwise, the service will auto-select a previously reported measurement as the final-measurement

        infeasible_reason : typing.Optional[str]
            Optional. A human readable reason why the trial was infeasible. This should only be provided if `trial_infeasible` is true.

        trial_infeasible : typing.Optional[bool]
            Optional. True if the trial cannot be run with the given Parameter, and final_measurement will be ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1Trial]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:complete",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "finalMeasurement": convert_and_respect_annotation_metadata(
                    object_=final_measurement, annotation=GoogleCloudMlV1Measurement, direction="write"
                ),
                "infeasibleReason": infeasible_reason,
                "trialInfeasible": trial_infeasible,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Trial,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Trial,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_explain(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsExplainRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsExplainRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        http_body: typing.Optional[GoogleApiHttpBody] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleApiHttpBody]:
        """
        Performs explanation on the data in the request. {% dynamic include "/ai-platform/includes/___explain-request" %}

        Parameters
        ----------
        name : str
            Required. The resource name of a model or a version. Authorization: requires the `predict` permission on the specified resource.

        xgafv : typing.Optional[MlProjectsExplainRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsExplainRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        http_body : typing.Optional[GoogleApiHttpBody]
            Required. The explanation request body.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleApiHttpBody]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:explain",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "httpBody": convert_and_respect_annotation_metadata(
                    object_=http_body, annotation=GoogleApiHttpBody, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleApiHttpBody,
                    parse_obj_as(
                        type_=GoogleApiHttpBody,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_get_config(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsGetConfigRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsGetConfigRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1GetConfigResponse]:
        """
        Get the service account information associated with your project. You need this information in order to grant the service account permissions for the Google Cloud Storage location where you put your model training code for training the model with Google Cloud Machine Learning.

        Parameters
        ----------
        name : str
            Required. The project name.

        xgafv : typing.Optional[MlProjectsGetConfigRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsGetConfigRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1GetConfigResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:getConfig",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1GetConfigResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1GetConfigResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_predict(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsPredictRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsPredictRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        http_body: typing.Optional[GoogleApiHttpBody] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleApiHttpBody]:
        """
        Performs online prediction on the data in the request. {% dynamic include "/ai-platform/includes/___predict-request" %}

        Parameters
        ----------
        name : str
            Required. The resource name of a model or a version. Authorization: requires the `predict` permission on the specified resource.

        xgafv : typing.Optional[MlProjectsPredictRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsPredictRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        http_body : typing.Optional[GoogleApiHttpBody]
             Required. The prediction request body. Refer to the [request body details section](#request-body-details) for more information on how to structure your request.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleApiHttpBody]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:predict",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "httpBody": convert_and_respect_annotation_metadata(
                    object_=http_body, annotation=GoogleApiHttpBody, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleApiHttpBody,
                    parse_obj_as(
                        type_=GoogleApiHttpBody,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_models_versions_set_default(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsVersionsSetDefaultRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsVersionsSetDefaultRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1Version]:
        """
        Designates a version to be the default for the model. The default version is used for prediction requests made against the model that don't specify a version. The first version to be created for a model is automatically set as the default. You must make any subsequent changes to the default version setting manually using this method.

        Parameters
        ----------
        name : str
            Required. The name of the version to make the default for the model. You can get the names of all the versions of a model by calling projects.models.versions.list.

        xgafv : typing.Optional[MlProjectsModelsVersionsSetDefaultRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsVersionsSetDefaultRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1Version]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:setDefault",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Version,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Version,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_locations_studies_trials_stop(
        self,
        name: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsStopRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsStopRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1Trial]:
        """
        Stops a trial.

        Parameters
        ----------
        name : str
            Required. The trial name.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsStopRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsStopRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1Trial]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}:stop",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Trial,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Trial,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_jobs_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsJobsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsJobsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1ListJobsResponse]:
        """
        Lists the jobs in the project. If there are no jobs that match the request parameters, the list request returns an empty response body: {}.

        Parameters
        ----------
        parent : str
            Required. The name of the project for which to list jobs.

        xgafv : typing.Optional[MlProjectsJobsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsJobsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        filter : typing.Optional[str]
            Optional. Specifies the subset of jobs to retrieve. You can filter on the value of one or more attributes of the job object. For example, retrieve jobs with a job identifier that starts with 'census': gcloud ai-platform jobs list --filter='jobId:census*' List all failed jobs with names that start with 'rnn': gcloud ai-platform jobs list --filter='jobId:rnn* AND state:FAILED' For more examples, see the guide to monitoring jobs.

        page_size : typing.Optional[int]
            Optional. The number of jobs to retrieve per "page" of results. If there are more remaining results than this number, the response message will contain a valid value in the `next_page_token` field. The default value is 20, and the maximum page size is 100.

        page_token : typing.Optional[str]
            Optional. A page token to request the next page of results. You get the token from the `next_page_token` field of the response from the previous call.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1ListJobsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/jobs",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "filter": filter,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListJobsResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListJobsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_jobs_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsJobsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsJobsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        create_time: typing.Optional[str] = OMIT,
        end_time: typing.Optional[str] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        job_id: typing.Optional[str] = OMIT,
        job_position: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Dict[str, str]] = OMIT,
        prediction_input: typing.Optional[GoogleCloudMlV1PredictionInput] = OMIT,
        prediction_output: typing.Optional[GoogleCloudMlV1PredictionOutput] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        state: typing.Optional[GoogleCloudMlV1JobState] = OMIT,
        training_input: typing.Optional[GoogleCloudMlV1TrainingInput] = OMIT,
        training_output: typing.Optional[GoogleCloudMlV1TrainingOutput] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1Job]:
        """
        Creates a training or a batch prediction job.

        Parameters
        ----------
        parent : str
            Required. The project name.

        xgafv : typing.Optional[MlProjectsJobsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsJobsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        create_time : typing.Optional[str]
            Output only. When the job was created.

        end_time : typing.Optional[str]
            Output only. When the job processing was completed.

        error_message : typing.Optional[str]
            Output only. The details of a failure or a cancellation.

        etag : typing.Optional[str]
            `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a job from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform job updates in order to avoid race conditions: An `etag` is returned in the response to `GetJob`, and systems are expected to put that etag in the request to `UpdateJob` to ensure that their change will be applied to the same version of the job.

        job_id : typing.Optional[str]
            Required. The user-specified id of the job.

        job_position : typing.Optional[str]
            Output only. It's only effect when the job is in QUEUED state. If it's positive, it indicates the job's position in the job scheduler. It's 0 when the job is already scheduled.

        labels : typing.Optional[typing.Dict[str, str]]
            Optional. One or more labels that you can add, to organize your jobs. Each label is a key-value pair, where both the key and the value are arbitrary strings that you supply. For more information, see the documentation on using labels.

        prediction_input : typing.Optional[GoogleCloudMlV1PredictionInput]
            Input parameters to create a prediction job.

        prediction_output : typing.Optional[GoogleCloudMlV1PredictionOutput]
            The current prediction job result.

        start_time : typing.Optional[str]
            Output only. When the job processing was started.

        state : typing.Optional[GoogleCloudMlV1JobState]
            Output only. The detailed state of a job.

        training_input : typing.Optional[GoogleCloudMlV1TrainingInput]
            Input parameters to create a training job.

        training_output : typing.Optional[GoogleCloudMlV1TrainingOutput]
            The current training job result.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1Job]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/jobs",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "createTime": create_time,
                "endTime": end_time,
                "errorMessage": error_message,
                "etag": etag,
                "jobId": job_id,
                "jobPosition": job_position,
                "labels": labels,
                "predictionInput": convert_and_respect_annotation_metadata(
                    object_=prediction_input, annotation=GoogleCloudMlV1PredictionInput, direction="write"
                ),
                "predictionOutput": convert_and_respect_annotation_metadata(
                    object_=prediction_output, annotation=GoogleCloudMlV1PredictionOutput, direction="write"
                ),
                "startTime": start_time,
                "state": state,
                "trainingInput": convert_and_respect_annotation_metadata(
                    object_=training_input, annotation=GoogleCloudMlV1TrainingInput, direction="write"
                ),
                "trainingOutput": convert_and_respect_annotation_metadata(
                    object_=training_output, annotation=GoogleCloudMlV1TrainingOutput, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Job,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Job,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_locations_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1ListLocationsResponse]:
        """
        List all locations that provides at least one type of CMLE capability.

        Parameters
        ----------
        parent : str
            Required. The name of the project for which available locations are to be listed (since some locations might be whitelisted for specific projects).

        xgafv : typing.Optional[MlProjectsLocationsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        page_size : typing.Optional[int]
            Optional. The number of locations to retrieve per "page" of results. If there are more remaining results than this number, the response message will contain a valid value in the `next_page_token` field. The default value is 20, and the maximum page size is 100.

        page_token : typing.Optional[str]
            Optional. A page token to request the next page of results. You get the token from the `next_page_token` field of the response from the previous call.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1ListLocationsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/locations",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListLocationsResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListLocationsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_models_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1ListModelsResponse]:
        """
        Lists the models in a project. Each project can contain multiple models, and each model can have multiple versions. If there are no models that match the request parameters, the list request returns an empty response body: {}.

        Parameters
        ----------
        parent : str
            Required. The name of the project whose models are to be listed.

        xgafv : typing.Optional[MlProjectsModelsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        filter : typing.Optional[str]
            Optional. Specifies the subset of models to retrieve.

        page_size : typing.Optional[int]
            Optional. The number of models to retrieve per "page" of results. If there are more remaining results than this number, the response message will contain a valid value in the `next_page_token` field. The default value is 20, and the maximum page size is 100.

        page_token : typing.Optional[str]
            Optional. A page token to request the next page of results. You get the token from the `next_page_token` field of the response from the previous call.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1ListModelsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/models",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "filter": filter,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListModelsResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListModelsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_models_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        default_version: typing.Optional[GoogleCloudMlV1Version] = OMIT,
        description: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Dict[str, str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        online_prediction_console_logging: typing.Optional[bool] = OMIT,
        online_prediction_logging: typing.Optional[bool] = OMIT,
        regions: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1Model]:
        """
        Creates a model which will later contain one or more versions. You must add at least one version before you can request predictions from the model. Add versions by calling projects.models.versions.create.

        Parameters
        ----------
        parent : str
            Required. The project name.

        xgafv : typing.Optional[MlProjectsModelsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        default_version : typing.Optional[GoogleCloudMlV1Version]
            Output only. The default version of the model. This version will be used to handle prediction requests that do not specify a version. You can change the default version by calling projects.models.versions.setDefault.

        description : typing.Optional[str]
            Optional. The description specified for the model when it was created.

        etag : typing.Optional[str]
            `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a model from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform model updates in order to avoid race conditions: An `etag` is returned in the response to `GetModel`, and systems are expected to put that etag in the request to `UpdateModel` to ensure that their change will be applied to the model as intended.

        labels : typing.Optional[typing.Dict[str, str]]
            Optional. One or more labels that you can add, to organize your models. Each label is a key-value pair, where both the key and the value are arbitrary strings that you supply. For more information, see the documentation on using labels. Note that this field is not updatable for mls1* models.

        name : typing.Optional[str]
            Required. The name specified for the model when it was created. The model name must be unique within the project it is created in.

        online_prediction_console_logging : typing.Optional[bool]
            Optional. If true, online prediction nodes send `stderr` and `stdout` streams to Cloud Logging. These can be more verbose than the standard access logs (see `onlinePredictionLogging`) and can incur higher cost. However, they are helpful for debugging. Note that [logs may incur a cost](/stackdriver/pricing), especially if your project receives prediction requests at a high QPS. Estimate your costs before enabling this option. Default is false.

        online_prediction_logging : typing.Optional[bool]
            Optional. If true, online prediction access logs are sent to Cloud Logging. These logs are like standard server access logs, containing information like timestamp and latency for each request. Note that [logs may incur a cost](/stackdriver/pricing), especially if your project receives prediction requests at a high queries per second rate (QPS). Estimate your costs before enabling this option. Default is false.

        regions : typing.Optional[typing.Sequence[str]]
            Optional. The list of regions where the model is going to be deployed. Only one region per model is supported. Defaults to 'us-central1' if nothing is set. See the available regions for AI Platform services. Note: * No matter where a model is deployed, it can always be accessed by users from anywhere, both for online and batch prediction. * The region for a batch prediction job is set by the region field when submitting the batch prediction job and does not take its value from this field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1Model]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/models",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "defaultVersion": convert_and_respect_annotation_metadata(
                    object_=default_version, annotation=GoogleCloudMlV1Version, direction="write"
                ),
                "description": description,
                "etag": etag,
                "labels": labels,
                "name": name,
                "onlinePredictionConsoleLogging": online_prediction_console_logging,
                "onlinePredictionLogging": online_prediction_logging,
                "regions": regions,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Model,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Model,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_locations_studies_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1ListStudiesResponse]:
        """
        Lists all the studies in a region for an associated project.

        Parameters
        ----------
        parent : str
            Required. The project and location that the study belongs to. Format: projects/{project}/locations/{location}

        xgafv : typing.Optional[MlProjectsLocationsStudiesListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1ListStudiesResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/studies",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListStudiesResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListStudiesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_locations_studies_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        study_id: typing.Optional[str] = None,
        create_time: typing.Optional[str] = OMIT,
        inactive_reason: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        state: typing.Optional[GoogleCloudMlV1StudyState] = OMIT,
        study_config: typing.Optional[GoogleCloudMlV1StudyConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1Study]:
        """
        Creates a study.

        Parameters
        ----------
        parent : str
            Required. The project and location that the study belongs to. Format: projects/{project}/locations/{location}

        xgafv : typing.Optional[MlProjectsLocationsStudiesCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        study_id : typing.Optional[str]
            Required. The ID to use for the study, which will become the final component of the study's resource name.

        create_time : typing.Optional[str]
            Output only. Time at which the study was created.

        inactive_reason : typing.Optional[str]
            Output only. A human readable reason why the Study is inactive. This should be empty if a study is ACTIVE or COMPLETED.

        name : typing.Optional[str]
            Output only. The name of a study.

        state : typing.Optional[GoogleCloudMlV1StudyState]
            Output only. The detailed state of a study.

        study_config : typing.Optional[GoogleCloudMlV1StudyConfig]
            Required. Configuration of the study.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1Study]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/studies",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "studyId": study_id,
            },
            json={
                "createTime": create_time,
                "inactiveReason": inactive_reason,
                "name": name,
                "state": state,
                "studyConfig": convert_and_respect_annotation_metadata(
                    object_=study_config, annotation=GoogleCloudMlV1StudyConfig, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Study,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Study,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_locations_studies_trials_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1ListTrialsResponse]:
        """
        Lists the trials associated with a study.

        Parameters
        ----------
        parent : str
            Required. The name of the study that the trial belongs to.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1ListTrialsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/trials",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListTrialsResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListTrialsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_locations_studies_trials_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        client_id: typing.Optional[str] = OMIT,
        end_time: typing.Optional[str] = OMIT,
        final_measurement: typing.Optional[GoogleCloudMlV1Measurement] = OMIT,
        infeasible_reason: typing.Optional[str] = OMIT,
        measurements: typing.Optional[typing.Sequence[GoogleCloudMlV1Measurement]] = OMIT,
        name: typing.Optional[str] = OMIT,
        parameters: typing.Optional[typing.Sequence[GoogleCloudMlV1TrialParameter]] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        state: typing.Optional[GoogleCloudMlV1TrialState] = OMIT,
        trial_infeasible: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1Trial]:
        """
        Adds a user provided trial to a study.

        Parameters
        ----------
        parent : str
            Required. The name of the study that the trial belongs to.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        client_id : typing.Optional[str]
            Output only. The identifier of the client that originally requested this trial.

        end_time : typing.Optional[str]
            Output only. Time at which the trial's status changed to COMPLETED.

        final_measurement : typing.Optional[GoogleCloudMlV1Measurement]
            The final measurement containing the objective value.

        infeasible_reason : typing.Optional[str]
            Output only. A human readable string describing why the trial is infeasible. This should only be set if trial_infeasible is true.

        measurements : typing.Optional[typing.Sequence[GoogleCloudMlV1Measurement]]
            A list of measurements that are strictly lexicographically ordered by their induced tuples (steps, elapsed_time). These are used for early stopping computations.

        name : typing.Optional[str]
            Output only. Name of the trial assigned by the service.

        parameters : typing.Optional[typing.Sequence[GoogleCloudMlV1TrialParameter]]
            The parameters of the trial.

        start_time : typing.Optional[str]
            Output only. Time at which the trial was started.

        state : typing.Optional[GoogleCloudMlV1TrialState]
            The detailed state of a trial.

        trial_infeasible : typing.Optional[bool]
            Output only. If true, the parameters in this trial are not attempted again.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1Trial]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/trials",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "clientId": client_id,
                "endTime": end_time,
                "finalMeasurement": convert_and_respect_annotation_metadata(
                    object_=final_measurement, annotation=GoogleCloudMlV1Measurement, direction="write"
                ),
                "infeasibleReason": infeasible_reason,
                "measurements": convert_and_respect_annotation_metadata(
                    object_=measurements, annotation=typing.Sequence[GoogleCloudMlV1Measurement], direction="write"
                ),
                "name": name,
                "parameters": convert_and_respect_annotation_metadata(
                    object_=parameters, annotation=typing.Sequence[GoogleCloudMlV1TrialParameter], direction="write"
                ),
                "startTime": start_time,
                "state": state,
                "trialInfeasible": trial_infeasible,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1Trial,
                    parse_obj_as(
                        type_=GoogleCloudMlV1Trial,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_locations_studies_trials_list_optimal_trials(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1ListOptimalTrialsResponse]:
        """
        Lists the pareto-optimal trials for multi-objective study or the optimal trials for single-objective study. The definition of pareto-optimal can be checked in wiki page. https://en.wikipedia.org/wiki/Pareto_efficiency

        Parameters
        ----------
        parent : str
            Required. The name of the study that the pareto-optimal trial belongs to.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsListOptimalTrialsRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1ListOptimalTrialsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/trials:listOptimalTrials",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={},
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListOptimalTrialsResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListOptimalTrialsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_locations_studies_trials_suggest(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsLocationsStudiesTrialsSuggestRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsLocationsStudiesTrialsSuggestRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        client_id: typing.Optional[str] = OMIT,
        suggestion_count: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleLongrunningOperation]:
        """
        Adds one or more trials to a study, with parameter values suggested by AI Platform Vizier. Returns a long-running operation associated with the generation of trial suggestions. When this long-running operation succeeds, it will contain a SuggestTrialsResponse.

        Parameters
        ----------
        parent : str
            Required. The name of the study that the trial belongs to.

        xgafv : typing.Optional[MlProjectsLocationsStudiesTrialsSuggestRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsLocationsStudiesTrialsSuggestRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        client_id : typing.Optional[str]
            Required. The identifier of the client that is requesting the suggestion. If multiple SuggestTrialsRequests have the same `client_id`, the service will return the identical suggested trial if the trial is pending, and provide a new trial if the last suggested trial was completed.

        suggestion_count : typing.Optional[int]
            Required. The number of suggestions requested.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/trials:suggest",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "clientId": client_id,
                "suggestionCount": suggestion_count,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_models_versions_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsVersionsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsVersionsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleCloudMlV1ListVersionsResponse]:
        """
        Gets basic information about all the versions of a model. If you expect that a model has many versions, or if you need to handle only a limited number of results at a time, you can request that the list be retrieved in batches (called pages). If there are no versions that match the request parameters, the list request returns an empty response body: {}.

        Parameters
        ----------
        parent : str
            Required. The name of the model for which to list the version.

        xgafv : typing.Optional[MlProjectsModelsVersionsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsVersionsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        filter : typing.Optional[str]
            Optional. Specifies the subset of versions to retrieve.

        page_size : typing.Optional[int]
            Optional. The number of versions to retrieve per "page" of results. If there are more remaining results than this number, the response message will contain a valid value in the `next_page_token` field. The default value is 20, and the maximum page size is 100.

        page_token : typing.Optional[str]
            Optional. A page token to request the next page of results. You get the token from the `next_page_token` field of the response from the previous call.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleCloudMlV1ListVersionsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/versions",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "filter": filter,
                "pageSize": page_size,
                "pageToken": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleCloudMlV1ListVersionsResponse,
                    parse_obj_as(
                        type_=GoogleCloudMlV1ListVersionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_models_versions_create(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsVersionsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsVersionsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        accelerator_config: typing.Optional[GoogleCloudMlV1AcceleratorConfig] = OMIT,
        auto_scaling: typing.Optional[GoogleCloudMlV1AutoScaling] = OMIT,
        container: typing.Optional[GoogleCloudMlV1ContainerSpec] = OMIT,
        create_time: typing.Optional[str] = OMIT,
        deployment_uri: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        error_message: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        explanation_config: typing.Optional[GoogleCloudMlV1ExplanationConfig] = OMIT,
        framework: typing.Optional[GoogleCloudMlV1VersionFramework] = OMIT,
        is_default: typing.Optional[bool] = OMIT,
        labels: typing.Optional[typing.Dict[str, str]] = OMIT,
        last_migration_model_id: typing.Optional[str] = OMIT,
        last_migration_time: typing.Optional[str] = OMIT,
        last_use_time: typing.Optional[str] = OMIT,
        machine_type: typing.Optional[str] = OMIT,
        manual_scaling: typing.Optional[GoogleCloudMlV1ManualScaling] = OMIT,
        name: typing.Optional[str] = OMIT,
        package_uris: typing.Optional[typing.Sequence[str]] = OMIT,
        prediction_class: typing.Optional[str] = OMIT,
        python_version: typing.Optional[str] = OMIT,
        request_logging_config: typing.Optional[GoogleCloudMlV1RequestLoggingConfig] = OMIT,
        routes: typing.Optional[GoogleCloudMlV1RouteMap] = OMIT,
        runtime_version: typing.Optional[str] = OMIT,
        service_account: typing.Optional[str] = OMIT,
        state: typing.Optional[GoogleCloudMlV1VersionState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleLongrunningOperation]:
        """
        Creates a new version of a model from a trained TensorFlow model. If the version created in the cloud by this call is the first deployed version of the specified model, it will be made the default version of the model. When you add a version to a model that already has one or more versions, the default version does not automatically change. If you want a new version to be the default, you must call projects.models.versions.setDefault.

        Parameters
        ----------
        parent : str
            Required. The name of the model.

        xgafv : typing.Optional[MlProjectsModelsVersionsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsVersionsCreateRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        accelerator_config : typing.Optional[GoogleCloudMlV1AcceleratorConfig]
            Optional. Accelerator config for using GPUs for online prediction (beta). Only specify this field if you have specified a Compute Engine (N1) machine type in the `machineType` field. Learn more about [using GPUs for online prediction](/ml-engine/docs/machine-types-online-prediction#gpus).

        auto_scaling : typing.Optional[GoogleCloudMlV1AutoScaling]
            Automatically scale the number of nodes used to serve the model in response to increases and decreases in traffic. Care should be taken to ramp up traffic according to the model's ability to scale or you will start seeing increases in latency and 429 response codes.

        container : typing.Optional[GoogleCloudMlV1ContainerSpec]
            Optional. Specifies a custom container to use for serving predictions. If you specify this field, then `machineType` is required. If you specify this field, then `deploymentUri` is optional. If you specify this field, then you must not specify `runtimeVersion`, `packageUris`, `framework`, `pythonVersion`, or `predictionClass`.

        create_time : typing.Optional[str]
            Output only. The time the version was created.

        deployment_uri : typing.Optional[str]
            The Cloud Storage URI of a directory containing trained model artifacts to be used to create the model version. See the [guide to deploying models](/ai-platform/prediction/docs/deploying-models) for more information. The total number of files under this directory must not exceed 1000. During projects.models.versions.create, AI Platform Prediction copies all files from the specified directory to a location managed by the service. From then on, AI Platform Prediction uses these copies of the model artifacts to serve predictions, not the original files in Cloud Storage, so this location is useful only as a historical record. If you specify container, then this field is optional. Otherwise, it is required. Learn [how to use this field with a custom container](/ai-platform/prediction/docs/custom-container-requirements#artifacts).

        description : typing.Optional[str]
            Optional. The description specified for the version when it was created.

        error_message : typing.Optional[str]
            Output only. The details of a failure or a cancellation.

        etag : typing.Optional[str]
            `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a model from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform model updates in order to avoid race conditions: An `etag` is returned in the response to `GetVersion`, and systems are expected to put that etag in the request to `UpdateVersion` to ensure that their change will be applied to the model as intended.

        explanation_config : typing.Optional[GoogleCloudMlV1ExplanationConfig]
            Optional. Configures explainability features on the model's version. Some explanation features require additional metadata to be loaded as part of the model payload.

        framework : typing.Optional[GoogleCloudMlV1VersionFramework]
            Optional. The machine learning framework AI Platform uses to train this version of the model. Valid values are `TENSORFLOW`, `SCIKIT_LEARN`, `XGBOOST`. If you do not specify a framework, AI Platform will analyze files in the deployment_uri to determine a framework. If you choose `SCIKIT_LEARN` or `XGBOOST`, you must also set the runtime version of the model to 1.4 or greater. Do **not** specify a framework if you're deploying a [custom prediction routine](/ai-platform/prediction/docs/custom-prediction-routines) or if you're using a [custom container](/ai-platform/prediction/docs/use-custom-container).

        is_default : typing.Optional[bool]
            Output only. If true, this version will be used to handle prediction requests that do not specify a version. You can change the default version by calling projects.methods.versions.setDefault.

        labels : typing.Optional[typing.Dict[str, str]]
            Optional. One or more labels that you can add, to organize your model versions. Each label is a key-value pair, where both the key and the value are arbitrary strings that you supply. For more information, see the documentation on using labels. Note that this field is not updatable for mls1* models.

        last_migration_model_id : typing.Optional[str]
            Output only. The [AI Platform (Unified) `Model`](https://cloud.google.com/ai-platform-unified/docs/reference/rest/v1beta1/projects.locations.models) ID for the last [model migration](https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified).

        last_migration_time : typing.Optional[str]
            Output only. The last time this version was successfully [migrated to AI Platform (Unified)](https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified).

        last_use_time : typing.Optional[str]
            Output only. The time the version was last used for prediction.

        machine_type : typing.Optional[str]
            Optional. The type of machine on which to serve the model. Currently only applies to online prediction service. To learn about valid values for this field, read [Choosing a machine type for online prediction](/ai-platform/prediction/docs/machine-types-online-prediction). If this field is not specified and you are using a [regional endpoint](/ai-platform/prediction/docs/regional-endpoints), then the machine type defaults to `n1-standard-2`. If this field is not specified and you are using the global endpoint (`ml.googleapis.com`), then the machine type defaults to `mls1-c1-m2`.

        manual_scaling : typing.Optional[GoogleCloudMlV1ManualScaling]
            Manually select the number of nodes to use for serving the model. You should generally use `auto_scaling` with an appropriate `min_nodes` instead, but this option is available if you want more predictable billing. Beware that latency and error rates will increase if the traffic exceeds that capability of the system to serve it based on the selected number of nodes.

        name : typing.Optional[str]
            Required. The name specified for the version when it was created. The version name must be unique within the model it is created in.

        package_uris : typing.Optional[typing.Sequence[str]]
            Optional. Cloud Storage paths (`gs://…`) of packages for [custom prediction routines](/ml-engine/docs/tensorflow/custom-prediction-routines) or [scikit-learn pipelines with custom code](/ml-engine/docs/scikit/exporting-for-prediction#custom-pipeline-code). For a custom prediction routine, one of these packages must contain your Predictor class (see [`predictionClass`](#Version.FIELDS.prediction_class)). Additionally, include any dependencies used by your Predictor or scikit-learn pipeline uses that are not already included in your selected [runtime version](/ml-engine/docs/tensorflow/runtime-version-list). If you specify this field, you must also set [`runtimeVersion`](#Version.FIELDS.runtime_version) to 1.4 or greater.

        prediction_class : typing.Optional[str]
            Optional. The fully qualified name (module_name.class_name) of a class that implements the Predictor interface described in this reference field. The module containing this class should be included in a package provided to the [`packageUris` field](#Version.FIELDS.package_uris). Specify this field if and only if you are deploying a [custom prediction routine (beta)](/ml-engine/docs/tensorflow/custom-prediction-routines). If you specify this field, you must set [`runtimeVersion`](#Version.FIELDS.runtime_version) to 1.4 or greater and you must set `machineType` to a [legacy (MLS1) machine type](/ml-engine/docs/machine-types-online-prediction). The following code sample provides the Predictor interface: class Predictor(object): \"""Interface for constructing custom predictors.\""" def predict(self, instances, **kwargs): \"""Performs custom prediction. Instances are the decoded values from the request. They have already been deserialized from JSON. Args: instances: A list of prediction input instances. **kwargs: A dictionary of keyword args provided as additional fields on the predict request body. Returns: A list of outputs containing the prediction results. This list must be JSON serializable. \""" raise NotImplementedError() @classmethod def from_path(cls, model_dir): \"""Creates an instance of Predictor using the given path. Loading of the predictor should be done in this method. Args: model_dir: The local directory that contains the exported model file along with any additional files uploaded when creating the version resource. Returns: An instance implementing this Predictor class. \""" raise NotImplementedError() Learn more about [the Predictor interface and custom prediction routines](/ml-engine/docs/tensorflow/custom-prediction-routines).

        python_version : typing.Optional[str]
            Required. The version of Python used in prediction. The following Python versions are available: * Python '3.7' is available when `runtime_version` is set to '1.15' or later. * Python '3.5' is available when `runtime_version` is set to a version from '1.4' to '1.14'. * Python '2.7' is available when `runtime_version` is set to '1.15' or earlier. Read more about the Python versions available for [each runtime version](/ml-engine/docs/runtime-version-list).

        request_logging_config : typing.Optional[GoogleCloudMlV1RequestLoggingConfig]
            Optional. *Only* specify this field in a projects.models.versions.patch request. Specifying it in a projects.models.versions.create request has no effect. Configures the request-response pair logging on predictions from this Version.

        routes : typing.Optional[GoogleCloudMlV1RouteMap]
            Optional. Specifies paths on a custom container's HTTP server where AI Platform Prediction sends certain requests. If you specify this field, then you must also specify the `container` field. If you specify the `container` field and do not specify this field, it defaults to the following: ```json { "predict": "/v1/models/MODEL/versions/VERSION:predict", "health": "/v1/models/MODEL/versions/VERSION" } ``` See RouteMap for more details about these default values.

        runtime_version : typing.Optional[str]
            Required. The AI Platform runtime version to use for this deployment. For more information, see the [runtime version list](/ml-engine/docs/runtime-version-list) and [how to manage runtime versions](/ml-engine/docs/versioning).

        service_account : typing.Optional[str]
            Optional. Specifies the service account for resource access control. If you specify this field, then you must also specify either the `containerSpec` or the `predictionClass` field. Learn more about [using a custom service account](/ai-platform/prediction/docs/custom-service-account).

        state : typing.Optional[GoogleCloudMlV1VersionState]
            Output only. The state of a version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleLongrunningOperation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(parent)}/versions",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "acceleratorConfig": convert_and_respect_annotation_metadata(
                    object_=accelerator_config, annotation=GoogleCloudMlV1AcceleratorConfig, direction="write"
                ),
                "autoScaling": convert_and_respect_annotation_metadata(
                    object_=auto_scaling, annotation=GoogleCloudMlV1AutoScaling, direction="write"
                ),
                "container": convert_and_respect_annotation_metadata(
                    object_=container, annotation=GoogleCloudMlV1ContainerSpec, direction="write"
                ),
                "createTime": create_time,
                "deploymentUri": deployment_uri,
                "description": description,
                "errorMessage": error_message,
                "etag": etag,
                "explanationConfig": convert_and_respect_annotation_metadata(
                    object_=explanation_config, annotation=GoogleCloudMlV1ExplanationConfig, direction="write"
                ),
                "framework": framework,
                "isDefault": is_default,
                "labels": labels,
                "lastMigrationModelId": last_migration_model_id,
                "lastMigrationTime": last_migration_time,
                "lastUseTime": last_use_time,
                "machineType": machine_type,
                "manualScaling": convert_and_respect_annotation_metadata(
                    object_=manual_scaling, annotation=GoogleCloudMlV1ManualScaling, direction="write"
                ),
                "name": name,
                "packageUris": package_uris,
                "predictionClass": prediction_class,
                "pythonVersion": python_version,
                "requestLoggingConfig": convert_and_respect_annotation_metadata(
                    object_=request_logging_config, annotation=GoogleCloudMlV1RequestLoggingConfig, direction="write"
                ),
                "routes": convert_and_respect_annotation_metadata(
                    object_=routes, annotation=GoogleCloudMlV1RouteMap, direction="write"
                ),
                "runtimeVersion": runtime_version,
                "serviceAccount": service_account,
                "state": state,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleLongrunningOperation,
                    parse_obj_as(
                        type_=GoogleLongrunningOperation,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_models_get_iam_policy(
        self,
        resource: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsGetIamPolicyRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsGetIamPolicyRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        options_requested_policy_version: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleIamV1Policy]:
        """
        Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.

        Parameters
        ----------
        resource : str
            REQUIRED: The resource for which the policy is being requested. See [Resource names](https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field.

        xgafv : typing.Optional[MlProjectsModelsGetIamPolicyRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsGetIamPolicyRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        options_requested_policy_version : typing.Optional[int]
            Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the [IAM documentation](https://cloud.google.com/iam/help/conditions/resource-policies).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleIamV1Policy]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(resource)}:getIamPolicy",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "options.requestedPolicyVersion": options_requested_policy_version,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleIamV1Policy,
                    parse_obj_as(
                        type_=GoogleIamV1Policy,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_models_set_iam_policy(
        self,
        resource: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsSetIamPolicyRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsSetIamPolicyRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        policy: typing.Optional[GoogleIamV1Policy] = OMIT,
        update_mask: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleIamV1Policy]:
        """
        Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.

        Parameters
        ----------
        resource : str
            REQUIRED: The resource for which the policy is being specified. See [Resource names](https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field.

        xgafv : typing.Optional[MlProjectsModelsSetIamPolicyRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsSetIamPolicyRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        policy : typing.Optional[GoogleIamV1Policy]
            REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them.

        update_mask : typing.Optional[str]
            OPTIONAL: A FieldMask specifying which fields of the policy to modify. Only the fields in the mask will be modified. If no mask is provided, the following default mask is used: `paths: "bindings, etag"`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleIamV1Policy]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(resource)}:setIamPolicy",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "policy": convert_and_respect_annotation_metadata(
                    object_=policy, annotation=GoogleIamV1Policy, direction="write"
                ),
                "updateMask": update_mask,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleIamV1Policy,
                    parse_obj_as(
                        type_=GoogleIamV1Policy,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ml_projects_models_test_iam_permissions(
        self,
        resource: str,
        *,
        xgafv: typing.Optional[MlProjectsModelsTestIamPermissionsRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[MlProjectsModelsTestIamPermissionsRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        permissions: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleIamV1TestIamPermissionsResponse]:
        """
        Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.

        Parameters
        ----------
        resource : str
            REQUIRED: The resource for which the policy detail is being requested. See [Resource names](https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field.

        xgafv : typing.Optional[MlProjectsModelsTestIamPermissionsRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[MlProjectsModelsTestIamPermissionsRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        permissions : typing.Optional[typing.Sequence[str]]
            The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see [IAM Overview](https://cloud.google.com/iam/docs/overview#permissions).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleIamV1TestIamPermissionsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(resource)}:testIamPermissions",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "permissions": permissions,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleIamV1TestIamPermissionsResponse,
                    parse_obj_as(
                        type_=GoogleIamV1TestIamPermissionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
