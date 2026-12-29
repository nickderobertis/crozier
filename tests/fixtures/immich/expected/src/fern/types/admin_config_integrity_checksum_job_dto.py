

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminConfigIntegrityChecksumJobDto(UniversalBaseModel):
    """
    Integrity checksum job config
    """

    cron_expression: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="cronExpression"),
        pydantic.Field(alias="cronExpression", description="Cron expression for when the integrity check should run"),
    ]
    """
    Cron expression for when the integrity check should run
    """

    enabled: bool = pydantic.Field()
    """
    Enabled
    """

    percentage_limit: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="percentageLimit"),
        pydantic.Field(alias="percentageLimit", description="Percentage limit of the integrity checksum job"),
    ]
    """
    Percentage limit of the integrity checksum job
    """

    time_limit: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="timeLimit"),
        pydantic.Field(alias="timeLimit", description="How long the integrity checksum job may run for"),
    ]
    """
    How long the integrity checksum job may run for
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
