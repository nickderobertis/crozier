

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .query_interpretation_interpretation_type import QueryInterpretationInterpretationType
from .query_interpretation_reason import QueryInterpretationReason


class QueryInterpretation(UniversalBaseModel):
    interpretation_type: typing_extensions.Annotated[
        typing.Optional[QueryInterpretationInterpretationType],
        FieldMetadata(alias="interpretationType"),
        pydantic.Field(alias="interpretationType"),
    ] = None
    interpreted_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="interpretedQuery"),
        pydantic.Field(
            alias="interpretedQuery",
            description='The interpretation of the query used in search. For example, queries with natural language intent like "email from john" will be interpreted as "from:john source:mail". This field will not be filled when the reason is NOT_ENOUGH_RESULTS_FOUND_FOR_USER_QUERY.',
        ),
    ] = None
    """
    The interpretation of the query used in search. For example, queries with natural language intent like "email from john" will be interpreted as "from:john source:mail". This field will not be filled when the reason is NOT_ENOUGH_RESULTS_FOUND_FOR_USER_QUERY.
    """

    reason: typing.Optional[QueryInterpretationReason] = pydantic.Field(default=None)
    """
    The reason for interpretation of the query. This field will not be UNSPECIFIED if the interpretation type is not NONE.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
