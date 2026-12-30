

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersSensitivityLoggingPolicy(UniversalBaseModel):
    """
    Policies controlling the logging.
    """

    scrub_argument_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="scrubArgumentValue"),
        pydantic.Field(
            alias="scrubArgumentValue",
            description="The contents of the argument value should be scrubbed before being written to logs.",
        ),
    ] = None
    """
    The contents of the argument value should be scrubbed before being written to logs.
    """

    scrub_context: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="scrubContext"),
        pydantic.Field(
            alias="scrubContext",
            description="If this is set to true, this Sensitivity's presence will result in QRewrite to enable AS logging to scrub any discourse context.",
        ),
    ] = None
    """
    If this is set to true, this Sensitivity's presence will result in QRewrite to enable AS logging to scrub any discourse context.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
