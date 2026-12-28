

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .secret_attribute_content_data import SecretAttributeContentData


class SecretAttributeContentV2(UniversalBaseModel):
    """
    Secret attribute content carrying secrets with defined protection level
    """

    reference: typing.Optional[str] = pydantic.Field(default=None)
    """
    ContentV2 Reference
    """

    data: SecretAttributeContentData = pydantic.Field()
    """
    Secret attribute content data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
