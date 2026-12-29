

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ExtractedRegionSummary(UniversalBaseModel):
    """
    A summary of a single extracted region from a spreadsheet
    """

    region_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for this region within the file
    """

    sheet_name: str = pydantic.Field()
    """
    Worksheet name where region was found
    """

    location: str = pydantic.Field()
    """
    Location of the region in the spreadsheet
    """

    region_type: str = pydantic.Field()
    """
    Type of the extracted region
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Generated title for the region
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Generated description for the region
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
