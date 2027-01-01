

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .v1environment_document_response_segment_condition_operator_enum import (
    V1EnvironmentDocumentResponseSegmentConditionOperatorEnum,
)


class V1EnvironmentDocumentResponseSegmentCondition(UniversalBaseModel):
    """
    Represents a condition within a segment rule used by Flagsmith engine.
    """

    operator: V1EnvironmentDocumentResponseSegmentConditionOperatorEnum
    value: str
    property: typing_extensions.Annotated[str, FieldMetadata(alias="property_"), pydantic.Field(alias="property_")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
