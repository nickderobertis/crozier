

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersMeaningSchemaKey(UniversalBaseModel):
    """
    The primary key for an intent. Next ID: 3
    """

    deprecated_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deprecatedVersion"),
        pydantic.Field(
            alias="deprecatedVersion",
            description="The version has been changed to be defined as a horizontal version on the entire meaning catalog instead of per-schema.",
        ),
    ] = None
    """
    The version has been changed to be defined as a horizontal version on the entire meaning catalog instead of per-schema.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The minted MID for an intent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
