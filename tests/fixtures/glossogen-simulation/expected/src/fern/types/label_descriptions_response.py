

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .label_description import LabelDescription


class LabelDescriptionsResponse(UniversalBaseModel):
    """
    Every label description the group has recorded, sorted by label.
    """

    descriptions: typing.List[LabelDescription]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
