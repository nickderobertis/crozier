

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpotSetUpdate(UniversalBaseModel):
    delete: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Request to delete a set. Remove request needs to be synchronized to the device, so it may take some time before the resource is being removed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
