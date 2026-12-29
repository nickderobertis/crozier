

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CompositeDocExtraDup(UniversalBaseModel):
    """
    The top non-forwarding dups of the canonical url.
    """

    ecn_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ecnFp"),
        pydantic.Field(
            alias="ecnFp", description="Fp96 of webmirror equivalence class as of last time this was exported."
        ),
    ] = None
    """
    Fp96 of webmirror equivalence class as of last time this was exported.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url of the non-forwarding dup.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
