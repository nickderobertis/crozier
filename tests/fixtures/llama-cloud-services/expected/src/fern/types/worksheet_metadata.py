

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WorksheetMetadata(UniversalBaseModel):
    """
    Metadata about a worksheet in a spreadsheet
    """

    sheet_name: str = pydantic.Field()
    """
    Name of the worksheet
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Generated title for the worksheet
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Generated description of the worksheet
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
