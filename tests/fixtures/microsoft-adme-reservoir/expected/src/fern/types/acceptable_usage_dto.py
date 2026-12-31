

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AcceptableUsageDto(UniversalBaseModel):
    workflow_persona: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="WorkflowPersona"),
        pydantic.Field(
            alias="WorkflowPersona",
            description="Name of the role or personas that the record is technical assurance value is valid for.",
        ),
    ] = None
    """
    Name of the role or personas that the record is technical assurance value is valid for.
    """

    workflow_usage: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="WorkflowUsage"),
        pydantic.Field(
            alias="WorkflowUsage",
            description="Name of the business activities, processes, and/or workflows that the record is technical assurance value is valid for.",
        ),
    ] = None
    """
    Name of the business activities, processes, and/or workflows that the record is technical assurance value is valid for.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
