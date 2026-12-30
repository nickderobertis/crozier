

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminConfigLibraryScanDto(UniversalBaseModel):
    cron_expression: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="cronExpression"),
        pydantic.Field(alias="cronExpression", description="Cron expression"),
    ]
    """
    Cron expression
    """

    enabled: bool = pydantic.Field()
    """
    Enabled
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
