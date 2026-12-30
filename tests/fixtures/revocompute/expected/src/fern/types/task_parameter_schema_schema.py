

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskParameterSchemaSchema(enum.StrEnum):
    HTTPS_JSON_SCHEMA_ORG_DRAFT202012SCHEMA = "https://json-schema.org/draft/2020-12/schema"

    def visit(self, https_json_schema_org_draft202012schema: typing.Callable[[], T_Result]) -> T_Result:
        if self is TaskParameterSchemaSchema.HTTPS_JSON_SCHEMA_ORG_DRAFT202012SCHEMA:
            return https_json_schema_org_draft202012schema()
