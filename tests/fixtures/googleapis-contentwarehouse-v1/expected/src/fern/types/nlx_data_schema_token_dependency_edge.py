

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .multiscale_pointer_index import MultiscalePointerIndex


class NlxDataSchemaTokenDependencyEdge(UniversalBaseModel):
    """
    DEPRECATED: PLEASE USE dependency_head AND dependency_label FIELDS. One edge of the dependency parse.
    """

    deprel: typing.Optional[str] = pydantic.Field(default=None)
    """
    Relation label for this dependency. Generally this should be using the Universal Dependencies label format, using fine- grained labels like nsubj:pass.
    """

    head: typing.Optional[MultiscalePointerIndex] = pydantic.Field(default=None)
    """
    The head of this token. By default, the root of the sentence is its own head; it should also have deprel as 'root'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
