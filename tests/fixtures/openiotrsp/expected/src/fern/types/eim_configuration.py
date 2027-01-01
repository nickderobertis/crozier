

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .associated_eim import AssociatedEim


class EimConfiguration(UniversalBaseModel):
    eim_id: typing_extensions.Annotated[str, FieldMetadata(alias="eimId"), pydantic.Field(alias="eimId")]
    payload_base64: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="payloadBase64"),
        pydantic.Field(alias="payloadBase64", description="BER-TLV encoded EimConfigurationData."),
    ]
    """
    BER-TLV encoded EimConfigurationData.
    """

    config: AssociatedEim

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
