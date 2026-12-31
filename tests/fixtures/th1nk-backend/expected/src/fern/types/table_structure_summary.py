

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .structure_summary import StructureSummary


class TableStructureSummary(UniversalBaseModel):
    """
    This is a summary of a table structure.
    It contains am ID, name, and an array of structure summaries.
    However, it does not contain the actual structure with its fields.
    """

    id: int = pydantic.Field()
    """
    The ID of the table structure.
    """

    name: str = pydantic.Field()
    """
    The name of the table structure.
    This is an arbitrary string.
    """

    structures: typing.List[StructureSummary] = pydantic.Field()
    """
    The list of structures in the table structure as summaries.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
