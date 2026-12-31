

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .converter_type import ConverterType
from .match_type import MatchType


class RemoveKeywordStructure(UniversalBaseModel):
    """
    Configuration to remove rows and/or columns that contain specified keywords.
    """

    converter_type: typing_extensions.Annotated[
        ConverterType, FieldMetadata(alias="converterType"), pydantic.Field(alias="converterType")
    ]
    keywords: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of keywords to match against.  If a cell contains any of these keywords, the corresponding row or column will be removed.
    """

    remove_rows: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="removeRows"),
        pydantic.Field(alias="removeRows", description="Whether to remove rows that contain a matching keyword."),
    ]
    """
    Whether to remove rows that contain a matching keyword.
    """

    remove_columns: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="removeColumns"),
        pydantic.Field(alias="removeColumns", description="Whether to remove columns that contain a matching keyword."),
    ]
    """
    Whether to remove columns that contain a matching keyword.
    """

    ignore_case: typing_extensions.Annotated[
        bool, FieldMetadata(alias="ignoreCase"), pydantic.Field(alias="ignoreCase")
    ]
    match_type: typing_extensions.Annotated[
        MatchType, FieldMetadata(alias="matchType"), pydantic.Field(alias="matchType")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
