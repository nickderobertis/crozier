

import typing

from .organization_dto import OrganizationDto
from .person_dto import PersonDto

ByggRCaseDtoStakeholdersItem = typing.Union[OrganizationDto, PersonDto]
