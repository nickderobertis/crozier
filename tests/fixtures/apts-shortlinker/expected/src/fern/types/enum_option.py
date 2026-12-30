

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EnumOption(UniversalBaseModel):
    """
    单个 enum 选项
    """

    description: typing.Optional[str] = None
    description_i18n_key: typing.Optional[str] = None
    label: str
    label_i18n_key: typing.Optional[str] = None
    value: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
