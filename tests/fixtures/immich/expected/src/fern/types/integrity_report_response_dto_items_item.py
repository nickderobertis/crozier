

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .integrity_report import IntegrityReport


class IntegrityReportResponseDtoItemsItem(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Integrity report item id
    """

    path: str = pydantic.Field()
    """
    Integrity report item path
    """

    type: IntegrityReport

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
