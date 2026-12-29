



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .extract_agent_create_data_schema import ExtractAgentCreateDataSchema
    from .extract_agent_create_data_schema_zero_value import ExtractAgentCreateDataSchemaZeroValue
    from .extract_agent_update_data_schema import ExtractAgentUpdateDataSchema
    from .extract_agent_update_data_schema_zero_value import ExtractAgentUpdateDataSchemaZeroValue
    from .extract_job_create_batch_data_schema_override import ExtractJobCreateBatchDataSchemaOverride
    from .extract_job_create_batch_data_schema_override_zero_value import (
        ExtractJobCreateBatchDataSchemaOverrideZeroValue,
    )
    from .extract_job_create_data_schema_override import ExtractJobCreateDataSchemaOverride
    from .extract_job_create_data_schema_override_zero_value import ExtractJobCreateDataSchemaOverrideZeroValue
    from .extract_job_create_priority import ExtractJobCreatePriority
    from .extract_schema_generate_request_data_schema import ExtractSchemaGenerateRequestDataSchema
    from .extract_schema_generate_request_data_schema_zero_value import ExtractSchemaGenerateRequestDataSchemaZeroValue
    from .extract_schema_validate_request_data_schema import ExtractSchemaValidateRequestDataSchema
    from .extract_schema_validate_request_data_schema_zero_value import ExtractSchemaValidateRequestDataSchemaZeroValue
    from .extract_stateless_request_data_schema import ExtractStatelessRequestDataSchema
    from .extract_stateless_request_data_schema_zero_value import ExtractStatelessRequestDataSchemaZeroValue
_dynamic_imports: typing.Dict[str, str] = {
    "ExtractAgentCreateDataSchema": ".extract_agent_create_data_schema",
    "ExtractAgentCreateDataSchemaZeroValue": ".extract_agent_create_data_schema_zero_value",
    "ExtractAgentUpdateDataSchema": ".extract_agent_update_data_schema",
    "ExtractAgentUpdateDataSchemaZeroValue": ".extract_agent_update_data_schema_zero_value",
    "ExtractJobCreateBatchDataSchemaOverride": ".extract_job_create_batch_data_schema_override",
    "ExtractJobCreateBatchDataSchemaOverrideZeroValue": ".extract_job_create_batch_data_schema_override_zero_value",
    "ExtractJobCreateDataSchemaOverride": ".extract_job_create_data_schema_override",
    "ExtractJobCreateDataSchemaOverrideZeroValue": ".extract_job_create_data_schema_override_zero_value",
    "ExtractJobCreatePriority": ".extract_job_create_priority",
    "ExtractSchemaGenerateRequestDataSchema": ".extract_schema_generate_request_data_schema",
    "ExtractSchemaGenerateRequestDataSchemaZeroValue": ".extract_schema_generate_request_data_schema_zero_value",
    "ExtractSchemaValidateRequestDataSchema": ".extract_schema_validate_request_data_schema",
    "ExtractSchemaValidateRequestDataSchemaZeroValue": ".extract_schema_validate_request_data_schema_zero_value",
    "ExtractStatelessRequestDataSchema": ".extract_stateless_request_data_schema",
    "ExtractStatelessRequestDataSchemaZeroValue": ".extract_stateless_request_data_schema_zero_value",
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
    "ExtractAgentCreateDataSchema",
    "ExtractAgentCreateDataSchemaZeroValue",
    "ExtractAgentUpdateDataSchema",
    "ExtractAgentUpdateDataSchemaZeroValue",
    "ExtractJobCreateBatchDataSchemaOverride",
    "ExtractJobCreateBatchDataSchemaOverrideZeroValue",
    "ExtractJobCreateDataSchemaOverride",
    "ExtractJobCreateDataSchemaOverrideZeroValue",
    "ExtractJobCreatePriority",
    "ExtractSchemaGenerateRequestDataSchema",
    "ExtractSchemaGenerateRequestDataSchemaZeroValue",
    "ExtractSchemaValidateRequestDataSchema",
    "ExtractSchemaValidateRequestDataSchemaZeroValue",
    "ExtractStatelessRequestDataSchema",
    "ExtractStatelessRequestDataSchemaZeroValue",
]
