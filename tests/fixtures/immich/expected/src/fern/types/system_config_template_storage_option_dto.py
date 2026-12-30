

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SystemConfigTemplateStorageOptionDto(UniversalBaseModel):
    day_options: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="dayOptions"),
        pydantic.Field(alias="dayOptions", description="Available day format options for storage template"),
    ]
    """
    Available day format options for storage template
    """

    hour_options: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="hourOptions"),
        pydantic.Field(alias="hourOptions", description="Available hour format options for storage template"),
    ]
    """
    Available hour format options for storage template
    """

    minute_options: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="minuteOptions"),
        pydantic.Field(alias="minuteOptions", description="Available minute format options for storage template"),
    ]
    """
    Available minute format options for storage template
    """

    month_options: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="monthOptions"),
        pydantic.Field(alias="monthOptions", description="Available month format options for storage template"),
    ]
    """
    Available month format options for storage template
    """

    preset_options: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="presetOptions"),
        pydantic.Field(alias="presetOptions", description="Available preset template options"),
    ]
    """
    Available preset template options
    """

    second_options: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="secondOptions"),
        pydantic.Field(alias="secondOptions", description="Available second format options for storage template"),
    ]
    """
    Available second format options for storage template
    """

    week_options: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="weekOptions"),
        pydantic.Field(alias="weekOptions", description="Available week format options for storage template"),
    ]
    """
    Available week format options for storage template
    """

    year_options: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="yearOptions"),
        pydantic.Field(alias="yearOptions", description="Available year format options for storage template"),
    ]
    """
    Available year format options for storage template
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
