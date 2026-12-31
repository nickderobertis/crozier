

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PlannedActivity(UniversalBaseModel):
    """
    A planned activity for the applicant or co-applicant.
    """

    person: typing.Optional[str] = pydantic.Field(default=None)
    """
    Which person the activity concerns
    """

    activity: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the activity
    """

    period_from: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="periodFrom"),
        pydantic.Field(alias="periodFrom", description="Period from date"),
    ] = None
    """
    Period from date
    """

    period_to: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="periodTo"),
        pydantic.Field(alias="periodTo", description="Period to date"),
    ] = None
    """
    Period to date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
