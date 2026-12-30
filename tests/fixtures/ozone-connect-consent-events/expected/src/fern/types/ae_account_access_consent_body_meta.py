

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_meta_multi_authorization import AeMetaMultiAuthorization


class AeAccountAccessConsentBodyMeta(UniversalBaseModel):
    multiple_authorizers: typing_extensions.Annotated[
        typing.Optional[AeMetaMultiAuthorization],
        FieldMetadata(alias="MultipleAuthorizers"),
        pydantic.Field(alias="MultipleAuthorizers"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
