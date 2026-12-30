

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payroll_backup_section import PayrollBackupSection


class PayrollBackup(UniversalBaseModel):
    """
    A payroll or salary backup. Ids are preserved so a restore recreates rows exactly. `tables` maps each backed-up table name to its full list of rows.
    """

    type: typing.Optional[str] = None
    section: typing.Optional[PayrollBackupSection] = None
    version: typing.Optional[int] = None
    exported_at: typing.Optional[dt.datetime] = None
    counts: typing.Optional[typing.Dict[str, int]] = None
    tables: typing.Optional[typing.Dict[str, typing.List[typing.Dict[str, typing.Any]]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
