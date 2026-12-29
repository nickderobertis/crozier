

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TableSummaryOut(UniversalBaseModel):
    """
    One table, without its rows — enough to list and pick from.
    """

    id: str
    topic: str
    docstring: str
    category: str = pydantic.Field()
    """
    'ürün' or 'kampanya'.
    """

    subcategory: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
