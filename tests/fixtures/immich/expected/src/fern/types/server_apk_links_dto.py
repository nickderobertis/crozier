

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ServerApkLinksDto(UniversalBaseModel):
    arm64v8a: str = pydantic.Field()
    """
    APK download link for ARM64 v8a architecture
    """

    armeabiv7a: str = pydantic.Field()
    """
    APK download link for ARM EABI v7a architecture
    """

    universal: str = pydantic.Field()
    """
    APK download link for universal architecture
    """

    x8664: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="x86_64"),
        pydantic.Field(alias="x86_64", description="APK download link for x86_64 architecture"),
    ]
    """
    APK download link for x86_64 architecture
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
