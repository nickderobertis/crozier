

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminConfigStorageTemplateDto(UniversalBaseModel):
    enabled: bool = pydantic.Field()
    """
    Enabled
    """

    hash_verification_enabled: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="hashVerificationEnabled"),
        pydantic.Field(alias="hashVerificationEnabled", description="Hash verification enabled"),
    ]
    """
    Hash verification enabled
    """

    template: str = pydantic.Field()
    """
    Template
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
