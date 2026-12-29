

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .lw_m2m_resource_observe import LwM2MResourceObserve


class LwM2MInstance(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    LwM2M Instance id.
    """

    resources: typing.Optional[typing.List[LwM2MResourceObserve]] = pydantic.Field(default=None)
    """
    LwM2M Resource observe.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
