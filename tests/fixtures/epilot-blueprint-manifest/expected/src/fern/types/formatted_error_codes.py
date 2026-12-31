

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FormattedErrorCodes(enum.StrEnum):
    DEPENDENCY_EXTRACTION = "dependency_extraction"
    RESOURCE_NOT_FOUND = "resource_not_found"
    RESOURCE_FETCH_API_ERROR = "resource_fetch_api_error"
    RESOURCE_FETCH_UNKNOWN_ERROR = "resource_fetch_unknown_error"
    TERRAFORM_CLI_PROCESS_ERROR = "terraform_cli_process_error"
    TERRAFORM_IMPORT_BLOCK_PROCESS_ERROR = "terraform_import_block_process_error"
    TERRAFORM_INIT_ERROR = "terraform_init_error"
    TERRAFORM_VALIDATE_ERROR = "terraform_validate_error"
    TERRAFORM_PLAN_ERROR = "terraform_plan_error"
    TERRAFORM_APPLY_ERROR = "terraform_apply_error"
    TERRAFORM_SHOW_ERROR = "terraform_show_error"
    GENERIC_ERROR = "generic_error"
    BAD_REQUEST = "bad_request"
    FORBIDDEN = "forbidden"
    CONFLICT = "conflict"
    NOT_FOUND = "not_found"
    UNDECLARED_RESOURCE = "undeclared_resource"
    INVALID_READONLY_ATTRIBUTE = "invalid_readonly_attribute"
    INVALID_ATTRIBUTE_VALUE = "invalid_attribute_value"
    UNSUPPORTED_ATTRIBUTE = "unsupported_attribute"
    SELF_REFERENTIAL_BLOCK = "self_referential_block"
    CIRCULAR_DEPENDENCY = "circular_dependency"
    STATE_MISMATCH = "state_mismatch"
    IMPORT_NONEXISTENT_OBJECT = "import_nonexistent_object"
    PROVIDER_INSTALL_ERROR = "provider_install_error"
    STALE_BLUEPRINT = "stale_blueprint"

    def visit(
        self,
        dependency_extraction: typing.Callable[[], T_Result],
        resource_not_found: typing.Callable[[], T_Result],
        resource_fetch_api_error: typing.Callable[[], T_Result],
        resource_fetch_unknown_error: typing.Callable[[], T_Result],
        terraform_cli_process_error: typing.Callable[[], T_Result],
        terraform_import_block_process_error: typing.Callable[[], T_Result],
        terraform_init_error: typing.Callable[[], T_Result],
        terraform_validate_error: typing.Callable[[], T_Result],
        terraform_plan_error: typing.Callable[[], T_Result],
        terraform_apply_error: typing.Callable[[], T_Result],
        terraform_show_error: typing.Callable[[], T_Result],
        generic_error: typing.Callable[[], T_Result],
        bad_request: typing.Callable[[], T_Result],
        forbidden: typing.Callable[[], T_Result],
        conflict: typing.Callable[[], T_Result],
        not_found: typing.Callable[[], T_Result],
        undeclared_resource: typing.Callable[[], T_Result],
        invalid_readonly_attribute: typing.Callable[[], T_Result],
        invalid_attribute_value: typing.Callable[[], T_Result],
        unsupported_attribute: typing.Callable[[], T_Result],
        self_referential_block: typing.Callable[[], T_Result],
        circular_dependency: typing.Callable[[], T_Result],
        state_mismatch: typing.Callable[[], T_Result],
        import_nonexistent_object: typing.Callable[[], T_Result],
        provider_install_error: typing.Callable[[], T_Result],
        stale_blueprint: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FormattedErrorCodes.DEPENDENCY_EXTRACTION:
            return dependency_extraction()
        if self is FormattedErrorCodes.RESOURCE_NOT_FOUND:
            return resource_not_found()
        if self is FormattedErrorCodes.RESOURCE_FETCH_API_ERROR:
            return resource_fetch_api_error()
        if self is FormattedErrorCodes.RESOURCE_FETCH_UNKNOWN_ERROR:
            return resource_fetch_unknown_error()
        if self is FormattedErrorCodes.TERRAFORM_CLI_PROCESS_ERROR:
            return terraform_cli_process_error()
        if self is FormattedErrorCodes.TERRAFORM_IMPORT_BLOCK_PROCESS_ERROR:
            return terraform_import_block_process_error()
        if self is FormattedErrorCodes.TERRAFORM_INIT_ERROR:
            return terraform_init_error()
        if self is FormattedErrorCodes.TERRAFORM_VALIDATE_ERROR:
            return terraform_validate_error()
        if self is FormattedErrorCodes.TERRAFORM_PLAN_ERROR:
            return terraform_plan_error()
        if self is FormattedErrorCodes.TERRAFORM_APPLY_ERROR:
            return terraform_apply_error()
        if self is FormattedErrorCodes.TERRAFORM_SHOW_ERROR:
            return terraform_show_error()
        if self is FormattedErrorCodes.GENERIC_ERROR:
            return generic_error()
        if self is FormattedErrorCodes.BAD_REQUEST:
            return bad_request()
        if self is FormattedErrorCodes.FORBIDDEN:
            return forbidden()
        if self is FormattedErrorCodes.CONFLICT:
            return conflict()
        if self is FormattedErrorCodes.NOT_FOUND:
            return not_found()
        if self is FormattedErrorCodes.UNDECLARED_RESOURCE:
            return undeclared_resource()
        if self is FormattedErrorCodes.INVALID_READONLY_ATTRIBUTE:
            return invalid_readonly_attribute()
        if self is FormattedErrorCodes.INVALID_ATTRIBUTE_VALUE:
            return invalid_attribute_value()
        if self is FormattedErrorCodes.UNSUPPORTED_ATTRIBUTE:
            return unsupported_attribute()
        if self is FormattedErrorCodes.SELF_REFERENTIAL_BLOCK:
            return self_referential_block()
        if self is FormattedErrorCodes.CIRCULAR_DEPENDENCY:
            return circular_dependency()
        if self is FormattedErrorCodes.STATE_MISMATCH:
            return state_mismatch()
        if self is FormattedErrorCodes.IMPORT_NONEXISTENT_OBJECT:
            return import_nonexistent_object()
        if self is FormattedErrorCodes.PROVIDER_INSTALL_ERROR:
            return provider_install_error()
        if self is FormattedErrorCodes.STALE_BLUEPRINT:
            return stale_blueprint()
