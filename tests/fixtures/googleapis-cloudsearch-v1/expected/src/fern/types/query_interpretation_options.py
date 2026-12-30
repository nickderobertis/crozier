

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QueryInterpretationOptions(UniversalBaseModel):
    """
    Options to interpret user query.
    """

    disable_nl_interpretation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disableNlInterpretation"),
        pydantic.Field(
            alias="disableNlInterpretation",
            description="Flag to disable natural language (NL) interpretation of queries. Default is false, Set to true to disable natural language interpretation. NL interpretation only applies to predefined datasources.",
        ),
    ] = None
    """
    Flag to disable natural language (NL) interpretation of queries. Default is false, Set to true to disable natural language interpretation. NL interpretation only applies to predefined datasources.
    """

    disable_supplemental_results: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disableSupplementalResults"),
        pydantic.Field(
            alias="disableSupplementalResults",
            description="Use this flag to disable supplemental results for a query. Supplemental results setting chosen at SearchApplication level will take precedence if set to True.",
        ),
    ] = None
    """
    Use this flag to disable supplemental results for a query. Supplemental results setting chosen at SearchApplication level will take precedence if set to True.
    """

    enable_verbatim_mode: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableVerbatimMode"),
        pydantic.Field(
            alias="enableVerbatimMode",
            description="Enable this flag to turn off all internal optimizations like natural language (NL) interpretation of queries, supplemental result retrieval, and usage of synonyms including custom ones. Nl interpretation will be disabled if either one of the two flags is true.",
        ),
    ] = None
    """
    Enable this flag to turn off all internal optimizations like natural language (NL) interpretation of queries, supplemental result retrieval, and usage of synonyms including custom ones. Nl interpretation will be disabled if either one of the two flags is true.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
