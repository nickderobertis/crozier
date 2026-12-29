

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .field_change_op import FieldChangeOp


class FieldChange(UniversalBaseModel):
    """
    A field-level change descriptor. Powers the declarative half of the
    version DSL.
    """

    field: str = pydantic.Field()
    """
    Name of the field affected by this change.
    """

    op: FieldChangeOp = pydantic.Field()
    """
    Kind of change. Renames are NOT a first-class op — represent them
    as a `removed` + `added` pair (semantic intent goes into
    `change_summary` / `change_notes`).
    """

    type_old: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type label for the previous shape (for `removed` and `type-changed`).
    """

    type_new: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type label for the new shape (for `added` and `type-changed`).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
