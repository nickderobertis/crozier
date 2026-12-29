

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ConfigCheckpointPushCaps(UniversalBaseModel):
    """
    Per-section token caps for rebuild context (renderRebuildContext). Each section is loaded up to its cap so the rebuild stays within a predictable budget.
    """

    tasks_ledger: typing.Optional[int] = pydantic.Field(default=None)
    """
    Token cap for the tasks ledger section of rebuild context. Default: 2000.
    """

    focus_task: typing.Optional[int] = pydantic.Field(default=None)
    """
    Token cap for the focus task body in rebuild context. Default: 4000.
    """

    actor_ledger: typing.Optional[int] = pydantic.Field(default=None)
    """
    Token cap for the actor ledger section of rebuild context. Default: 500.
    """

    memory_titles: typing.Optional[int] = pydantic.Field(default=None)
    """
    Token cap for memory titles in rebuild context. Default: 500.
    """

    global_: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="global"),
        pydantic.Field(
            alias="global",
            description="Token cap for the global memory section (global/MEMORY.md) of rebuild context. Default: 6000.",
        ),
    ] = None
    """
    Token cap for the global memory section (global/MEMORY.md) of rebuild context. Default: 6000.
    """

    checkpoint: typing.Optional[int] = pydantic.Field(default=None)
    """
    Token cap for the session checkpoint section (checkpoint.md) of rebuild context. Default: 11000.
    """

    memory: typing.Optional[int] = pydantic.Field(default=None)
    """
    Token cap for the project memory section (MEMORY.md) of rebuild context. Default: 10000.
    """

    notes: typing.Optional[int] = pydantic.Field(default=None)
    """
    Token cap for the session notes (notes.md) of rebuild context. Default: 6000.
    """

    design_decisions: typing.Optional[int] = pydantic.Field(default=None)
    """
    Token cap for §10 Design decisions section of checkpoint.md (writer-side budget validation). Default: 3000.
    """

    open_notes: typing.Optional[int] = pydantic.Field(default=None)
    """
    Token cap for §11 Open notes section of checkpoint.md (writer-side budget validation). Default: 800.
    """

    recent_user: typing.Optional[int] = pydantic.Field(default=None)
    """
    Token cap for the recent user input section (verbatim user messages from the live DB, FIFO eviction). Default: 16000. Set 0 to disable.
    """

    recent_user_per_msg: typing.Optional[int] = pydantic.Field(default=None)
    """
    Per-message cap inside recent user input section; oversized messages get head/tail truncation with messageID elision marker. Default: 2000.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
