

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TitleSizeParams(UniversalBaseModel):
    """
    Data related to title sizing calculations in Muppet.
    """

    muppet_title_length_in_deciems: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="muppetTitleLengthInDeciems"),
        pydantic.Field(alias="muppetTitleLengthInDeciems", description="Total max length of title in deciems"),
    ] = None
    """
    Total max length of title in deciems
    """

    muppet_title_num_lines: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="muppetTitleNumLines"),
        pydantic.Field(alias="muppetTitleNumLines", description="Number of lines for title"),
    ] = None
    """
    Number of lines for title
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
