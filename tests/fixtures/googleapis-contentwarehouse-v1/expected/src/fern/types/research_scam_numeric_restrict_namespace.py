

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_scam_numeric_restrict_namespace_op import ResearchScamNumericRestrictNamespaceOp


class ResearchScamNumericRestrictNamespace(UniversalBaseModel):
    namespace: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of this namespace.
    """

    op: typing.Optional[ResearchScamNumericRestrictNamespaceOp] = pydantic.Field(default=None)
    """
    This MUST be specified for queries and must NOT be specified for database points.
    """

    value_double: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="valueDouble"), pydantic.Field(alias="valueDouble")
    ] = None
    value_float: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="valueFloat"), pydantic.Field(alias="valueFloat")
    ] = None
    value_int: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="valueInt"),
        pydantic.Field(
            alias="valueInt",
            description="NOTE: Integers are represented in 64 bits here, but if all integer values for a given namespace fit in a narrower integer type (e.g. int8), we use the narrower integer type internally, increasing performance.",
        ),
    ] = None
    """
    NOTE: Integers are represented in 64 bits here, but if all integer values for a given namespace fit in a narrower integer type (e.g. int8), we use the narrower integer type internally, increasing performance.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
