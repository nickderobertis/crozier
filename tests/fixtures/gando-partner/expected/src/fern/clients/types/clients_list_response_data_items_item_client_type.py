

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ClientsListResponseDataItemsItemClientType(enum.StrEnum):
    """
    Type of client: particulier (individual) or professionnel (business)
    """

    PARTICULIER = "particulier"
    PROFESSIONNEL = "professionnel"

    def visit(
        self, particulier: typing.Callable[[], T_Result], professionnel: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ClientsListResponseDataItemsItemClientType.PARTICULIER:
            return particulier()
        if self is ClientsListResponseDataItemsItemClientType.PROFESSIONNEL:
            return professionnel()
