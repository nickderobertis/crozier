

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AclDto(UniversalBaseModel):
    owners: typing.List[str] = pydantic.Field()
    """
    List of groups with owner role for the dataspace
    """

    viewers: typing.List[str] = pydantic.Field()
    """
    List of groups with viewer role for the dataspace
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
