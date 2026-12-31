

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.infos_object import InfosObject
from ...types.product_object import ProductObject


class SystemPutResponse(UniversalBaseModel):
    infos: typing.Optional[InfosObject] = None
    product: typing.Optional[ProductObject] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
