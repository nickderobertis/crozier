



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .api_server_envelope_list_task_get import ApiServerEnvelopeListTaskGet
    from .argument_types import ArgumentTypes
    from .batch_get_job_metadata_response import BatchGetJobMetadataResponse
    from .client_file_upload_data import ClientFileUploadData
    from .cluster_id import ClusterId
    from .e_tag import ETag
    from .error_dict import ErrorDict
    from .error_dict_loc_item import ErrorDictLocItem
    from .error_get import ErrorGet
    from .file import File
    from .file_id_str import FileIdStr
    from .file_upload_completion_body import FileUploadCompletionBody
    from .file_upload_data import FileUploadData
    from .first_name_str import FirstNameStr
    from .function_job_collection_status import FunctionJobCollectionStatus
    from .function_job_status import FunctionJobStatus
    from .get_credit_price_legacy import GetCreditPriceLegacy
    from .group_id_int import GroupIdInt
    from .groups import Groups
    from .http_validation_error import HttpValidationError
    from .input_message import InputMessage
    from .input_message_role import InputMessageRole
    from .job import Job
    from .job_encryption_inputs import JobEncryptionInputs
    from .job_id import JobId
    from .job_inputs import JobInputs
    from .job_log import JobLog
    from .job_logs_map import JobLogsMap
    from .job_metadata import JobMetadata
    from .job_metadata_update import JobMetadataUpdate
    from .job_outputs import JobOutputs
    from .job_status import JobStatus
    from .json_function_input_schema import JsonFunctionInputSchema
    from .json_function_output_schema import JsonFunctionOutputSchema
    from .keyword_arguments import KeywordArguments
    from .last_name_str import LastNameStr
    from .licensed_item_checkout_get import LicensedItemCheckoutGet
    from .licensed_item_get import LicensedItemGet
    from .licensed_resource import LicensedResource
    from .licensed_resource_source import LicensedResourceSource
    from .licensed_resource_source_features_dict import LicensedResourceSourceFeaturesDict
    from .licensed_resource_source_protection import LicensedResourceSourceProtection
    from .licensed_resource_type import LicensedResourceType
    from .links import Links
    from .log_level_int import LogLevelInt
    from .log_link import LogLink
    from .log_message_str import LogMessageStr
    from .long_truncated_str import LongTruncatedStr
    from .lower_case_email_str import LowerCaseEmailStr
    from .meta import Meta
    from .meta_value_type import MetaValueType
    from .one_page_solver_port import OnePageSolverPort
    from .one_page_study_port import OnePageStudyPort
    from .output_message import OutputMessage
    from .output_message_role import OutputMessageRole
    from .output_message_status import OutputMessageStatus
    from .output_message_type import OutputMessageType
    from .output_text_content import OutputTextContent
    from .output_text_content_type import OutputTextContentType
    from .page_annotated_union_registered_project_function_job_registered_python_code_function_job_registered_solver_function_job_field_info_annotation_none_type_required_true_discriminator_function_class import (
        PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
    )
    from .page_annotated_union_registered_project_function_job_registered_python_code_function_job_registered_solver_function_job_field_info_annotation_none_type_required_true_discriminator_function_class_items_item import (
        PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem,
        PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Project,
        PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_PythonCode,
        PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Solver,
    )
    from .page_annotated_union_registered_project_function_registered_python_code_function_registered_solver_function_field_info_annotation_none_type_required_true_discriminator_function_class import (
        PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass,
    )
    from .page_annotated_union_registered_project_function_registered_python_code_function_registered_solver_function_field_info_annotation_none_type_required_true_discriminator_function_class_items_item import (
        PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem,
        PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Project,
        PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_PythonCode,
        PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Solver,
    )
    from .page_file import PageFile
    from .page_job import PageJob
    from .page_licensed_item_get import PageLicensedItemGet
    from .page_program import PageProgram
    from .page_registered_function_job_collection import PageRegisteredFunctionJobCollection
    from .page_registered_function_job_withor_without_status import PageRegisteredFunctionJobWithorWithoutStatus
    from .page_registered_function_job_withor_without_status_items_item import (
        PageRegisteredFunctionJobWithorWithoutStatusItemsItem,
    )
    from .page_registered_function_job_withor_without_status_items_item_one import (
        PageRegisteredFunctionJobWithorWithoutStatusItemsItemOne,
        PageRegisteredFunctionJobWithorWithoutStatusItemsItemOne_Project,
        PageRegisteredFunctionJobWithorWithoutStatusItemsItemOne_PythonCode,
        PageRegisteredFunctionJobWithorWithoutStatusItemsItemOne_Solver,
    )
    from .page_registered_function_job_withor_without_status_items_item_zero import (
        PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero,
        PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_Project,
        PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_PythonCode,
        PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_Solver,
    )
    from .page_solver import PageSolver
    from .page_study import PageStudy
    from .percentage_int import PercentageInt
    from .pricing_plan_classification import PricingPlanClassification
    from .pricing_unit_get_legacy import PricingUnitGetLegacy
    from .profile import Profile
    from .program import Program
    from .project_function import ProjectFunction
    from .project_function_input_schema import (
        ProjectFunctionInputSchema,
        ProjectFunctionInputSchema_ApplicationSchemaJson,
    )
    from .project_function_job import ProjectFunctionJob
    from .project_function_output_schema import (
        ProjectFunctionOutputSchema,
        ProjectFunctionOutputSchema_ApplicationSchemaJson,
    )
    from .python_code_function import PythonCodeFunction
    from .python_code_function_input_schema import (
        PythonCodeFunctionInputSchema,
        PythonCodeFunctionInputSchema_ApplicationSchemaJson,
    )
    from .python_code_function_job import PythonCodeFunctionJob
    from .python_code_function_output_schema import (
        PythonCodeFunctionOutputSchema,
        PythonCodeFunctionOutputSchema_ApplicationSchemaJson,
    )
    from .registered_function_job_collection import RegisteredFunctionJobCollection
    from .registered_project_function import RegisteredProjectFunction
    from .registered_project_function_input_schema import (
        RegisteredProjectFunctionInputSchema,
        RegisteredProjectFunctionInputSchema_ApplicationSchemaJson,
    )
    from .registered_project_function_job import RegisteredProjectFunctionJob
    from .registered_project_function_job_with_status import RegisteredProjectFunctionJobWithStatus
    from .registered_project_function_output_schema import (
        RegisteredProjectFunctionOutputSchema,
        RegisteredProjectFunctionOutputSchema_ApplicationSchemaJson,
    )
    from .registered_python_code_function import RegisteredPythonCodeFunction
    from .registered_python_code_function_input_schema import (
        RegisteredPythonCodeFunctionInputSchema,
        RegisteredPythonCodeFunctionInputSchema_ApplicationSchemaJson,
    )
    from .registered_python_code_function_job import RegisteredPythonCodeFunctionJob
    from .registered_python_code_function_job_with_status import RegisteredPythonCodeFunctionJobWithStatus
    from .registered_python_code_function_output_schema import (
        RegisteredPythonCodeFunctionOutputSchema,
        RegisteredPythonCodeFunctionOutputSchema_ApplicationSchemaJson,
    )
    from .registered_solver_function import RegisteredSolverFunction
    from .registered_solver_function_input_schema import (
        RegisteredSolverFunctionInputSchema,
        RegisteredSolverFunctionInputSchema_ApplicationSchemaJson,
    )
    from .registered_solver_function_job import RegisteredSolverFunctionJob
    from .registered_solver_function_job_with_status import RegisteredSolverFunctionJobWithStatus
    from .registered_solver_function_output_schema import (
        RegisteredSolverFunctionOutputSchema,
        RegisteredSolverFunctionOutputSchema_ApplicationSchemaJson,
    )
    from .response_format_json_schema_type import ResponseFormatJsonSchemaType
    from .response_format_text import ResponseFormatText
    from .response_format_text_type import ResponseFormatTextType
    from .response_object import ResponseObject
    from .response_object_type import ResponseObjectType
    from .response_status import ResponseStatus
    from .root_key_str import RootKeyStr
    from .running_state import RunningState
    from .service_pricing_plan_get_legacy import ServicePricingPlanGetLegacy
    from .short_truncated_str import ShortTruncatedStr
    from .solver import Solver
    from .solver_function import SolverFunction
    from .solver_function_input_schema import SolverFunctionInputSchema, SolverFunctionInputSchema_ApplicationSchemaJson
    from .solver_function_job import SolverFunctionJob
    from .solver_function_output_schema import (
        SolverFunctionOutputSchema,
        SolverFunctionOutputSchema_ApplicationSchemaJson,
    )
    from .solver_port import SolverPort
    from .solver_port_kind import SolverPortKind
    from .study import Study
    from .study_port import StudyPort
    from .study_port_kind import StudyPortKind
    from .supported_locale import SupportedLocale
    from .task_get import TaskGet
    from .task_progress import TaskProgress
    from .task_result import TaskResult
    from .task_status import TaskStatus
    from .text_param import TextParam
    from .text_param_format import TextParamFormat, TextParamFormat_JsonSchema, TextParamFormat_Text
    from .text_response_format_json_schema import TextResponseFormatJsonSchema
    from .unit_extra_info_tier import UnitExtraInfoTier
    from .upload_links import UploadLinks
    from .uploaded_part import UploadedPart
    from .user_file import UserFile
    from .user_file_to_program_job import UserFileToProgramJob
    from .user_id_int import UserIdInt
    from .user_role_enum import UserRoleEnum
    from .users_group import UsersGroup
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .wallet_get_with_available_credits_legacy import WalletGetWithAvailableCreditsLegacy
    from .wallet_id_int import WalletIdInt
    from .wallet_status import WalletStatus
_dynamic_imports: typing.Dict[str, str] = {
    "ApiServerEnvelopeListTaskGet": ".api_server_envelope_list_task_get",
    "ArgumentTypes": ".argument_types",
    "BatchGetJobMetadataResponse": ".batch_get_job_metadata_response",
    "ClientFileUploadData": ".client_file_upload_data",
    "ClusterId": ".cluster_id",
    "ETag": ".e_tag",
    "ErrorDict": ".error_dict",
    "ErrorDictLocItem": ".error_dict_loc_item",
    "ErrorGet": ".error_get",
    "File": ".file",
    "FileIdStr": ".file_id_str",
    "FileUploadCompletionBody": ".file_upload_completion_body",
    "FileUploadData": ".file_upload_data",
    "FirstNameStr": ".first_name_str",
    "FunctionJobCollectionStatus": ".function_job_collection_status",
    "FunctionJobStatus": ".function_job_status",
    "GetCreditPriceLegacy": ".get_credit_price_legacy",
    "GroupIdInt": ".group_id_int",
    "Groups": ".groups",
    "HttpValidationError": ".http_validation_error",
    "InputMessage": ".input_message",
    "InputMessageRole": ".input_message_role",
    "Job": ".job",
    "JobEncryptionInputs": ".job_encryption_inputs",
    "JobId": ".job_id",
    "JobInputs": ".job_inputs",
    "JobLog": ".job_log",
    "JobLogsMap": ".job_logs_map",
    "JobMetadata": ".job_metadata",
    "JobMetadataUpdate": ".job_metadata_update",
    "JobOutputs": ".job_outputs",
    "JobStatus": ".job_status",
    "JsonFunctionInputSchema": ".json_function_input_schema",
    "JsonFunctionOutputSchema": ".json_function_output_schema",
    "KeywordArguments": ".keyword_arguments",
    "LastNameStr": ".last_name_str",
    "LicensedItemCheckoutGet": ".licensed_item_checkout_get",
    "LicensedItemGet": ".licensed_item_get",
    "LicensedResource": ".licensed_resource",
    "LicensedResourceSource": ".licensed_resource_source",
    "LicensedResourceSourceFeaturesDict": ".licensed_resource_source_features_dict",
    "LicensedResourceSourceProtection": ".licensed_resource_source_protection",
    "LicensedResourceType": ".licensed_resource_type",
    "Links": ".links",
    "LogLevelInt": ".log_level_int",
    "LogLink": ".log_link",
    "LogMessageStr": ".log_message_str",
    "LongTruncatedStr": ".long_truncated_str",
    "LowerCaseEmailStr": ".lower_case_email_str",
    "Meta": ".meta",
    "MetaValueType": ".meta_value_type",
    "OnePageSolverPort": ".one_page_solver_port",
    "OnePageStudyPort": ".one_page_study_port",
    "OutputMessage": ".output_message",
    "OutputMessageRole": ".output_message_role",
    "OutputMessageStatus": ".output_message_status",
    "OutputMessageType": ".output_message_type",
    "OutputTextContent": ".output_text_content",
    "OutputTextContentType": ".output_text_content_type",
    "PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass": ".page_annotated_union_registered_project_function_job_registered_python_code_function_job_registered_solver_function_job_field_info_annotation_none_type_required_true_discriminator_function_class",
    "PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem": ".page_annotated_union_registered_project_function_job_registered_python_code_function_job_registered_solver_function_job_field_info_annotation_none_type_required_true_discriminator_function_class_items_item",
    "PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Project": ".page_annotated_union_registered_project_function_job_registered_python_code_function_job_registered_solver_function_job_field_info_annotation_none_type_required_true_discriminator_function_class_items_item",
    "PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_PythonCode": ".page_annotated_union_registered_project_function_job_registered_python_code_function_job_registered_solver_function_job_field_info_annotation_none_type_required_true_discriminator_function_class_items_item",
    "PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Solver": ".page_annotated_union_registered_project_function_job_registered_python_code_function_job_registered_solver_function_job_field_info_annotation_none_type_required_true_discriminator_function_class_items_item",
    "PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass": ".page_annotated_union_registered_project_function_registered_python_code_function_registered_solver_function_field_info_annotation_none_type_required_true_discriminator_function_class",
    "PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem": ".page_annotated_union_registered_project_function_registered_python_code_function_registered_solver_function_field_info_annotation_none_type_required_true_discriminator_function_class_items_item",
    "PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Project": ".page_annotated_union_registered_project_function_registered_python_code_function_registered_solver_function_field_info_annotation_none_type_required_true_discriminator_function_class_items_item",
    "PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_PythonCode": ".page_annotated_union_registered_project_function_registered_python_code_function_registered_solver_function_field_info_annotation_none_type_required_true_discriminator_function_class_items_item",
    "PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Solver": ".page_annotated_union_registered_project_function_registered_python_code_function_registered_solver_function_field_info_annotation_none_type_required_true_discriminator_function_class_items_item",
    "PageFile": ".page_file",
    "PageJob": ".page_job",
    "PageLicensedItemGet": ".page_licensed_item_get",
    "PageProgram": ".page_program",
    "PageRegisteredFunctionJobCollection": ".page_registered_function_job_collection",
    "PageRegisteredFunctionJobWithorWithoutStatus": ".page_registered_function_job_withor_without_status",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItem": ".page_registered_function_job_withor_without_status_items_item",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemOne": ".page_registered_function_job_withor_without_status_items_item_one",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemOne_Project": ".page_registered_function_job_withor_without_status_items_item_one",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemOne_PythonCode": ".page_registered_function_job_withor_without_status_items_item_one",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemOne_Solver": ".page_registered_function_job_withor_without_status_items_item_one",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero": ".page_registered_function_job_withor_without_status_items_item_zero",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_Project": ".page_registered_function_job_withor_without_status_items_item_zero",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_PythonCode": ".page_registered_function_job_withor_without_status_items_item_zero",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_Solver": ".page_registered_function_job_withor_without_status_items_item_zero",
    "PageSolver": ".page_solver",
    "PageStudy": ".page_study",
    "PercentageInt": ".percentage_int",
    "PricingPlanClassification": ".pricing_plan_classification",
    "PricingUnitGetLegacy": ".pricing_unit_get_legacy",
    "Profile": ".profile",
    "Program": ".program",
    "ProjectFunction": ".project_function",
    "ProjectFunctionInputSchema": ".project_function_input_schema",
    "ProjectFunctionInputSchema_ApplicationSchemaJson": ".project_function_input_schema",
    "ProjectFunctionJob": ".project_function_job",
    "ProjectFunctionOutputSchema": ".project_function_output_schema",
    "ProjectFunctionOutputSchema_ApplicationSchemaJson": ".project_function_output_schema",
    "PythonCodeFunction": ".python_code_function",
    "PythonCodeFunctionInputSchema": ".python_code_function_input_schema",
    "PythonCodeFunctionInputSchema_ApplicationSchemaJson": ".python_code_function_input_schema",
    "PythonCodeFunctionJob": ".python_code_function_job",
    "PythonCodeFunctionOutputSchema": ".python_code_function_output_schema",
    "PythonCodeFunctionOutputSchema_ApplicationSchemaJson": ".python_code_function_output_schema",
    "RegisteredFunctionJobCollection": ".registered_function_job_collection",
    "RegisteredProjectFunction": ".registered_project_function",
    "RegisteredProjectFunctionInputSchema": ".registered_project_function_input_schema",
    "RegisteredProjectFunctionInputSchema_ApplicationSchemaJson": ".registered_project_function_input_schema",
    "RegisteredProjectFunctionJob": ".registered_project_function_job",
    "RegisteredProjectFunctionJobWithStatus": ".registered_project_function_job_with_status",
    "RegisteredProjectFunctionOutputSchema": ".registered_project_function_output_schema",
    "RegisteredProjectFunctionOutputSchema_ApplicationSchemaJson": ".registered_project_function_output_schema",
    "RegisteredPythonCodeFunction": ".registered_python_code_function",
    "RegisteredPythonCodeFunctionInputSchema": ".registered_python_code_function_input_schema",
    "RegisteredPythonCodeFunctionInputSchema_ApplicationSchemaJson": ".registered_python_code_function_input_schema",
    "RegisteredPythonCodeFunctionJob": ".registered_python_code_function_job",
    "RegisteredPythonCodeFunctionJobWithStatus": ".registered_python_code_function_job_with_status",
    "RegisteredPythonCodeFunctionOutputSchema": ".registered_python_code_function_output_schema",
    "RegisteredPythonCodeFunctionOutputSchema_ApplicationSchemaJson": ".registered_python_code_function_output_schema",
    "RegisteredSolverFunction": ".registered_solver_function",
    "RegisteredSolverFunctionInputSchema": ".registered_solver_function_input_schema",
    "RegisteredSolverFunctionInputSchema_ApplicationSchemaJson": ".registered_solver_function_input_schema",
    "RegisteredSolverFunctionJob": ".registered_solver_function_job",
    "RegisteredSolverFunctionJobWithStatus": ".registered_solver_function_job_with_status",
    "RegisteredSolverFunctionOutputSchema": ".registered_solver_function_output_schema",
    "RegisteredSolverFunctionOutputSchema_ApplicationSchemaJson": ".registered_solver_function_output_schema",
    "ResponseFormatJsonSchemaType": ".response_format_json_schema_type",
    "ResponseFormatText": ".response_format_text",
    "ResponseFormatTextType": ".response_format_text_type",
    "ResponseObject": ".response_object",
    "ResponseObjectType": ".response_object_type",
    "ResponseStatus": ".response_status",
    "RootKeyStr": ".root_key_str",
    "RunningState": ".running_state",
    "ServicePricingPlanGetLegacy": ".service_pricing_plan_get_legacy",
    "ShortTruncatedStr": ".short_truncated_str",
    "Solver": ".solver",
    "SolverFunction": ".solver_function",
    "SolverFunctionInputSchema": ".solver_function_input_schema",
    "SolverFunctionInputSchema_ApplicationSchemaJson": ".solver_function_input_schema",
    "SolverFunctionJob": ".solver_function_job",
    "SolverFunctionOutputSchema": ".solver_function_output_schema",
    "SolverFunctionOutputSchema_ApplicationSchemaJson": ".solver_function_output_schema",
    "SolverPort": ".solver_port",
    "SolverPortKind": ".solver_port_kind",
    "Study": ".study",
    "StudyPort": ".study_port",
    "StudyPortKind": ".study_port_kind",
    "SupportedLocale": ".supported_locale",
    "TaskGet": ".task_get",
    "TaskProgress": ".task_progress",
    "TaskResult": ".task_result",
    "TaskStatus": ".task_status",
    "TextParam": ".text_param",
    "TextParamFormat": ".text_param_format",
    "TextParamFormat_JsonSchema": ".text_param_format",
    "TextParamFormat_Text": ".text_param_format",
    "TextResponseFormatJsonSchema": ".text_response_format_json_schema",
    "UnitExtraInfoTier": ".unit_extra_info_tier",
    "UploadLinks": ".upload_links",
    "UploadedPart": ".uploaded_part",
    "UserFile": ".user_file",
    "UserFileToProgramJob": ".user_file_to_program_job",
    "UserIdInt": ".user_id_int",
    "UserRoleEnum": ".user_role_enum",
    "UsersGroup": ".users_group",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "WalletGetWithAvailableCreditsLegacy": ".wallet_get_with_available_credits_legacy",
    "WalletIdInt": ".wallet_id_int",
    "WalletStatus": ".wallet_status",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "ApiServerEnvelopeListTaskGet",
    "ArgumentTypes",
    "BatchGetJobMetadataResponse",
    "ClientFileUploadData",
    "ClusterId",
    "ETag",
    "ErrorDict",
    "ErrorDictLocItem",
    "ErrorGet",
    "File",
    "FileIdStr",
    "FileUploadCompletionBody",
    "FileUploadData",
    "FirstNameStr",
    "FunctionJobCollectionStatus",
    "FunctionJobStatus",
    "GetCreditPriceLegacy",
    "GroupIdInt",
    "Groups",
    "HttpValidationError",
    "InputMessage",
    "InputMessageRole",
    "Job",
    "JobEncryptionInputs",
    "JobId",
    "JobInputs",
    "JobLog",
    "JobLogsMap",
    "JobMetadata",
    "JobMetadataUpdate",
    "JobOutputs",
    "JobStatus",
    "JsonFunctionInputSchema",
    "JsonFunctionOutputSchema",
    "KeywordArguments",
    "LastNameStr",
    "LicensedItemCheckoutGet",
    "LicensedItemGet",
    "LicensedResource",
    "LicensedResourceSource",
    "LicensedResourceSourceFeaturesDict",
    "LicensedResourceSourceProtection",
    "LicensedResourceType",
    "Links",
    "LogLevelInt",
    "LogLink",
    "LogMessageStr",
    "LongTruncatedStr",
    "LowerCaseEmailStr",
    "Meta",
    "MetaValueType",
    "OnePageSolverPort",
    "OnePageStudyPort",
    "OutputMessage",
    "OutputMessageRole",
    "OutputMessageStatus",
    "OutputMessageType",
    "OutputTextContent",
    "OutputTextContentType",
    "PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass",
    "PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem",
    "PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Project",
    "PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_PythonCode",
    "PageAnnotatedUnionRegisteredProjectFunctionJobRegisteredPythonCodeFunctionJobRegisteredSolverFunctionJobFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Solver",
    "PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClass",
    "PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem",
    "PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Project",
    "PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_PythonCode",
    "PageAnnotatedUnionRegisteredProjectFunctionRegisteredPythonCodeFunctionRegisteredSolverFunctionFieldInfoAnnotationNoneTypeRequiredTrueDiscriminatorFunctionClassItemsItem_Solver",
    "PageFile",
    "PageJob",
    "PageLicensedItemGet",
    "PageProgram",
    "PageRegisteredFunctionJobCollection",
    "PageRegisteredFunctionJobWithorWithoutStatus",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItem",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemOne",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemOne_Project",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemOne_PythonCode",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemOne_Solver",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_Project",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_PythonCode",
    "PageRegisteredFunctionJobWithorWithoutStatusItemsItemZero_Solver",
    "PageSolver",
    "PageStudy",
    "PercentageInt",
    "PricingPlanClassification",
    "PricingUnitGetLegacy",
    "Profile",
    "Program",
    "ProjectFunction",
    "ProjectFunctionInputSchema",
    "ProjectFunctionInputSchema_ApplicationSchemaJson",
    "ProjectFunctionJob",
    "ProjectFunctionOutputSchema",
    "ProjectFunctionOutputSchema_ApplicationSchemaJson",
    "PythonCodeFunction",
    "PythonCodeFunctionInputSchema",
    "PythonCodeFunctionInputSchema_ApplicationSchemaJson",
    "PythonCodeFunctionJob",
    "PythonCodeFunctionOutputSchema",
    "PythonCodeFunctionOutputSchema_ApplicationSchemaJson",
    "RegisteredFunctionJobCollection",
    "RegisteredProjectFunction",
    "RegisteredProjectFunctionInputSchema",
    "RegisteredProjectFunctionInputSchema_ApplicationSchemaJson",
    "RegisteredProjectFunctionJob",
    "RegisteredProjectFunctionJobWithStatus",
    "RegisteredProjectFunctionOutputSchema",
    "RegisteredProjectFunctionOutputSchema_ApplicationSchemaJson",
    "RegisteredPythonCodeFunction",
    "RegisteredPythonCodeFunctionInputSchema",
    "RegisteredPythonCodeFunctionInputSchema_ApplicationSchemaJson",
    "RegisteredPythonCodeFunctionJob",
    "RegisteredPythonCodeFunctionJobWithStatus",
    "RegisteredPythonCodeFunctionOutputSchema",
    "RegisteredPythonCodeFunctionOutputSchema_ApplicationSchemaJson",
    "RegisteredSolverFunction",
    "RegisteredSolverFunctionInputSchema",
    "RegisteredSolverFunctionInputSchema_ApplicationSchemaJson",
    "RegisteredSolverFunctionJob",
    "RegisteredSolverFunctionJobWithStatus",
    "RegisteredSolverFunctionOutputSchema",
    "RegisteredSolverFunctionOutputSchema_ApplicationSchemaJson",
    "ResponseFormatJsonSchemaType",
    "ResponseFormatText",
    "ResponseFormatTextType",
    "ResponseObject",
    "ResponseObjectType",
    "ResponseStatus",
    "RootKeyStr",
    "RunningState",
    "ServicePricingPlanGetLegacy",
    "ShortTruncatedStr",
    "Solver",
    "SolverFunction",
    "SolverFunctionInputSchema",
    "SolverFunctionInputSchema_ApplicationSchemaJson",
    "SolverFunctionJob",
    "SolverFunctionOutputSchema",
    "SolverFunctionOutputSchema_ApplicationSchemaJson",
    "SolverPort",
    "SolverPortKind",
    "Study",
    "StudyPort",
    "StudyPortKind",
    "SupportedLocale",
    "TaskGet",
    "TaskProgress",
    "TaskResult",
    "TaskStatus",
    "TextParam",
    "TextParamFormat",
    "TextParamFormat_JsonSchema",
    "TextParamFormat_Text",
    "TextResponseFormatJsonSchema",
    "UnitExtraInfoTier",
    "UploadLinks",
    "UploadedPart",
    "UserFile",
    "UserFileToProgramJob",
    "UserIdInt",
    "UserRoleEnum",
    "UsersGroup",
    "ValidationError",
    "ValidationErrorLocItem",
    "WalletGetWithAvailableCreditsLegacy",
    "WalletIdInt",
    "WalletStatus",
]
