

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_actions_reminder_location_category_info_location_category import (
    QualityActionsReminderLocationCategoryInfoLocationCategory,
)


class QualityActionsReminderLocationCategoryInfo(UniversalBaseModel):
    """
    If LocationType is CATEGORICAL, this is info about the category. For example, the category "Grocery Stores" includes chains such as Safeway and Whole Foods.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description='A (localized) display string describing the category. This is s generic string describing the category, and may be different than the term the user actually said, e.g. name: "supermarket", display_name: "Grocery Stores"',
        ),
    ] = None
    """
    A (localized) display string describing the category. This is s generic string describing the category, and may be different than the term the user actually said, e.g. name: "supermarket", display_name: "Grocery Stores"
    """

    location_category: typing_extensions.Annotated[
        typing.Optional[QualityActionsReminderLocationCategoryInfoLocationCategory],
        FieldMetadata(alias="locationCategory"),
        pydantic.Field(alias="locationCategory"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
