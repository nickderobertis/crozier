

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_timebased_last_significant_update import QualityTimebasedLastSignificantUpdate
from .quality_timebased_page_type import QualityTimebasedPageType


class CompositeDocQualitySignals(UniversalBaseModel):
    """
    Note: This is a misleading name as of 2022/10/14. The field is still set and has meaningful data, but no longer holds quality signals. All the data are freshness-related and they're not particularly sensitive.
    """

    last_significant_update: typing_extensions.Annotated[
        typing.Optional[QualityTimebasedLastSignificantUpdate],
        FieldMetadata(alias="lastSignificantUpdate"),
        pydantic.Field(
            alias="lastSignificantUpdate",
            description='Contains a date used for the "Date Last Modified" toolbelt restrict mode. Note: this date is a combined date and is different from the pure shingle-based signal stored in contentage.last_significant_update field.',
        ),
    ] = None
    """
    Contains a date used for the "Date Last Modified" toolbelt restrict mode. Note: this date is a combined date and is different from the pure shingle-based signal stored in contentage.last_significant_update field.
    """

    pagetype: typing.Optional[QualityTimebasedPageType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
