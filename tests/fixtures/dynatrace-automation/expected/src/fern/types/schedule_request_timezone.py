

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScheduleRequestTimezone(enum.StrEnum):
    """
    * `Africa/Abidjan` - Africa/Abidjan
    * `Africa/Accra` - Africa/Accra
    * `Africa/Addis_Ababa` - Africa/Addis_Ababa
    * `Africa/Algiers` - Africa/Algiers
    * `Africa/Asmara` - Africa/Asmara
    * `Africa/Asmera` - Africa/Asmera
    * `Africa/Bamako` - Africa/Bamako
    * `Africa/Bangui` - Africa/Bangui
    * `Africa/Banjul` - Africa/Banjul
    * `Africa/Bissau` - Africa/Bissau
    * `Africa/Blantyre` - Africa/Blantyre
    * `Africa/Brazzaville` - Africa/Brazzaville
    * `Africa/Bujumbura` - Africa/Bujumbura
    * `Africa/Cairo` - Africa/Cairo
    * `Africa/Casablanca` - Africa/Casablanca
    * `Africa/Ceuta` - Africa/Ceuta
    * `Africa/Conakry` - Africa/Conakry
    * `Africa/Dakar` - Africa/Dakar
    * `Africa/Dar_es_Salaam` - Africa/Dar_es_Salaam
    * `Africa/Djibouti` - Africa/Djibouti
    * `Africa/Douala` - Africa/Douala
    * `Africa/El_Aaiun` - Africa/El_Aaiun
    * `Africa/Freetown` - Africa/Freetown
    * `Africa/Gaborone` - Africa/Gaborone
    * `Africa/Harare` - Africa/Harare
    * `Africa/Johannesburg` - Africa/Johannesburg
    * `Africa/Juba` - Africa/Juba
    * `Africa/Kampala` - Africa/Kampala
    * `Africa/Khartoum` - Africa/Khartoum
    * `Africa/Kigali` - Africa/Kigali
    * `Africa/Kinshasa` - Africa/Kinshasa
    * `Africa/Lagos` - Africa/Lagos
    * `Africa/Libreville` - Africa/Libreville
    * `Africa/Lome` - Africa/Lome
    * `Africa/Luanda` - Africa/Luanda
    * `Africa/Lubumbashi` - Africa/Lubumbashi
    * `Africa/Lusaka` - Africa/Lusaka
    * `Africa/Malabo` - Africa/Malabo
    * `Africa/Maputo` - Africa/Maputo
    * `Africa/Maseru` - Africa/Maseru
    * `Africa/Mbabane` - Africa/Mbabane
    * `Africa/Mogadishu` - Africa/Mogadishu
    * `Africa/Monrovia` - Africa/Monrovia
    * `Africa/Nairobi` - Africa/Nairobi
    * `Africa/Ndjamena` - Africa/Ndjamena
    * `Africa/Niamey` - Africa/Niamey
    * `Africa/Nouakchott` - Africa/Nouakchott
    * `Africa/Ouagadougou` - Africa/Ouagadougou
    * `Africa/Porto-Novo` - Africa/Porto-Novo
    * `Africa/Sao_Tome` - Africa/Sao_Tome
    * `Africa/Timbuktu` - Africa/Timbuktu
    * `Africa/Tripoli` - Africa/Tripoli
    * `Africa/Tunis` - Africa/Tunis
    * `Africa/Windhoek` - Africa/Windhoek
    * `America/Adak` - America/Adak
    * `America/Anchorage` - America/Anchorage
    * `America/Anguilla` - America/Anguilla
    * `America/Antigua` - America/Antigua
    * `America/Araguaina` - America/Araguaina
    * `America/Argentina/Buenos_Aires` - America/Argentina/Buenos_Aires
    * `America/Argentina/Catamarca` - America/Argentina/Catamarca
    * `America/Argentina/ComodRivadavia` - America/Argentina/ComodRivadavia
    * `America/Argentina/Cordoba` - America/Argentina/Cordoba
    * `America/Argentina/Jujuy` - America/Argentina/Jujuy
    * `America/Argentina/La_Rioja` - America/Argentina/La_Rioja
    * `America/Argentina/Mendoza` - America/Argentina/Mendoza
    * `America/Argentina/Rio_Gallegos` - America/Argentina/Rio_Gallegos
    * `America/Argentina/Salta` - America/Argentina/Salta
    * `America/Argentina/San_Juan` - America/Argentina/San_Juan
    * `America/Argentina/San_Luis` - America/Argentina/San_Luis
    * `America/Argentina/Tucuman` - America/Argentina/Tucuman
    * `America/Argentina/Ushuaia` - America/Argentina/Ushuaia
    * `America/Aruba` - America/Aruba
    * `America/Asuncion` - America/Asuncion
    * `America/Atikokan` - America/Atikokan
    * `America/Atka` - America/Atka
    * `America/Bahia` - America/Bahia
    * `America/Bahia_Banderas` - America/Bahia_Banderas
    * `America/Barbados` - America/Barbados
    * `America/Belem` - America/Belem
    * `America/Belize` - America/Belize
    * `America/Blanc-Sablon` - America/Blanc-Sablon
    * `America/Boa_Vista` - America/Boa_Vista
    * `America/Bogota` - America/Bogota
    * `America/Boise` - America/Boise
    * `America/Buenos_Aires` - America/Buenos_Aires
    * `America/Cambridge_Bay` - America/Cambridge_Bay
    * `America/Campo_Grande` - America/Campo_Grande
    * `America/Cancun` - America/Cancun
    * `America/Caracas` - America/Caracas
    * `America/Catamarca` - America/Catamarca
    * `America/Cayenne` - America/Cayenne
    * `America/Cayman` - America/Cayman
    * `America/Chicago` - America/Chicago
    * `America/Chihuahua` - America/Chihuahua
    * `America/Coral_Harbour` - America/Coral_Harbour
    * `America/Cordoba` - America/Cordoba
    * `America/Costa_Rica` - America/Costa_Rica
    * `America/Creston` - America/Creston
    * `America/Cuiaba` - America/Cuiaba
    * `America/Curacao` - America/Curacao
    * `America/Danmarkshavn` - America/Danmarkshavn
    * `America/Dawson` - America/Dawson
    * `America/Dawson_Creek` - America/Dawson_Creek
    * `America/Denver` - America/Denver
    * `America/Detroit` - America/Detroit
    * `America/Dominica` - America/Dominica
    * `America/Edmonton` - America/Edmonton
    * `America/Eirunepe` - America/Eirunepe
    * `America/El_Salvador` - America/El_Salvador
    * `America/Ensenada` - America/Ensenada
    * `America/Fort_Nelson` - America/Fort_Nelson
    * `America/Fort_Wayne` - America/Fort_Wayne
    * `America/Fortaleza` - America/Fortaleza
    * `America/Glace_Bay` - America/Glace_Bay
    * `America/Godthab` - America/Godthab
    * `America/Goose_Bay` - America/Goose_Bay
    * `America/Grand_Turk` - America/Grand_Turk
    * `America/Grenada` - America/Grenada
    * `America/Guadeloupe` - America/Guadeloupe
    * `America/Guatemala` - America/Guatemala
    * `America/Guayaquil` - America/Guayaquil
    * `America/Guyana` - America/Guyana
    * `America/Halifax` - America/Halifax
    * `America/Havana` - America/Havana
    * `America/Hermosillo` - America/Hermosillo
    * `America/Indiana/Indianapolis` - America/Indiana/Indianapolis
    * `America/Indiana/Knox` - America/Indiana/Knox
    * `America/Indiana/Marengo` - America/Indiana/Marengo
    * `America/Indiana/Petersburg` - America/Indiana/Petersburg
    * `America/Indiana/Tell_City` - America/Indiana/Tell_City
    * `America/Indiana/Vevay` - America/Indiana/Vevay
    * `America/Indiana/Vincennes` - America/Indiana/Vincennes
    * `America/Indiana/Winamac` - America/Indiana/Winamac
    * `America/Indianapolis` - America/Indianapolis
    * `America/Inuvik` - America/Inuvik
    * `America/Iqaluit` - America/Iqaluit
    * `America/Jamaica` - America/Jamaica
    * `America/Jujuy` - America/Jujuy
    * `America/Juneau` - America/Juneau
    * `America/Kentucky/Louisville` - America/Kentucky/Louisville
    * `America/Kentucky/Monticello` - America/Kentucky/Monticello
    * `America/Knox_IN` - America/Knox_IN
    * `America/Kralendijk` - America/Kralendijk
    * `America/La_Paz` - America/La_Paz
    * `America/Lima` - America/Lima
    * `America/Los_Angeles` - America/Los_Angeles
    * `America/Louisville` - America/Louisville
    * `America/Lower_Princes` - America/Lower_Princes
    * `America/Maceio` - America/Maceio
    * `America/Managua` - America/Managua
    * `America/Manaus` - America/Manaus
    * `America/Marigot` - America/Marigot
    * `America/Martinique` - America/Martinique
    * `America/Matamoros` - America/Matamoros
    * `America/Mazatlan` - America/Mazatlan
    * `America/Mendoza` - America/Mendoza
    * `America/Menominee` - America/Menominee
    * `America/Merida` - America/Merida
    * `America/Metlakatla` - America/Metlakatla
    * `America/Mexico_City` - America/Mexico_City
    * `America/Miquelon` - America/Miquelon
    * `America/Moncton` - America/Moncton
    * `America/Monterrey` - America/Monterrey
    * `America/Montevideo` - America/Montevideo
    * `America/Montreal` - America/Montreal
    * `America/Montserrat` - America/Montserrat
    * `America/Nassau` - America/Nassau
    * `America/New_York` - America/New_York
    * `America/Nipigon` - America/Nipigon
    * `America/Nome` - America/Nome
    * `America/Noronha` - America/Noronha
    * `America/North_Dakota/Beulah` - America/North_Dakota/Beulah
    * `America/North_Dakota/Center` - America/North_Dakota/Center
    * `America/North_Dakota/New_Salem` - America/North_Dakota/New_Salem
    * `America/Nuuk` - America/Nuuk
    * `America/Ojinaga` - America/Ojinaga
    * `America/Panama` - America/Panama
    * `America/Pangnirtung` - America/Pangnirtung
    * `America/Paramaribo` - America/Paramaribo
    * `America/Phoenix` - America/Phoenix
    * `America/Port-au-Prince` - America/Port-au-Prince
    * `America/Port_of_Spain` - America/Port_of_Spain
    * `America/Porto_Acre` - America/Porto_Acre
    * `America/Porto_Velho` - America/Porto_Velho
    * `America/Puerto_Rico` - America/Puerto_Rico
    * `America/Punta_Arenas` - America/Punta_Arenas
    * `America/Rainy_River` - America/Rainy_River
    * `America/Rankin_Inlet` - America/Rankin_Inlet
    * `America/Recife` - America/Recife
    * `America/Regina` - America/Regina
    * `America/Resolute` - America/Resolute
    * `America/Rio_Branco` - America/Rio_Branco
    * `America/Rosario` - America/Rosario
    * `America/Santa_Isabel` - America/Santa_Isabel
    * `America/Santarem` - America/Santarem
    * `America/Santiago` - America/Santiago
    * `America/Santo_Domingo` - America/Santo_Domingo
    * `America/Sao_Paulo` - America/Sao_Paulo
    * `America/Scoresbysund` - America/Scoresbysund
    * `America/Shiprock` - America/Shiprock
    * `America/Sitka` - America/Sitka
    * `America/St_Barthelemy` - America/St_Barthelemy
    * `America/St_Johns` - America/St_Johns
    * `America/St_Kitts` - America/St_Kitts
    * `America/St_Lucia` - America/St_Lucia
    * `America/St_Thomas` - America/St_Thomas
    * `America/St_Vincent` - America/St_Vincent
    * `America/Swift_Current` - America/Swift_Current
    * `America/Tegucigalpa` - America/Tegucigalpa
    * `America/Thule` - America/Thule
    * `America/Thunder_Bay` - America/Thunder_Bay
    * `America/Tijuana` - America/Tijuana
    * `America/Toronto` - America/Toronto
    * `America/Tortola` - America/Tortola
    * `America/Vancouver` - America/Vancouver
    * `America/Virgin` - America/Virgin
    * `America/Whitehorse` - America/Whitehorse
    * `America/Winnipeg` - America/Winnipeg
    * `America/Yakutat` - America/Yakutat
    * `America/Yellowknife` - America/Yellowknife
    * `Antarctica/Casey` - Antarctica/Casey
    * `Antarctica/Davis` - Antarctica/Davis
    * `Antarctica/DumontDUrville` - Antarctica/DumontDUrville
    * `Antarctica/Macquarie` - Antarctica/Macquarie
    * `Antarctica/Mawson` - Antarctica/Mawson
    * `Antarctica/McMurdo` - Antarctica/McMurdo
    * `Antarctica/Palmer` - Antarctica/Palmer
    * `Antarctica/Rothera` - Antarctica/Rothera
    * `Antarctica/South_Pole` - Antarctica/South_Pole
    * `Antarctica/Syowa` - Antarctica/Syowa
    * `Antarctica/Troll` - Antarctica/Troll
    * `Antarctica/Vostok` - Antarctica/Vostok
    * `Arctic/Longyearbyen` - Arctic/Longyearbyen
    * `Asia/Aden` - Asia/Aden
    * `Asia/Almaty` - Asia/Almaty
    * `Asia/Amman` - Asia/Amman
    * `Asia/Anadyr` - Asia/Anadyr
    * `Asia/Aqtau` - Asia/Aqtau
    * `Asia/Aqtobe` - Asia/Aqtobe
    * `Asia/Ashgabat` - Asia/Ashgabat
    * `Asia/Ashkhabad` - Asia/Ashkhabad
    * `Asia/Atyrau` - Asia/Atyrau
    * `Asia/Baghdad` - Asia/Baghdad
    * `Asia/Bahrain` - Asia/Bahrain
    * `Asia/Baku` - Asia/Baku
    * `Asia/Bangkok` - Asia/Bangkok
    * `Asia/Barnaul` - Asia/Barnaul
    * `Asia/Beirut` - Asia/Beirut
    * `Asia/Bishkek` - Asia/Bishkek
    * `Asia/Brunei` - Asia/Brunei
    * `Asia/Calcutta` - Asia/Calcutta
    * `Asia/Chita` - Asia/Chita
    * `Asia/Choibalsan` - Asia/Choibalsan
    * `Asia/Chongqing` - Asia/Chongqing
    * `Asia/Chungking` - Asia/Chungking
    * `Asia/Colombo` - Asia/Colombo
    * `Asia/Dacca` - Asia/Dacca
    * `Asia/Damascus` - Asia/Damascus
    * `Asia/Dhaka` - Asia/Dhaka
    * `Asia/Dili` - Asia/Dili
    * `Asia/Dubai` - Asia/Dubai
    * `Asia/Dushanbe` - Asia/Dushanbe
    * `Asia/Famagusta` - Asia/Famagusta
    * `Asia/Gaza` - Asia/Gaza
    * `Asia/Harbin` - Asia/Harbin
    * `Asia/Hebron` - Asia/Hebron
    * `Asia/Ho_Chi_Minh` - Asia/Ho_Chi_Minh
    * `Asia/Hong_Kong` - Asia/Hong_Kong
    * `Asia/Hovd` - Asia/Hovd
    * `Asia/Irkutsk` - Asia/Irkutsk
    * `Asia/Istanbul` - Asia/Istanbul
    * `Asia/Jakarta` - Asia/Jakarta
    * `Asia/Jayapura` - Asia/Jayapura
    * `Asia/Jerusalem` - Asia/Jerusalem
    * `Asia/Kabul` - Asia/Kabul
    * `Asia/Kamchatka` - Asia/Kamchatka
    * `Asia/Karachi` - Asia/Karachi
    * `Asia/Kashgar` - Asia/Kashgar
    * `Asia/Kathmandu` - Asia/Kathmandu
    * `Asia/Katmandu` - Asia/Katmandu
    * `Asia/Khandyga` - Asia/Khandyga
    * `Asia/Kolkata` - Asia/Kolkata
    * `Asia/Krasnoyarsk` - Asia/Krasnoyarsk
    * `Asia/Kuala_Lumpur` - Asia/Kuala_Lumpur
    * `Asia/Kuching` - Asia/Kuching
    * `Asia/Kuwait` - Asia/Kuwait
    * `Asia/Macao` - Asia/Macao
    * `Asia/Macau` - Asia/Macau
    * `Asia/Magadan` - Asia/Magadan
    * `Asia/Makassar` - Asia/Makassar
    * `Asia/Manila` - Asia/Manila
    * `Asia/Muscat` - Asia/Muscat
    * `Asia/Nicosia` - Asia/Nicosia
    * `Asia/Novokuznetsk` - Asia/Novokuznetsk
    * `Asia/Novosibirsk` - Asia/Novosibirsk
    * `Asia/Omsk` - Asia/Omsk
    * `Asia/Oral` - Asia/Oral
    * `Asia/Phnom_Penh` - Asia/Phnom_Penh
    * `Asia/Pontianak` - Asia/Pontianak
    * `Asia/Pyongyang` - Asia/Pyongyang
    * `Asia/Qatar` - Asia/Qatar
    * `Asia/Qostanay` - Asia/Qostanay
    * `Asia/Qyzylorda` - Asia/Qyzylorda
    * `Asia/Rangoon` - Asia/Rangoon
    * `Asia/Riyadh` - Asia/Riyadh
    * `Asia/Saigon` - Asia/Saigon
    * `Asia/Sakhalin` - Asia/Sakhalin
    * `Asia/Samarkand` - Asia/Samarkand
    * `Asia/Seoul` - Asia/Seoul
    * `Asia/Shanghai` - Asia/Shanghai
    * `Asia/Singapore` - Asia/Singapore
    * `Asia/Srednekolymsk` - Asia/Srednekolymsk
    * `Asia/Taipei` - Asia/Taipei
    * `Asia/Tashkent` - Asia/Tashkent
    * `Asia/Tbilisi` - Asia/Tbilisi
    * `Asia/Tehran` - Asia/Tehran
    * `Asia/Tel_Aviv` - Asia/Tel_Aviv
    * `Asia/Thimbu` - Asia/Thimbu
    * `Asia/Thimphu` - Asia/Thimphu
    * `Asia/Tokyo` - Asia/Tokyo
    * `Asia/Tomsk` - Asia/Tomsk
    * `Asia/Ujung_Pandang` - Asia/Ujung_Pandang
    * `Asia/Ulaanbaatar` - Asia/Ulaanbaatar
    * `Asia/Ulan_Bator` - Asia/Ulan_Bator
    * `Asia/Urumqi` - Asia/Urumqi
    * `Asia/Ust-Nera` - Asia/Ust-Nera
    * `Asia/Vientiane` - Asia/Vientiane
    * `Asia/Vladivostok` - Asia/Vladivostok
    * `Asia/Yakutsk` - Asia/Yakutsk
    * `Asia/Yangon` - Asia/Yangon
    * `Asia/Yekaterinburg` - Asia/Yekaterinburg
    * `Asia/Yerevan` - Asia/Yerevan
    * `Atlantic/Azores` - Atlantic/Azores
    * `Atlantic/Bermuda` - Atlantic/Bermuda
    * `Atlantic/Canary` - Atlantic/Canary
    * `Atlantic/Cape_Verde` - Atlantic/Cape_Verde
    * `Atlantic/Faeroe` - Atlantic/Faeroe
    * `Atlantic/Faroe` - Atlantic/Faroe
    * `Atlantic/Jan_Mayen` - Atlantic/Jan_Mayen
    * `Atlantic/Madeira` - Atlantic/Madeira
    * `Atlantic/Reykjavik` - Atlantic/Reykjavik
    * `Atlantic/South_Georgia` - Atlantic/South_Georgia
    * `Atlantic/St_Helena` - Atlantic/St_Helena
    * `Atlantic/Stanley` - Atlantic/Stanley
    * `Australia/ACT` - Australia/ACT
    * `Australia/Adelaide` - Australia/Adelaide
    * `Australia/Brisbane` - Australia/Brisbane
    * `Australia/Broken_Hill` - Australia/Broken_Hill
    * `Australia/Canberra` - Australia/Canberra
    * `Australia/Currie` - Australia/Currie
    * `Australia/Darwin` - Australia/Darwin
    * `Australia/Eucla` - Australia/Eucla
    * `Australia/Hobart` - Australia/Hobart
    * `Australia/LHI` - Australia/LHI
    * `Australia/Lindeman` - Australia/Lindeman
    * `Australia/Lord_Howe` - Australia/Lord_Howe
    * `Australia/Melbourne` - Australia/Melbourne
    * `Australia/NSW` - Australia/NSW
    * `Australia/North` - Australia/North
    * `Australia/Perth` - Australia/Perth
    * `Australia/Queensland` - Australia/Queensland
    * `Australia/South` - Australia/South
    * `Australia/Sydney` - Australia/Sydney
    * `Australia/Tasmania` - Australia/Tasmania
    * `Australia/Victoria` - Australia/Victoria
    * `Australia/West` - Australia/West
    * `Australia/Yancowinna` - Australia/Yancowinna
    * `Brazil/Acre` - Brazil/Acre
    * `Brazil/DeNoronha` - Brazil/DeNoronha
    * `Brazil/East` - Brazil/East
    * `Brazil/West` - Brazil/West
    * `CET` - CET
    * `CST6CDT` - CST6CDT
    * `Canada/Atlantic` - Canada/Atlantic
    * `Canada/Central` - Canada/Central
    * `Canada/Eastern` - Canada/Eastern
    * `Canada/Mountain` - Canada/Mountain
    * `Canada/Newfoundland` - Canada/Newfoundland
    * `Canada/Pacific` - Canada/Pacific
    * `Canada/Saskatchewan` - Canada/Saskatchewan
    * `Canada/Yukon` - Canada/Yukon
    * `Chile/Continental` - Chile/Continental
    * `Chile/EasterIsland` - Chile/EasterIsland
    * `Cuba` - Cuba
    * `EET` - EET
    * `EST` - EST
    * `EST5EDT` - EST5EDT
    * `Egypt` - Egypt
    * `Eire` - Eire
    * `Etc/GMT` - Etc/GMT
    * `Etc/GMT+0` - Etc/GMT+0
    * `Etc/GMT+1` - Etc/GMT+1
    * `Etc/GMT+10` - Etc/GMT+10
    * `Etc/GMT+11` - Etc/GMT+11
    * `Etc/GMT+12` - Etc/GMT+12
    * `Etc/GMT+2` - Etc/GMT+2
    * `Etc/GMT+3` - Etc/GMT+3
    * `Etc/GMT+4` - Etc/GMT+4
    * `Etc/GMT+5` - Etc/GMT+5
    * `Etc/GMT+6` - Etc/GMT+6
    * `Etc/GMT+7` - Etc/GMT+7
    * `Etc/GMT+8` - Etc/GMT+8
    * `Etc/GMT+9` - Etc/GMT+9
    * `Etc/GMT-0` - Etc/GMT-0
    * `Etc/GMT-1` - Etc/GMT-1
    * `Etc/GMT-10` - Etc/GMT-10
    * `Etc/GMT-11` - Etc/GMT-11
    * `Etc/GMT-12` - Etc/GMT-12
    * `Etc/GMT-13` - Etc/GMT-13
    * `Etc/GMT-14` - Etc/GMT-14
    * `Etc/GMT-2` - Etc/GMT-2
    * `Etc/GMT-3` - Etc/GMT-3
    * `Etc/GMT-4` - Etc/GMT-4
    * `Etc/GMT-5` - Etc/GMT-5
    * `Etc/GMT-6` - Etc/GMT-6
    * `Etc/GMT-7` - Etc/GMT-7
    * `Etc/GMT-8` - Etc/GMT-8
    * `Etc/GMT-9` - Etc/GMT-9
    * `Etc/GMT0` - Etc/GMT0
    * `Etc/Greenwich` - Etc/Greenwich
    * `Etc/UCT` - Etc/UCT
    * `Etc/UTC` - Etc/UTC
    * `Etc/Universal` - Etc/Universal
    * `Etc/Zulu` - Etc/Zulu
    * `Europe/Amsterdam` - Europe/Amsterdam
    * `Europe/Andorra` - Europe/Andorra
    * `Europe/Astrakhan` - Europe/Astrakhan
    * `Europe/Athens` - Europe/Athens
    * `Europe/Belfast` - Europe/Belfast
    * `Europe/Belgrade` - Europe/Belgrade
    * `Europe/Berlin` - Europe/Berlin
    * `Europe/Bratislava` - Europe/Bratislava
    * `Europe/Brussels` - Europe/Brussels
    * `Europe/Bucharest` - Europe/Bucharest
    * `Europe/Budapest` - Europe/Budapest
    * `Europe/Busingen` - Europe/Busingen
    * `Europe/Chisinau` - Europe/Chisinau
    * `Europe/Copenhagen` - Europe/Copenhagen
    * `Europe/Dublin` - Europe/Dublin
    * `Europe/Gibraltar` - Europe/Gibraltar
    * `Europe/Guernsey` - Europe/Guernsey
    * `Europe/Helsinki` - Europe/Helsinki
    * `Europe/Isle_of_Man` - Europe/Isle_of_Man
    * `Europe/Istanbul` - Europe/Istanbul
    * `Europe/Jersey` - Europe/Jersey
    * `Europe/Kaliningrad` - Europe/Kaliningrad
    * `Europe/Kiev` - Europe/Kiev
    * `Europe/Kirov` - Europe/Kirov
    * `Europe/Lisbon` - Europe/Lisbon
    * `Europe/Ljubljana` - Europe/Ljubljana
    * `Europe/London` - Europe/London
    * `Europe/Luxembourg` - Europe/Luxembourg
    * `Europe/Madrid` - Europe/Madrid
    * `Europe/Malta` - Europe/Malta
    * `Europe/Mariehamn` - Europe/Mariehamn
    * `Europe/Minsk` - Europe/Minsk
    * `Europe/Monaco` - Europe/Monaco
    * `Europe/Moscow` - Europe/Moscow
    * `Europe/Nicosia` - Europe/Nicosia
    * `Europe/Oslo` - Europe/Oslo
    * `Europe/Paris` - Europe/Paris
    * `Europe/Podgorica` - Europe/Podgorica
    * `Europe/Prague` - Europe/Prague
    * `Europe/Riga` - Europe/Riga
    * `Europe/Rome` - Europe/Rome
    * `Europe/Samara` - Europe/Samara
    * `Europe/San_Marino` - Europe/San_Marino
    * `Europe/Sarajevo` - Europe/Sarajevo
    * `Europe/Saratov` - Europe/Saratov
    * `Europe/Simferopol` - Europe/Simferopol
    * `Europe/Skopje` - Europe/Skopje
    * `Europe/Sofia` - Europe/Sofia
    * `Europe/Stockholm` - Europe/Stockholm
    * `Europe/Tallinn` - Europe/Tallinn
    * `Europe/Tirane` - Europe/Tirane
    * `Europe/Tiraspol` - Europe/Tiraspol
    * `Europe/Ulyanovsk` - Europe/Ulyanovsk
    * `Europe/Uzhgorod` - Europe/Uzhgorod
    * `Europe/Vaduz` - Europe/Vaduz
    * `Europe/Vatican` - Europe/Vatican
    * `Europe/Vienna` - Europe/Vienna
    * `Europe/Vilnius` - Europe/Vilnius
    * `Europe/Volgograd` - Europe/Volgograd
    * `Europe/Warsaw` - Europe/Warsaw
    * `Europe/Zagreb` - Europe/Zagreb
    * `Europe/Zaporozhye` - Europe/Zaporozhye
    * `Europe/Zurich` - Europe/Zurich
    * `GB` - GB
    * `GB-Eire` - GB-Eire
    * `GMT` - GMT
    * `GMT+0` - GMT+0
    * `GMT-0` - GMT-0
    * `GMT0` - GMT0
    * `Greenwich` - Greenwich
    * `HST` - HST
    * `Hongkong` - Hongkong
    * `Iceland` - Iceland
    * `Indian/Antananarivo` - Indian/Antananarivo
    * `Indian/Chagos` - Indian/Chagos
    * `Indian/Christmas` - Indian/Christmas
    * `Indian/Cocos` - Indian/Cocos
    * `Indian/Comoro` - Indian/Comoro
    * `Indian/Kerguelen` - Indian/Kerguelen
    * `Indian/Mahe` - Indian/Mahe
    * `Indian/Maldives` - Indian/Maldives
    * `Indian/Mauritius` - Indian/Mauritius
    * `Indian/Mayotte` - Indian/Mayotte
    * `Indian/Reunion` - Indian/Reunion
    * `Iran` - Iran
    * `Israel` - Israel
    * `Jamaica` - Jamaica
    * `Japan` - Japan
    * `Kwajalein` - Kwajalein
    * `Libya` - Libya
    * `MET` - MET
    * `MST` - MST
    * `MST7MDT` - MST7MDT
    * `Mexico/BajaNorte` - Mexico/BajaNorte
    * `Mexico/BajaSur` - Mexico/BajaSur
    * `Mexico/General` - Mexico/General
    * `NZ` - NZ
    * `NZ-CHAT` - NZ-CHAT
    * `Navajo` - Navajo
    * `PRC` - PRC
    * `PST8PDT` - PST8PDT
    * `Pacific/Apia` - Pacific/Apia
    * `Pacific/Auckland` - Pacific/Auckland
    * `Pacific/Bougainville` - Pacific/Bougainville
    * `Pacific/Chatham` - Pacific/Chatham
    * `Pacific/Chuuk` - Pacific/Chuuk
    * `Pacific/Easter` - Pacific/Easter
    * `Pacific/Efate` - Pacific/Efate
    * `Pacific/Enderbury` - Pacific/Enderbury
    * `Pacific/Fakaofo` - Pacific/Fakaofo
    * `Pacific/Fiji` - Pacific/Fiji
    * `Pacific/Funafuti` - Pacific/Funafuti
    * `Pacific/Galapagos` - Pacific/Galapagos
    * `Pacific/Gambier` - Pacific/Gambier
    * `Pacific/Guadalcanal` - Pacific/Guadalcanal
    * `Pacific/Guam` - Pacific/Guam
    * `Pacific/Honolulu` - Pacific/Honolulu
    * `Pacific/Johnston` - Pacific/Johnston
    * `Pacific/Kiritimati` - Pacific/Kiritimati
    * `Pacific/Kosrae` - Pacific/Kosrae
    * `Pacific/Kwajalein` - Pacific/Kwajalein
    * `Pacific/Majuro` - Pacific/Majuro
    * `Pacific/Marquesas` - Pacific/Marquesas
    * `Pacific/Midway` - Pacific/Midway
    * `Pacific/Nauru` - Pacific/Nauru
    * `Pacific/Niue` - Pacific/Niue
    * `Pacific/Norfolk` - Pacific/Norfolk
    * `Pacific/Noumea` - Pacific/Noumea
    * `Pacific/Pago_Pago` - Pacific/Pago_Pago
    * `Pacific/Palau` - Pacific/Palau
    * `Pacific/Pitcairn` - Pacific/Pitcairn
    * `Pacific/Pohnpei` - Pacific/Pohnpei
    * `Pacific/Ponape` - Pacific/Ponape
    * `Pacific/Port_Moresby` - Pacific/Port_Moresby
    * `Pacific/Rarotonga` - Pacific/Rarotonga
    * `Pacific/Saipan` - Pacific/Saipan
    * `Pacific/Samoa` - Pacific/Samoa
    * `Pacific/Tahiti` - Pacific/Tahiti
    * `Pacific/Tarawa` - Pacific/Tarawa
    * `Pacific/Tongatapu` - Pacific/Tongatapu
    * `Pacific/Truk` - Pacific/Truk
    * `Pacific/Wake` - Pacific/Wake
    * `Pacific/Wallis` - Pacific/Wallis
    * `Pacific/Yap` - Pacific/Yap
    * `Poland` - Poland
    * `Portugal` - Portugal
    * `ROC` - ROC
    * `ROK` - ROK
    * `Singapore` - Singapore
    * `Turkey` - Turkey
    * `UCT` - UCT
    * `US/Alaska` - US/Alaska
    * `US/Aleutian` - US/Aleutian
    * `US/Arizona` - US/Arizona
    * `US/Central` - US/Central
    * `US/East-Indiana` - US/East-Indiana
    * `US/Eastern` - US/Eastern
    * `US/Hawaii` - US/Hawaii
    * `US/Indiana-Starke` - US/Indiana-Starke
    * `US/Michigan` - US/Michigan
    * `US/Mountain` - US/Mountain
    * `US/Pacific` - US/Pacific
    * `US/Samoa` - US/Samoa
    * `UTC` - UTC
    * `Universal` - Universal
    * `W-SU` - W-SU
    * `WET` - WET
    * `Zulu` - Zulu
    """

    AFRICA_ABIDJAN = "Africa/Abidjan"
    AFRICA_ACCRA = "Africa/Accra"
    AFRICA_ADDIS_ABABA = "Africa/Addis_Ababa"
    AFRICA_ALGIERS = "Africa/Algiers"
    AFRICA_ASMARA = "Africa/Asmara"
    AFRICA_ASMERA = "Africa/Asmera"
    AFRICA_BAMAKO = "Africa/Bamako"
    AFRICA_BANGUI = "Africa/Bangui"
    AFRICA_BANJUL = "Africa/Banjul"
    AFRICA_BISSAU = "Africa/Bissau"
    AFRICA_BLANTYRE = "Africa/Blantyre"
    AFRICA_BRAZZAVILLE = "Africa/Brazzaville"
    AFRICA_BUJUMBURA = "Africa/Bujumbura"
    AFRICA_CAIRO = "Africa/Cairo"
    AFRICA_CASABLANCA = "Africa/Casablanca"
    AFRICA_CEUTA = "Africa/Ceuta"
    AFRICA_CONAKRY = "Africa/Conakry"
    AFRICA_DAKAR = "Africa/Dakar"
    AFRICA_DAR_ES_SALAAM = "Africa/Dar_es_Salaam"
    AFRICA_DJIBOUTI = "Africa/Djibouti"
    AFRICA_DOUALA = "Africa/Douala"
    AFRICA_EL_AAIUN = "Africa/El_Aaiun"
    AFRICA_FREETOWN = "Africa/Freetown"
    AFRICA_GABORONE = "Africa/Gaborone"
    AFRICA_HARARE = "Africa/Harare"
    AFRICA_JOHANNESBURG = "Africa/Johannesburg"
    AFRICA_JUBA = "Africa/Juba"
    AFRICA_KAMPALA = "Africa/Kampala"
    AFRICA_KHARTOUM = "Africa/Khartoum"
    AFRICA_KIGALI = "Africa/Kigali"
    AFRICA_KINSHASA = "Africa/Kinshasa"
    AFRICA_LAGOS = "Africa/Lagos"
    AFRICA_LIBREVILLE = "Africa/Libreville"
    AFRICA_LOME = "Africa/Lome"
    AFRICA_LUANDA = "Africa/Luanda"
    AFRICA_LUBUMBASHI = "Africa/Lubumbashi"
    AFRICA_LUSAKA = "Africa/Lusaka"
    AFRICA_MALABO = "Africa/Malabo"
    AFRICA_MAPUTO = "Africa/Maputo"
    AFRICA_MASERU = "Africa/Maseru"
    AFRICA_MBABANE = "Africa/Mbabane"
    AFRICA_MOGADISHU = "Africa/Mogadishu"
    AFRICA_MONROVIA = "Africa/Monrovia"
    AFRICA_NAIROBI = "Africa/Nairobi"
    AFRICA_NDJAMENA = "Africa/Ndjamena"
    AFRICA_NIAMEY = "Africa/Niamey"
    AFRICA_NOUAKCHOTT = "Africa/Nouakchott"
    AFRICA_OUAGADOUGOU = "Africa/Ouagadougou"
    AFRICA_PORTO_NOVO = "Africa/Porto-Novo"
    AFRICA_SAO_TOME = "Africa/Sao_Tome"
    AFRICA_TIMBUKTU = "Africa/Timbuktu"
    AFRICA_TRIPOLI = "Africa/Tripoli"
    AFRICA_TUNIS = "Africa/Tunis"
    AFRICA_WINDHOEK = "Africa/Windhoek"
    AMERICA_ADAK = "America/Adak"
    AMERICA_ANCHORAGE = "America/Anchorage"
    AMERICA_ANGUILLA = "America/Anguilla"
    AMERICA_ANTIGUA = "America/Antigua"
    AMERICA_ARAGUAINA = "America/Araguaina"
    AMERICA_ARGENTINA_BUENOS_AIRES = "America/Argentina/Buenos_Aires"
    AMERICA_ARGENTINA_CATAMARCA = "America/Argentina/Catamarca"
    AMERICA_ARGENTINA_COMOD_RIVADAVIA = "America/Argentina/ComodRivadavia"
    AMERICA_ARGENTINA_CORDOBA = "America/Argentina/Cordoba"
    AMERICA_ARGENTINA_JUJUY = "America/Argentina/Jujuy"
    AMERICA_ARGENTINA_LA_RIOJA = "America/Argentina/La_Rioja"
    AMERICA_ARGENTINA_MENDOZA = "America/Argentina/Mendoza"
    AMERICA_ARGENTINA_RIO_GALLEGOS = "America/Argentina/Rio_Gallegos"
    AMERICA_ARGENTINA_SALTA = "America/Argentina/Salta"
    AMERICA_ARGENTINA_SAN_JUAN = "America/Argentina/San_Juan"
    AMERICA_ARGENTINA_SAN_LUIS = "America/Argentina/San_Luis"
    AMERICA_ARGENTINA_TUCUMAN = "America/Argentina/Tucuman"
    AMERICA_ARGENTINA_USHUAIA = "America/Argentina/Ushuaia"
    AMERICA_ARUBA = "America/Aruba"
    AMERICA_ASUNCION = "America/Asuncion"
    AMERICA_ATIKOKAN = "America/Atikokan"
    AMERICA_ATKA = "America/Atka"
    AMERICA_BAHIA = "America/Bahia"
    AMERICA_BAHIA_BANDERAS = "America/Bahia_Banderas"
    AMERICA_BARBADOS = "America/Barbados"
    AMERICA_BELEM = "America/Belem"
    AMERICA_BELIZE = "America/Belize"
    AMERICA_BLANC_SABLON = "America/Blanc-Sablon"
    AMERICA_BOA_VISTA = "America/Boa_Vista"
    AMERICA_BOGOTA = "America/Bogota"
    AMERICA_BOISE = "America/Boise"
    AMERICA_BUENOS_AIRES = "America/Buenos_Aires"
    AMERICA_CAMBRIDGE_BAY = "America/Cambridge_Bay"
    AMERICA_CAMPO_GRANDE = "America/Campo_Grande"
    AMERICA_CANCUN = "America/Cancun"
    AMERICA_CARACAS = "America/Caracas"
    AMERICA_CATAMARCA = "America/Catamarca"
    AMERICA_CAYENNE = "America/Cayenne"
    AMERICA_CAYMAN = "America/Cayman"
    AMERICA_CHICAGO = "America/Chicago"
    AMERICA_CHIHUAHUA = "America/Chihuahua"
    AMERICA_CORAL_HARBOUR = "America/Coral_Harbour"
    AMERICA_CORDOBA = "America/Cordoba"
    AMERICA_COSTA_RICA = "America/Costa_Rica"
    AMERICA_CRESTON = "America/Creston"
    AMERICA_CUIABA = "America/Cuiaba"
    AMERICA_CURACAO = "America/Curacao"
    AMERICA_DANMARKSHAVN = "America/Danmarkshavn"
    AMERICA_DAWSON = "America/Dawson"
    AMERICA_DAWSON_CREEK = "America/Dawson_Creek"
    AMERICA_DENVER = "America/Denver"
    AMERICA_DETROIT = "America/Detroit"
    AMERICA_DOMINICA = "America/Dominica"
    AMERICA_EDMONTON = "America/Edmonton"
    AMERICA_EIRUNEPE = "America/Eirunepe"
    AMERICA_EL_SALVADOR = "America/El_Salvador"
    AMERICA_ENSENADA = "America/Ensenada"
    AMERICA_FORT_NELSON = "America/Fort_Nelson"
    AMERICA_FORT_WAYNE = "America/Fort_Wayne"
    AMERICA_FORTALEZA = "America/Fortaleza"
    AMERICA_GLACE_BAY = "America/Glace_Bay"
    AMERICA_GODTHAB = "America/Godthab"
    AMERICA_GOOSE_BAY = "America/Goose_Bay"
    AMERICA_GRAND_TURK = "America/Grand_Turk"
    AMERICA_GRENADA = "America/Grenada"
    AMERICA_GUADELOUPE = "America/Guadeloupe"
    AMERICA_GUATEMALA = "America/Guatemala"
    AMERICA_GUAYAQUIL = "America/Guayaquil"
    AMERICA_GUYANA = "America/Guyana"
    AMERICA_HALIFAX = "America/Halifax"
    AMERICA_HAVANA = "America/Havana"
    AMERICA_HERMOSILLO = "America/Hermosillo"
    AMERICA_INDIANA_INDIANAPOLIS = "America/Indiana/Indianapolis"
    AMERICA_INDIANA_KNOX = "America/Indiana/Knox"
    AMERICA_INDIANA_MARENGO = "America/Indiana/Marengo"
    AMERICA_INDIANA_PETERSBURG = "America/Indiana/Petersburg"
    AMERICA_INDIANA_TELL_CITY = "America/Indiana/Tell_City"
    AMERICA_INDIANA_VEVAY = "America/Indiana/Vevay"
    AMERICA_INDIANA_VINCENNES = "America/Indiana/Vincennes"
    AMERICA_INDIANA_WINAMAC = "America/Indiana/Winamac"
    AMERICA_INDIANAPOLIS = "America/Indianapolis"
    AMERICA_INUVIK = "America/Inuvik"
    AMERICA_IQALUIT = "America/Iqaluit"
    AMERICA_JAMAICA = "America/Jamaica"
    AMERICA_JUJUY = "America/Jujuy"
    AMERICA_JUNEAU = "America/Juneau"
    AMERICA_KENTUCKY_LOUISVILLE = "America/Kentucky/Louisville"
    AMERICA_KENTUCKY_MONTICELLO = "America/Kentucky/Monticello"
    AMERICA_KNOX_IN = "America/Knox_IN"
    AMERICA_KRALENDIJK = "America/Kralendijk"
    AMERICA_LA_PAZ = "America/La_Paz"
    AMERICA_LIMA = "America/Lima"
    AMERICA_LOS_ANGELES = "America/Los_Angeles"
    AMERICA_LOUISVILLE = "America/Louisville"
    AMERICA_LOWER_PRINCES = "America/Lower_Princes"
    AMERICA_MACEIO = "America/Maceio"
    AMERICA_MANAGUA = "America/Managua"
    AMERICA_MANAUS = "America/Manaus"
    AMERICA_MARIGOT = "America/Marigot"
    AMERICA_MARTINIQUE = "America/Martinique"
    AMERICA_MATAMOROS = "America/Matamoros"
    AMERICA_MAZATLAN = "America/Mazatlan"
    AMERICA_MENDOZA = "America/Mendoza"
    AMERICA_MENOMINEE = "America/Menominee"
    AMERICA_MERIDA = "America/Merida"
    AMERICA_METLAKATLA = "America/Metlakatla"
    AMERICA_MEXICO_CITY = "America/Mexico_City"
    AMERICA_MIQUELON = "America/Miquelon"
    AMERICA_MONCTON = "America/Moncton"
    AMERICA_MONTERREY = "America/Monterrey"
    AMERICA_MONTEVIDEO = "America/Montevideo"
    AMERICA_MONTREAL = "America/Montreal"
    AMERICA_MONTSERRAT = "America/Montserrat"
    AMERICA_NASSAU = "America/Nassau"
    AMERICA_NEW_YORK = "America/New_York"
    AMERICA_NIPIGON = "America/Nipigon"
    AMERICA_NOME = "America/Nome"
    AMERICA_NORONHA = "America/Noronha"
    AMERICA_NORTH_DAKOTA_BEULAH = "America/North_Dakota/Beulah"
    AMERICA_NORTH_DAKOTA_CENTER = "America/North_Dakota/Center"
    AMERICA_NORTH_DAKOTA_NEW_SALEM = "America/North_Dakota/New_Salem"
    AMERICA_NUUK = "America/Nuuk"
    AMERICA_OJINAGA = "America/Ojinaga"
    AMERICA_PANAMA = "America/Panama"
    AMERICA_PANGNIRTUNG = "America/Pangnirtung"
    AMERICA_PARAMARIBO = "America/Paramaribo"
    AMERICA_PHOENIX = "America/Phoenix"
    AMERICA_PORT_AU_PRINCE = "America/Port-au-Prince"
    AMERICA_PORT_OF_SPAIN = "America/Port_of_Spain"
    AMERICA_PORTO_ACRE = "America/Porto_Acre"
    AMERICA_PORTO_VELHO = "America/Porto_Velho"
    AMERICA_PUERTO_RICO = "America/Puerto_Rico"
    AMERICA_PUNTA_ARENAS = "America/Punta_Arenas"
    AMERICA_RAINY_RIVER = "America/Rainy_River"
    AMERICA_RANKIN_INLET = "America/Rankin_Inlet"
    AMERICA_RECIFE = "America/Recife"
    AMERICA_REGINA = "America/Regina"
    AMERICA_RESOLUTE = "America/Resolute"
    AMERICA_RIO_BRANCO = "America/Rio_Branco"
    AMERICA_ROSARIO = "America/Rosario"
    AMERICA_SANTA_ISABEL = "America/Santa_Isabel"
    AMERICA_SANTAREM = "America/Santarem"
    AMERICA_SANTIAGO = "America/Santiago"
    AMERICA_SANTO_DOMINGO = "America/Santo_Domingo"
    AMERICA_SAO_PAULO = "America/Sao_Paulo"
    AMERICA_SCORESBYSUND = "America/Scoresbysund"
    AMERICA_SHIPROCK = "America/Shiprock"
    AMERICA_SITKA = "America/Sitka"
    AMERICA_ST_BARTHELEMY = "America/St_Barthelemy"
    AMERICA_ST_JOHNS = "America/St_Johns"
    AMERICA_ST_KITTS = "America/St_Kitts"
    AMERICA_ST_LUCIA = "America/St_Lucia"
    AMERICA_ST_THOMAS = "America/St_Thomas"
    AMERICA_ST_VINCENT = "America/St_Vincent"
    AMERICA_SWIFT_CURRENT = "America/Swift_Current"
    AMERICA_TEGUCIGALPA = "America/Tegucigalpa"
    AMERICA_THULE = "America/Thule"
    AMERICA_THUNDER_BAY = "America/Thunder_Bay"
    AMERICA_TIJUANA = "America/Tijuana"
    AMERICA_TORONTO = "America/Toronto"
    AMERICA_TORTOLA = "America/Tortola"
    AMERICA_VANCOUVER = "America/Vancouver"
    AMERICA_VIRGIN = "America/Virgin"
    AMERICA_WHITEHORSE = "America/Whitehorse"
    AMERICA_WINNIPEG = "America/Winnipeg"
    AMERICA_YAKUTAT = "America/Yakutat"
    AMERICA_YELLOWKNIFE = "America/Yellowknife"
    ANTARCTICA_CASEY = "Antarctica/Casey"
    ANTARCTICA_DAVIS = "Antarctica/Davis"
    ANTARCTICA_DUMONT_D_URVILLE = "Antarctica/DumontDUrville"
    ANTARCTICA_MACQUARIE = "Antarctica/Macquarie"
    ANTARCTICA_MAWSON = "Antarctica/Mawson"
    ANTARCTICA_MC_MURDO = "Antarctica/McMurdo"
    ANTARCTICA_PALMER = "Antarctica/Palmer"
    ANTARCTICA_ROTHERA = "Antarctica/Rothera"
    ANTARCTICA_SOUTH_POLE = "Antarctica/South_Pole"
    ANTARCTICA_SYOWA = "Antarctica/Syowa"
    ANTARCTICA_TROLL = "Antarctica/Troll"
    ANTARCTICA_VOSTOK = "Antarctica/Vostok"
    ARCTIC_LONGYEARBYEN = "Arctic/Longyearbyen"
    ASIA_ADEN = "Asia/Aden"
    ASIA_ALMATY = "Asia/Almaty"
    ASIA_AMMAN = "Asia/Amman"
    ASIA_ANADYR = "Asia/Anadyr"
    ASIA_AQTAU = "Asia/Aqtau"
    ASIA_AQTOBE = "Asia/Aqtobe"
    ASIA_ASHGABAT = "Asia/Ashgabat"
    ASIA_ASHKHABAD = "Asia/Ashkhabad"
    ASIA_ATYRAU = "Asia/Atyrau"
    ASIA_BAGHDAD = "Asia/Baghdad"
    ASIA_BAHRAIN = "Asia/Bahrain"
    ASIA_BAKU = "Asia/Baku"
    ASIA_BANGKOK = "Asia/Bangkok"
    ASIA_BARNAUL = "Asia/Barnaul"
    ASIA_BEIRUT = "Asia/Beirut"
    ASIA_BISHKEK = "Asia/Bishkek"
    ASIA_BRUNEI = "Asia/Brunei"
    ASIA_CALCUTTA = "Asia/Calcutta"
    ASIA_CHITA = "Asia/Chita"
    ASIA_CHOIBALSAN = "Asia/Choibalsan"
    ASIA_CHONGQING = "Asia/Chongqing"
    ASIA_CHUNGKING = "Asia/Chungking"
    ASIA_COLOMBO = "Asia/Colombo"
    ASIA_DACCA = "Asia/Dacca"
    ASIA_DAMASCUS = "Asia/Damascus"
    ASIA_DHAKA = "Asia/Dhaka"
    ASIA_DILI = "Asia/Dili"
    ASIA_DUBAI = "Asia/Dubai"
    ASIA_DUSHANBE = "Asia/Dushanbe"
    ASIA_FAMAGUSTA = "Asia/Famagusta"
    ASIA_GAZA = "Asia/Gaza"
    ASIA_HARBIN = "Asia/Harbin"
    ASIA_HEBRON = "Asia/Hebron"
    ASIA_HO_CHI_MINH = "Asia/Ho_Chi_Minh"
    ASIA_HONG_KONG = "Asia/Hong_Kong"
    ASIA_HOVD = "Asia/Hovd"
    ASIA_IRKUTSK = "Asia/Irkutsk"
    ASIA_ISTANBUL = "Asia/Istanbul"
    ASIA_JAKARTA = "Asia/Jakarta"
    ASIA_JAYAPURA = "Asia/Jayapura"
    ASIA_JERUSALEM = "Asia/Jerusalem"
    ASIA_KABUL = "Asia/Kabul"
    ASIA_KAMCHATKA = "Asia/Kamchatka"
    ASIA_KARACHI = "Asia/Karachi"
    ASIA_KASHGAR = "Asia/Kashgar"
    ASIA_KATHMANDU = "Asia/Kathmandu"
    ASIA_KATMANDU = "Asia/Katmandu"
    ASIA_KHANDYGA = "Asia/Khandyga"
    ASIA_KOLKATA = "Asia/Kolkata"
    ASIA_KRASNOYARSK = "Asia/Krasnoyarsk"
    ASIA_KUALA_LUMPUR = "Asia/Kuala_Lumpur"
    ASIA_KUCHING = "Asia/Kuching"
    ASIA_KUWAIT = "Asia/Kuwait"
    ASIA_MACAO = "Asia/Macao"
    ASIA_MACAU = "Asia/Macau"
    ASIA_MAGADAN = "Asia/Magadan"
    ASIA_MAKASSAR = "Asia/Makassar"
    ASIA_MANILA = "Asia/Manila"
    ASIA_MUSCAT = "Asia/Muscat"
    ASIA_NICOSIA = "Asia/Nicosia"
    ASIA_NOVOKUZNETSK = "Asia/Novokuznetsk"
    ASIA_NOVOSIBIRSK = "Asia/Novosibirsk"
    ASIA_OMSK = "Asia/Omsk"
    ASIA_ORAL = "Asia/Oral"
    ASIA_PHNOM_PENH = "Asia/Phnom_Penh"
    ASIA_PONTIANAK = "Asia/Pontianak"
    ASIA_PYONGYANG = "Asia/Pyongyang"
    ASIA_QATAR = "Asia/Qatar"
    ASIA_QOSTANAY = "Asia/Qostanay"
    ASIA_QYZYLORDA = "Asia/Qyzylorda"
    ASIA_RANGOON = "Asia/Rangoon"
    ASIA_RIYADH = "Asia/Riyadh"
    ASIA_SAIGON = "Asia/Saigon"
    ASIA_SAKHALIN = "Asia/Sakhalin"
    ASIA_SAMARKAND = "Asia/Samarkand"
    ASIA_SEOUL = "Asia/Seoul"
    ASIA_SHANGHAI = "Asia/Shanghai"
    ASIA_SINGAPORE = "Asia/Singapore"
    ASIA_SREDNEKOLYMSK = "Asia/Srednekolymsk"
    ASIA_TAIPEI = "Asia/Taipei"
    ASIA_TASHKENT = "Asia/Tashkent"
    ASIA_TBILISI = "Asia/Tbilisi"
    ASIA_TEHRAN = "Asia/Tehran"
    ASIA_TEL_AVIV = "Asia/Tel_Aviv"
    ASIA_THIMBU = "Asia/Thimbu"
    ASIA_THIMPHU = "Asia/Thimphu"
    ASIA_TOKYO = "Asia/Tokyo"
    ASIA_TOMSK = "Asia/Tomsk"
    ASIA_UJUNG_PANDANG = "Asia/Ujung_Pandang"
    ASIA_ULAANBAATAR = "Asia/Ulaanbaatar"
    ASIA_ULAN_BATOR = "Asia/Ulan_Bator"
    ASIA_URUMQI = "Asia/Urumqi"
    ASIA_UST_NERA = "Asia/Ust-Nera"
    ASIA_VIENTIANE = "Asia/Vientiane"
    ASIA_VLADIVOSTOK = "Asia/Vladivostok"
    ASIA_YAKUTSK = "Asia/Yakutsk"
    ASIA_YANGON = "Asia/Yangon"
    ASIA_YEKATERINBURG = "Asia/Yekaterinburg"
    ASIA_YEREVAN = "Asia/Yerevan"
    ATLANTIC_AZORES = "Atlantic/Azores"
    ATLANTIC_BERMUDA = "Atlantic/Bermuda"
    ATLANTIC_CANARY = "Atlantic/Canary"
    ATLANTIC_CAPE_VERDE = "Atlantic/Cape_Verde"
    ATLANTIC_FAEROE = "Atlantic/Faeroe"
    ATLANTIC_FAROE = "Atlantic/Faroe"
    ATLANTIC_JAN_MAYEN = "Atlantic/Jan_Mayen"
    ATLANTIC_MADEIRA = "Atlantic/Madeira"
    ATLANTIC_REYKJAVIK = "Atlantic/Reykjavik"
    ATLANTIC_SOUTH_GEORGIA = "Atlantic/South_Georgia"
    ATLANTIC_ST_HELENA = "Atlantic/St_Helena"
    ATLANTIC_STANLEY = "Atlantic/Stanley"
    AUSTRALIA_ACT = "Australia/ACT"
    AUSTRALIA_ADELAIDE = "Australia/Adelaide"
    AUSTRALIA_BRISBANE = "Australia/Brisbane"
    AUSTRALIA_BROKEN_HILL = "Australia/Broken_Hill"
    AUSTRALIA_CANBERRA = "Australia/Canberra"
    AUSTRALIA_CURRIE = "Australia/Currie"
    AUSTRALIA_DARWIN = "Australia/Darwin"
    AUSTRALIA_EUCLA = "Australia/Eucla"
    AUSTRALIA_HOBART = "Australia/Hobart"
    AUSTRALIA_LHI = "Australia/LHI"
    AUSTRALIA_LINDEMAN = "Australia/Lindeman"
    AUSTRALIA_LORD_HOWE = "Australia/Lord_Howe"
    AUSTRALIA_MELBOURNE = "Australia/Melbourne"
    AUSTRALIA_NSW = "Australia/NSW"
    AUSTRALIA_NORTH = "Australia/North"
    AUSTRALIA_PERTH = "Australia/Perth"
    AUSTRALIA_QUEENSLAND = "Australia/Queensland"
    AUSTRALIA_SOUTH = "Australia/South"
    AUSTRALIA_SYDNEY = "Australia/Sydney"
    AUSTRALIA_TASMANIA = "Australia/Tasmania"
    AUSTRALIA_VICTORIA = "Australia/Victoria"
    AUSTRALIA_WEST = "Australia/West"
    AUSTRALIA_YANCOWINNA = "Australia/Yancowinna"
    BRAZIL_ACRE = "Brazil/Acre"
    BRAZIL_DE_NORONHA = "Brazil/DeNoronha"
    BRAZIL_EAST = "Brazil/East"
    BRAZIL_WEST = "Brazil/West"
    CET = "CET"
    CST6CDT = "CST6CDT"
    CANADA_ATLANTIC = "Canada/Atlantic"
    CANADA_CENTRAL = "Canada/Central"
    CANADA_EASTERN = "Canada/Eastern"
    CANADA_MOUNTAIN = "Canada/Mountain"
    CANADA_NEWFOUNDLAND = "Canada/Newfoundland"
    CANADA_PACIFIC = "Canada/Pacific"
    CANADA_SASKATCHEWAN = "Canada/Saskatchewan"
    CANADA_YUKON = "Canada/Yukon"
    CHILE_CONTINENTAL = "Chile/Continental"
    CHILE_EASTER_ISLAND = "Chile/EasterIsland"
    CUBA = "Cuba"
    EET = "EET"
    EST = "EST"
    EST5EDT = "EST5EDT"
    EGYPT = "Egypt"
    EIRE = "Eire"
    ETC_GMT = "Etc/GMT"
    ETC_GMT0 = "Etc/GMT+0"
    ETC_GMT1 = "Etc/GMT+1"
    ETC_GMT10 = "Etc/GMT+10"
    ETC_GMT11 = "Etc/GMT+11"
    ETC_GMT12 = "Etc/GMT+12"
    ETC_GMT2 = "Etc/GMT+2"
    ETC_GMT3 = "Etc/GMT+3"
    ETC_GMT4 = "Etc/GMT+4"
    ETC_GMT5 = "Etc/GMT+5"
    ETC_GMT6 = "Etc/GMT+6"
    ETC_GMT7 = "Etc/GMT+7"
    ETC_GMT8 = "Etc/GMT+8"
    ETC_GMT9 = "Etc/GMT+9"
    ETC_GMT13 = "Etc/GMT-13"
    ETC_GMT14 = "Etc/GMT-14"
    ETC_GREENWICH = "Etc/Greenwich"
    ETC_UCT = "Etc/UCT"
    ETC_UTC = "Etc/UTC"
    ETC_UNIVERSAL = "Etc/Universal"
    ETC_ZULU = "Etc/Zulu"
    EUROPE_AMSTERDAM = "Europe/Amsterdam"
    EUROPE_ANDORRA = "Europe/Andorra"
    EUROPE_ASTRAKHAN = "Europe/Astrakhan"
    EUROPE_ATHENS = "Europe/Athens"
    EUROPE_BELFAST = "Europe/Belfast"
    EUROPE_BELGRADE = "Europe/Belgrade"
    EUROPE_BERLIN = "Europe/Berlin"
    EUROPE_BRATISLAVA = "Europe/Bratislava"
    EUROPE_BRUSSELS = "Europe/Brussels"
    EUROPE_BUCHAREST = "Europe/Bucharest"
    EUROPE_BUDAPEST = "Europe/Budapest"
    EUROPE_BUSINGEN = "Europe/Busingen"
    EUROPE_CHISINAU = "Europe/Chisinau"
    EUROPE_COPENHAGEN = "Europe/Copenhagen"
    EUROPE_DUBLIN = "Europe/Dublin"
    EUROPE_GIBRALTAR = "Europe/Gibraltar"
    EUROPE_GUERNSEY = "Europe/Guernsey"
    EUROPE_HELSINKI = "Europe/Helsinki"
    EUROPE_ISLE_OF_MAN = "Europe/Isle_of_Man"
    EUROPE_ISTANBUL = "Europe/Istanbul"
    EUROPE_JERSEY = "Europe/Jersey"
    EUROPE_KALININGRAD = "Europe/Kaliningrad"
    EUROPE_KIEV = "Europe/Kiev"
    EUROPE_KIROV = "Europe/Kirov"
    EUROPE_LISBON = "Europe/Lisbon"
    EUROPE_LJUBLJANA = "Europe/Ljubljana"
    EUROPE_LONDON = "Europe/London"
    EUROPE_LUXEMBOURG = "Europe/Luxembourg"
    EUROPE_MADRID = "Europe/Madrid"
    EUROPE_MALTA = "Europe/Malta"
    EUROPE_MARIEHAMN = "Europe/Mariehamn"
    EUROPE_MINSK = "Europe/Minsk"
    EUROPE_MONACO = "Europe/Monaco"
    EUROPE_MOSCOW = "Europe/Moscow"
    EUROPE_NICOSIA = "Europe/Nicosia"
    EUROPE_OSLO = "Europe/Oslo"
    EUROPE_PARIS = "Europe/Paris"
    EUROPE_PODGORICA = "Europe/Podgorica"
    EUROPE_PRAGUE = "Europe/Prague"
    EUROPE_RIGA = "Europe/Riga"
    EUROPE_ROME = "Europe/Rome"
    EUROPE_SAMARA = "Europe/Samara"
    EUROPE_SAN_MARINO = "Europe/San_Marino"
    EUROPE_SARAJEVO = "Europe/Sarajevo"
    EUROPE_SARATOV = "Europe/Saratov"
    EUROPE_SIMFEROPOL = "Europe/Simferopol"
    EUROPE_SKOPJE = "Europe/Skopje"
    EUROPE_SOFIA = "Europe/Sofia"
    EUROPE_STOCKHOLM = "Europe/Stockholm"
    EUROPE_TALLINN = "Europe/Tallinn"
    EUROPE_TIRANE = "Europe/Tirane"
    EUROPE_TIRASPOL = "Europe/Tiraspol"
    EUROPE_ULYANOVSK = "Europe/Ulyanovsk"
    EUROPE_UZHGOROD = "Europe/Uzhgorod"
    EUROPE_VADUZ = "Europe/Vaduz"
    EUROPE_VATICAN = "Europe/Vatican"
    EUROPE_VIENNA = "Europe/Vienna"
    EUROPE_VILNIUS = "Europe/Vilnius"
    EUROPE_VOLGOGRAD = "Europe/Volgograd"
    EUROPE_WARSAW = "Europe/Warsaw"
    EUROPE_ZAGREB = "Europe/Zagreb"
    EUROPE_ZAPOROZHYE = "Europe/Zaporozhye"
    EUROPE_ZURICH = "Europe/Zurich"
    GB = "GB"
    GB_EIRE = "GB-Eire"
    GMT = "GMT"
    GMT0 = "GMT+0"
    GREENWICH = "Greenwich"
    HST = "HST"
    HONGKONG = "Hongkong"
    ICELAND = "Iceland"
    INDIAN_ANTANANARIVO = "Indian/Antananarivo"
    INDIAN_CHAGOS = "Indian/Chagos"
    INDIAN_CHRISTMAS = "Indian/Christmas"
    INDIAN_COCOS = "Indian/Cocos"
    INDIAN_COMORO = "Indian/Comoro"
    INDIAN_KERGUELEN = "Indian/Kerguelen"
    INDIAN_MAHE = "Indian/Mahe"
    INDIAN_MALDIVES = "Indian/Maldives"
    INDIAN_MAURITIUS = "Indian/Mauritius"
    INDIAN_MAYOTTE = "Indian/Mayotte"
    INDIAN_REUNION = "Indian/Reunion"
    IRAN = "Iran"
    ISRAEL = "Israel"
    JAMAICA = "Jamaica"
    JAPAN = "Japan"
    KWAJALEIN = "Kwajalein"
    LIBYA = "Libya"
    MET = "MET"
    MST = "MST"
    MST7MDT = "MST7MDT"
    MEXICO_BAJA_NORTE = "Mexico/BajaNorte"
    MEXICO_BAJA_SUR = "Mexico/BajaSur"
    MEXICO_GENERAL = "Mexico/General"
    NZ = "NZ"
    NZ_CHAT = "NZ-CHAT"
    NAVAJO = "Navajo"
    PRC = "PRC"
    PST8PDT = "PST8PDT"
    PACIFIC_APIA = "Pacific/Apia"
    PACIFIC_AUCKLAND = "Pacific/Auckland"
    PACIFIC_BOUGAINVILLE = "Pacific/Bougainville"
    PACIFIC_CHATHAM = "Pacific/Chatham"
    PACIFIC_CHUUK = "Pacific/Chuuk"
    PACIFIC_EASTER = "Pacific/Easter"
    PACIFIC_EFATE = "Pacific/Efate"
    PACIFIC_ENDERBURY = "Pacific/Enderbury"
    PACIFIC_FAKAOFO = "Pacific/Fakaofo"
    PACIFIC_FIJI = "Pacific/Fiji"
    PACIFIC_FUNAFUTI = "Pacific/Funafuti"
    PACIFIC_GALAPAGOS = "Pacific/Galapagos"
    PACIFIC_GAMBIER = "Pacific/Gambier"
    PACIFIC_GUADALCANAL = "Pacific/Guadalcanal"
    PACIFIC_GUAM = "Pacific/Guam"
    PACIFIC_HONOLULU = "Pacific/Honolulu"
    PACIFIC_JOHNSTON = "Pacific/Johnston"
    PACIFIC_KIRITIMATI = "Pacific/Kiritimati"
    PACIFIC_KOSRAE = "Pacific/Kosrae"
    PACIFIC_KWAJALEIN = "Pacific/Kwajalein"
    PACIFIC_MAJURO = "Pacific/Majuro"
    PACIFIC_MARQUESAS = "Pacific/Marquesas"
    PACIFIC_MIDWAY = "Pacific/Midway"
    PACIFIC_NAURU = "Pacific/Nauru"
    PACIFIC_NIUE = "Pacific/Niue"
    PACIFIC_NORFOLK = "Pacific/Norfolk"
    PACIFIC_NOUMEA = "Pacific/Noumea"
    PACIFIC_PAGO_PAGO = "Pacific/Pago_Pago"
    PACIFIC_PALAU = "Pacific/Palau"
    PACIFIC_PITCAIRN = "Pacific/Pitcairn"
    PACIFIC_POHNPEI = "Pacific/Pohnpei"
    PACIFIC_PONAPE = "Pacific/Ponape"
    PACIFIC_PORT_MORESBY = "Pacific/Port_Moresby"
    PACIFIC_RAROTONGA = "Pacific/Rarotonga"
    PACIFIC_SAIPAN = "Pacific/Saipan"
    PACIFIC_SAMOA = "Pacific/Samoa"
    PACIFIC_TAHITI = "Pacific/Tahiti"
    PACIFIC_TARAWA = "Pacific/Tarawa"
    PACIFIC_TONGATAPU = "Pacific/Tongatapu"
    PACIFIC_TRUK = "Pacific/Truk"
    PACIFIC_WAKE = "Pacific/Wake"
    PACIFIC_WALLIS = "Pacific/Wallis"
    PACIFIC_YAP = "Pacific/Yap"
    POLAND = "Poland"
    PORTUGAL = "Portugal"
    ROC = "ROC"
    ROK = "ROK"
    SINGAPORE = "Singapore"
    TURKEY = "Turkey"
    UCT = "UCT"
    US_ALASKA = "US/Alaska"
    US_ALEUTIAN = "US/Aleutian"
    US_ARIZONA = "US/Arizona"
    US_CENTRAL = "US/Central"
    US_EAST_INDIANA = "US/East-Indiana"
    US_EASTERN = "US/Eastern"
    US_HAWAII = "US/Hawaii"
    US_INDIANA_STARKE = "US/Indiana-Starke"
    US_MICHIGAN = "US/Michigan"
    US_MOUNTAIN = "US/Mountain"
    US_PACIFIC = "US/Pacific"
    US_SAMOA = "US/Samoa"
    UTC = "UTC"
    UNIVERSAL = "Universal"
    W_SU = "W-SU"
    WET = "WET"
    ZULU = "Zulu"

    def visit(
        self,
        africa_abidjan: typing.Callable[[], T_Result],
        africa_accra: typing.Callable[[], T_Result],
        africa_addis_ababa: typing.Callable[[], T_Result],
        africa_algiers: typing.Callable[[], T_Result],
        africa_asmara: typing.Callable[[], T_Result],
        africa_asmera: typing.Callable[[], T_Result],
        africa_bamako: typing.Callable[[], T_Result],
        africa_bangui: typing.Callable[[], T_Result],
        africa_banjul: typing.Callable[[], T_Result],
        africa_bissau: typing.Callable[[], T_Result],
        africa_blantyre: typing.Callable[[], T_Result],
        africa_brazzaville: typing.Callable[[], T_Result],
        africa_bujumbura: typing.Callable[[], T_Result],
        africa_cairo: typing.Callable[[], T_Result],
        africa_casablanca: typing.Callable[[], T_Result],
        africa_ceuta: typing.Callable[[], T_Result],
        africa_conakry: typing.Callable[[], T_Result],
        africa_dakar: typing.Callable[[], T_Result],
        africa_dar_es_salaam: typing.Callable[[], T_Result],
        africa_djibouti: typing.Callable[[], T_Result],
        africa_douala: typing.Callable[[], T_Result],
        africa_el_aaiun: typing.Callable[[], T_Result],
        africa_freetown: typing.Callable[[], T_Result],
        africa_gaborone: typing.Callable[[], T_Result],
        africa_harare: typing.Callable[[], T_Result],
        africa_johannesburg: typing.Callable[[], T_Result],
        africa_juba: typing.Callable[[], T_Result],
        africa_kampala: typing.Callable[[], T_Result],
        africa_khartoum: typing.Callable[[], T_Result],
        africa_kigali: typing.Callable[[], T_Result],
        africa_kinshasa: typing.Callable[[], T_Result],
        africa_lagos: typing.Callable[[], T_Result],
        africa_libreville: typing.Callable[[], T_Result],
        africa_lome: typing.Callable[[], T_Result],
        africa_luanda: typing.Callable[[], T_Result],
        africa_lubumbashi: typing.Callable[[], T_Result],
        africa_lusaka: typing.Callable[[], T_Result],
        africa_malabo: typing.Callable[[], T_Result],
        africa_maputo: typing.Callable[[], T_Result],
        africa_maseru: typing.Callable[[], T_Result],
        africa_mbabane: typing.Callable[[], T_Result],
        africa_mogadishu: typing.Callable[[], T_Result],
        africa_monrovia: typing.Callable[[], T_Result],
        africa_nairobi: typing.Callable[[], T_Result],
        africa_ndjamena: typing.Callable[[], T_Result],
        africa_niamey: typing.Callable[[], T_Result],
        africa_nouakchott: typing.Callable[[], T_Result],
        africa_ouagadougou: typing.Callable[[], T_Result],
        africa_porto_novo: typing.Callable[[], T_Result],
        africa_sao_tome: typing.Callable[[], T_Result],
        africa_timbuktu: typing.Callable[[], T_Result],
        africa_tripoli: typing.Callable[[], T_Result],
        africa_tunis: typing.Callable[[], T_Result],
        africa_windhoek: typing.Callable[[], T_Result],
        america_adak: typing.Callable[[], T_Result],
        america_anchorage: typing.Callable[[], T_Result],
        america_anguilla: typing.Callable[[], T_Result],
        america_antigua: typing.Callable[[], T_Result],
        america_araguaina: typing.Callable[[], T_Result],
        america_argentina_buenos_aires: typing.Callable[[], T_Result],
        america_argentina_catamarca: typing.Callable[[], T_Result],
        america_argentina_comod_rivadavia: typing.Callable[[], T_Result],
        america_argentina_cordoba: typing.Callable[[], T_Result],
        america_argentina_jujuy: typing.Callable[[], T_Result],
        america_argentina_la_rioja: typing.Callable[[], T_Result],
        america_argentina_mendoza: typing.Callable[[], T_Result],
        america_argentina_rio_gallegos: typing.Callable[[], T_Result],
        america_argentina_salta: typing.Callable[[], T_Result],
        america_argentina_san_juan: typing.Callable[[], T_Result],
        america_argentina_san_luis: typing.Callable[[], T_Result],
        america_argentina_tucuman: typing.Callable[[], T_Result],
        america_argentina_ushuaia: typing.Callable[[], T_Result],
        america_aruba: typing.Callable[[], T_Result],
        america_asuncion: typing.Callable[[], T_Result],
        america_atikokan: typing.Callable[[], T_Result],
        america_atka: typing.Callable[[], T_Result],
        america_bahia: typing.Callable[[], T_Result],
        america_bahia_banderas: typing.Callable[[], T_Result],
        america_barbados: typing.Callable[[], T_Result],
        america_belem: typing.Callable[[], T_Result],
        america_belize: typing.Callable[[], T_Result],
        america_blanc_sablon: typing.Callable[[], T_Result],
        america_boa_vista: typing.Callable[[], T_Result],
        america_bogota: typing.Callable[[], T_Result],
        america_boise: typing.Callable[[], T_Result],
        america_buenos_aires: typing.Callable[[], T_Result],
        america_cambridge_bay: typing.Callable[[], T_Result],
        america_campo_grande: typing.Callable[[], T_Result],
        america_cancun: typing.Callable[[], T_Result],
        america_caracas: typing.Callable[[], T_Result],
        america_catamarca: typing.Callable[[], T_Result],
        america_cayenne: typing.Callable[[], T_Result],
        america_cayman: typing.Callable[[], T_Result],
        america_chicago: typing.Callable[[], T_Result],
        america_chihuahua: typing.Callable[[], T_Result],
        america_coral_harbour: typing.Callable[[], T_Result],
        america_cordoba: typing.Callable[[], T_Result],
        america_costa_rica: typing.Callable[[], T_Result],
        america_creston: typing.Callable[[], T_Result],
        america_cuiaba: typing.Callable[[], T_Result],
        america_curacao: typing.Callable[[], T_Result],
        america_danmarkshavn: typing.Callable[[], T_Result],
        america_dawson: typing.Callable[[], T_Result],
        america_dawson_creek: typing.Callable[[], T_Result],
        america_denver: typing.Callable[[], T_Result],
        america_detroit: typing.Callable[[], T_Result],
        america_dominica: typing.Callable[[], T_Result],
        america_edmonton: typing.Callable[[], T_Result],
        america_eirunepe: typing.Callable[[], T_Result],
        america_el_salvador: typing.Callable[[], T_Result],
        america_ensenada: typing.Callable[[], T_Result],
        america_fort_nelson: typing.Callable[[], T_Result],
        america_fort_wayne: typing.Callable[[], T_Result],
        america_fortaleza: typing.Callable[[], T_Result],
        america_glace_bay: typing.Callable[[], T_Result],
        america_godthab: typing.Callable[[], T_Result],
        america_goose_bay: typing.Callable[[], T_Result],
        america_grand_turk: typing.Callable[[], T_Result],
        america_grenada: typing.Callable[[], T_Result],
        america_guadeloupe: typing.Callable[[], T_Result],
        america_guatemala: typing.Callable[[], T_Result],
        america_guayaquil: typing.Callable[[], T_Result],
        america_guyana: typing.Callable[[], T_Result],
        america_halifax: typing.Callable[[], T_Result],
        america_havana: typing.Callable[[], T_Result],
        america_hermosillo: typing.Callable[[], T_Result],
        america_indiana_indianapolis: typing.Callable[[], T_Result],
        america_indiana_knox: typing.Callable[[], T_Result],
        america_indiana_marengo: typing.Callable[[], T_Result],
        america_indiana_petersburg: typing.Callable[[], T_Result],
        america_indiana_tell_city: typing.Callable[[], T_Result],
        america_indiana_vevay: typing.Callable[[], T_Result],
        america_indiana_vincennes: typing.Callable[[], T_Result],
        america_indiana_winamac: typing.Callable[[], T_Result],
        america_indianapolis: typing.Callable[[], T_Result],
        america_inuvik: typing.Callable[[], T_Result],
        america_iqaluit: typing.Callable[[], T_Result],
        america_jamaica: typing.Callable[[], T_Result],
        america_jujuy: typing.Callable[[], T_Result],
        america_juneau: typing.Callable[[], T_Result],
        america_kentucky_louisville: typing.Callable[[], T_Result],
        america_kentucky_monticello: typing.Callable[[], T_Result],
        america_knox_in: typing.Callable[[], T_Result],
        america_kralendijk: typing.Callable[[], T_Result],
        america_la_paz: typing.Callable[[], T_Result],
        america_lima: typing.Callable[[], T_Result],
        america_los_angeles: typing.Callable[[], T_Result],
        america_louisville: typing.Callable[[], T_Result],
        america_lower_princes: typing.Callable[[], T_Result],
        america_maceio: typing.Callable[[], T_Result],
        america_managua: typing.Callable[[], T_Result],
        america_manaus: typing.Callable[[], T_Result],
        america_marigot: typing.Callable[[], T_Result],
        america_martinique: typing.Callable[[], T_Result],
        america_matamoros: typing.Callable[[], T_Result],
        america_mazatlan: typing.Callable[[], T_Result],
        america_mendoza: typing.Callable[[], T_Result],
        america_menominee: typing.Callable[[], T_Result],
        america_merida: typing.Callable[[], T_Result],
        america_metlakatla: typing.Callable[[], T_Result],
        america_mexico_city: typing.Callable[[], T_Result],
        america_miquelon: typing.Callable[[], T_Result],
        america_moncton: typing.Callable[[], T_Result],
        america_monterrey: typing.Callable[[], T_Result],
        america_montevideo: typing.Callable[[], T_Result],
        america_montreal: typing.Callable[[], T_Result],
        america_montserrat: typing.Callable[[], T_Result],
        america_nassau: typing.Callable[[], T_Result],
        america_new_york: typing.Callable[[], T_Result],
        america_nipigon: typing.Callable[[], T_Result],
        america_nome: typing.Callable[[], T_Result],
        america_noronha: typing.Callable[[], T_Result],
        america_north_dakota_beulah: typing.Callable[[], T_Result],
        america_north_dakota_center: typing.Callable[[], T_Result],
        america_north_dakota_new_salem: typing.Callable[[], T_Result],
        america_nuuk: typing.Callable[[], T_Result],
        america_ojinaga: typing.Callable[[], T_Result],
        america_panama: typing.Callable[[], T_Result],
        america_pangnirtung: typing.Callable[[], T_Result],
        america_paramaribo: typing.Callable[[], T_Result],
        america_phoenix: typing.Callable[[], T_Result],
        america_port_au_prince: typing.Callable[[], T_Result],
        america_port_of_spain: typing.Callable[[], T_Result],
        america_porto_acre: typing.Callable[[], T_Result],
        america_porto_velho: typing.Callable[[], T_Result],
        america_puerto_rico: typing.Callable[[], T_Result],
        america_punta_arenas: typing.Callable[[], T_Result],
        america_rainy_river: typing.Callable[[], T_Result],
        america_rankin_inlet: typing.Callable[[], T_Result],
        america_recife: typing.Callable[[], T_Result],
        america_regina: typing.Callable[[], T_Result],
        america_resolute: typing.Callable[[], T_Result],
        america_rio_branco: typing.Callable[[], T_Result],
        america_rosario: typing.Callable[[], T_Result],
        america_santa_isabel: typing.Callable[[], T_Result],
        america_santarem: typing.Callable[[], T_Result],
        america_santiago: typing.Callable[[], T_Result],
        america_santo_domingo: typing.Callable[[], T_Result],
        america_sao_paulo: typing.Callable[[], T_Result],
        america_scoresbysund: typing.Callable[[], T_Result],
        america_shiprock: typing.Callable[[], T_Result],
        america_sitka: typing.Callable[[], T_Result],
        america_st_barthelemy: typing.Callable[[], T_Result],
        america_st_johns: typing.Callable[[], T_Result],
        america_st_kitts: typing.Callable[[], T_Result],
        america_st_lucia: typing.Callable[[], T_Result],
        america_st_thomas: typing.Callable[[], T_Result],
        america_st_vincent: typing.Callable[[], T_Result],
        america_swift_current: typing.Callable[[], T_Result],
        america_tegucigalpa: typing.Callable[[], T_Result],
        america_thule: typing.Callable[[], T_Result],
        america_thunder_bay: typing.Callable[[], T_Result],
        america_tijuana: typing.Callable[[], T_Result],
        america_toronto: typing.Callable[[], T_Result],
        america_tortola: typing.Callable[[], T_Result],
        america_vancouver: typing.Callable[[], T_Result],
        america_virgin: typing.Callable[[], T_Result],
        america_whitehorse: typing.Callable[[], T_Result],
        america_winnipeg: typing.Callable[[], T_Result],
        america_yakutat: typing.Callable[[], T_Result],
        america_yellowknife: typing.Callable[[], T_Result],
        antarctica_casey: typing.Callable[[], T_Result],
        antarctica_davis: typing.Callable[[], T_Result],
        antarctica_dumont_d_urville: typing.Callable[[], T_Result],
        antarctica_macquarie: typing.Callable[[], T_Result],
        antarctica_mawson: typing.Callable[[], T_Result],
        antarctica_mc_murdo: typing.Callable[[], T_Result],
        antarctica_palmer: typing.Callable[[], T_Result],
        antarctica_rothera: typing.Callable[[], T_Result],
        antarctica_south_pole: typing.Callable[[], T_Result],
        antarctica_syowa: typing.Callable[[], T_Result],
        antarctica_troll: typing.Callable[[], T_Result],
        antarctica_vostok: typing.Callable[[], T_Result],
        arctic_longyearbyen: typing.Callable[[], T_Result],
        asia_aden: typing.Callable[[], T_Result],
        asia_almaty: typing.Callable[[], T_Result],
        asia_amman: typing.Callable[[], T_Result],
        asia_anadyr: typing.Callable[[], T_Result],
        asia_aqtau: typing.Callable[[], T_Result],
        asia_aqtobe: typing.Callable[[], T_Result],
        asia_ashgabat: typing.Callable[[], T_Result],
        asia_ashkhabad: typing.Callable[[], T_Result],
        asia_atyrau: typing.Callable[[], T_Result],
        asia_baghdad: typing.Callable[[], T_Result],
        asia_bahrain: typing.Callable[[], T_Result],
        asia_baku: typing.Callable[[], T_Result],
        asia_bangkok: typing.Callable[[], T_Result],
        asia_barnaul: typing.Callable[[], T_Result],
        asia_beirut: typing.Callable[[], T_Result],
        asia_bishkek: typing.Callable[[], T_Result],
        asia_brunei: typing.Callable[[], T_Result],
        asia_calcutta: typing.Callable[[], T_Result],
        asia_chita: typing.Callable[[], T_Result],
        asia_choibalsan: typing.Callable[[], T_Result],
        asia_chongqing: typing.Callable[[], T_Result],
        asia_chungking: typing.Callable[[], T_Result],
        asia_colombo: typing.Callable[[], T_Result],
        asia_dacca: typing.Callable[[], T_Result],
        asia_damascus: typing.Callable[[], T_Result],
        asia_dhaka: typing.Callable[[], T_Result],
        asia_dili: typing.Callable[[], T_Result],
        asia_dubai: typing.Callable[[], T_Result],
        asia_dushanbe: typing.Callable[[], T_Result],
        asia_famagusta: typing.Callable[[], T_Result],
        asia_gaza: typing.Callable[[], T_Result],
        asia_harbin: typing.Callable[[], T_Result],
        asia_hebron: typing.Callable[[], T_Result],
        asia_ho_chi_minh: typing.Callable[[], T_Result],
        asia_hong_kong: typing.Callable[[], T_Result],
        asia_hovd: typing.Callable[[], T_Result],
        asia_irkutsk: typing.Callable[[], T_Result],
        asia_istanbul: typing.Callable[[], T_Result],
        asia_jakarta: typing.Callable[[], T_Result],
        asia_jayapura: typing.Callable[[], T_Result],
        asia_jerusalem: typing.Callable[[], T_Result],
        asia_kabul: typing.Callable[[], T_Result],
        asia_kamchatka: typing.Callable[[], T_Result],
        asia_karachi: typing.Callable[[], T_Result],
        asia_kashgar: typing.Callable[[], T_Result],
        asia_kathmandu: typing.Callable[[], T_Result],
        asia_katmandu: typing.Callable[[], T_Result],
        asia_khandyga: typing.Callable[[], T_Result],
        asia_kolkata: typing.Callable[[], T_Result],
        asia_krasnoyarsk: typing.Callable[[], T_Result],
        asia_kuala_lumpur: typing.Callable[[], T_Result],
        asia_kuching: typing.Callable[[], T_Result],
        asia_kuwait: typing.Callable[[], T_Result],
        asia_macao: typing.Callable[[], T_Result],
        asia_macau: typing.Callable[[], T_Result],
        asia_magadan: typing.Callable[[], T_Result],
        asia_makassar: typing.Callable[[], T_Result],
        asia_manila: typing.Callable[[], T_Result],
        asia_muscat: typing.Callable[[], T_Result],
        asia_nicosia: typing.Callable[[], T_Result],
        asia_novokuznetsk: typing.Callable[[], T_Result],
        asia_novosibirsk: typing.Callable[[], T_Result],
        asia_omsk: typing.Callable[[], T_Result],
        asia_oral: typing.Callable[[], T_Result],
        asia_phnom_penh: typing.Callable[[], T_Result],
        asia_pontianak: typing.Callable[[], T_Result],
        asia_pyongyang: typing.Callable[[], T_Result],
        asia_qatar: typing.Callable[[], T_Result],
        asia_qostanay: typing.Callable[[], T_Result],
        asia_qyzylorda: typing.Callable[[], T_Result],
        asia_rangoon: typing.Callable[[], T_Result],
        asia_riyadh: typing.Callable[[], T_Result],
        asia_saigon: typing.Callable[[], T_Result],
        asia_sakhalin: typing.Callable[[], T_Result],
        asia_samarkand: typing.Callable[[], T_Result],
        asia_seoul: typing.Callable[[], T_Result],
        asia_shanghai: typing.Callable[[], T_Result],
        asia_singapore: typing.Callable[[], T_Result],
        asia_srednekolymsk: typing.Callable[[], T_Result],
        asia_taipei: typing.Callable[[], T_Result],
        asia_tashkent: typing.Callable[[], T_Result],
        asia_tbilisi: typing.Callable[[], T_Result],
        asia_tehran: typing.Callable[[], T_Result],
        asia_tel_aviv: typing.Callable[[], T_Result],
        asia_thimbu: typing.Callable[[], T_Result],
        asia_thimphu: typing.Callable[[], T_Result],
        asia_tokyo: typing.Callable[[], T_Result],
        asia_tomsk: typing.Callable[[], T_Result],
        asia_ujung_pandang: typing.Callable[[], T_Result],
        asia_ulaanbaatar: typing.Callable[[], T_Result],
        asia_ulan_bator: typing.Callable[[], T_Result],
        asia_urumqi: typing.Callable[[], T_Result],
        asia_ust_nera: typing.Callable[[], T_Result],
        asia_vientiane: typing.Callable[[], T_Result],
        asia_vladivostok: typing.Callable[[], T_Result],
        asia_yakutsk: typing.Callable[[], T_Result],
        asia_yangon: typing.Callable[[], T_Result],
        asia_yekaterinburg: typing.Callable[[], T_Result],
        asia_yerevan: typing.Callable[[], T_Result],
        atlantic_azores: typing.Callable[[], T_Result],
        atlantic_bermuda: typing.Callable[[], T_Result],
        atlantic_canary: typing.Callable[[], T_Result],
        atlantic_cape_verde: typing.Callable[[], T_Result],
        atlantic_faeroe: typing.Callable[[], T_Result],
        atlantic_faroe: typing.Callable[[], T_Result],
        atlantic_jan_mayen: typing.Callable[[], T_Result],
        atlantic_madeira: typing.Callable[[], T_Result],
        atlantic_reykjavik: typing.Callable[[], T_Result],
        atlantic_south_georgia: typing.Callable[[], T_Result],
        atlantic_st_helena: typing.Callable[[], T_Result],
        atlantic_stanley: typing.Callable[[], T_Result],
        australia_act: typing.Callable[[], T_Result],
        australia_adelaide: typing.Callable[[], T_Result],
        australia_brisbane: typing.Callable[[], T_Result],
        australia_broken_hill: typing.Callable[[], T_Result],
        australia_canberra: typing.Callable[[], T_Result],
        australia_currie: typing.Callable[[], T_Result],
        australia_darwin: typing.Callable[[], T_Result],
        australia_eucla: typing.Callable[[], T_Result],
        australia_hobart: typing.Callable[[], T_Result],
        australia_lhi: typing.Callable[[], T_Result],
        australia_lindeman: typing.Callable[[], T_Result],
        australia_lord_howe: typing.Callable[[], T_Result],
        australia_melbourne: typing.Callable[[], T_Result],
        australia_nsw: typing.Callable[[], T_Result],
        australia_north: typing.Callable[[], T_Result],
        australia_perth: typing.Callable[[], T_Result],
        australia_queensland: typing.Callable[[], T_Result],
        australia_south: typing.Callable[[], T_Result],
        australia_sydney: typing.Callable[[], T_Result],
        australia_tasmania: typing.Callable[[], T_Result],
        australia_victoria: typing.Callable[[], T_Result],
        australia_west: typing.Callable[[], T_Result],
        australia_yancowinna: typing.Callable[[], T_Result],
        brazil_acre: typing.Callable[[], T_Result],
        brazil_de_noronha: typing.Callable[[], T_Result],
        brazil_east: typing.Callable[[], T_Result],
        brazil_west: typing.Callable[[], T_Result],
        cet: typing.Callable[[], T_Result],
        cst6cdt: typing.Callable[[], T_Result],
        canada_atlantic: typing.Callable[[], T_Result],
        canada_central: typing.Callable[[], T_Result],
        canada_eastern: typing.Callable[[], T_Result],
        canada_mountain: typing.Callable[[], T_Result],
        canada_newfoundland: typing.Callable[[], T_Result],
        canada_pacific: typing.Callable[[], T_Result],
        canada_saskatchewan: typing.Callable[[], T_Result],
        canada_yukon: typing.Callable[[], T_Result],
        chile_continental: typing.Callable[[], T_Result],
        chile_easter_island: typing.Callable[[], T_Result],
        cuba: typing.Callable[[], T_Result],
        eet: typing.Callable[[], T_Result],
        est: typing.Callable[[], T_Result],
        est5edt: typing.Callable[[], T_Result],
        egypt: typing.Callable[[], T_Result],
        eire: typing.Callable[[], T_Result],
        etc_gmt: typing.Callable[[], T_Result],
        etc_gmt0: typing.Callable[[], T_Result],
        etc_gmt1: typing.Callable[[], T_Result],
        etc_gmt10: typing.Callable[[], T_Result],
        etc_gmt11: typing.Callable[[], T_Result],
        etc_gmt12: typing.Callable[[], T_Result],
        etc_gmt2: typing.Callable[[], T_Result],
        etc_gmt3: typing.Callable[[], T_Result],
        etc_gmt4: typing.Callable[[], T_Result],
        etc_gmt5: typing.Callable[[], T_Result],
        etc_gmt6: typing.Callable[[], T_Result],
        etc_gmt7: typing.Callable[[], T_Result],
        etc_gmt8: typing.Callable[[], T_Result],
        etc_gmt9: typing.Callable[[], T_Result],
        etc_gmt13: typing.Callable[[], T_Result],
        etc_gmt14: typing.Callable[[], T_Result],
        etc_greenwich: typing.Callable[[], T_Result],
        etc_uct: typing.Callable[[], T_Result],
        etc_utc: typing.Callable[[], T_Result],
        etc_universal: typing.Callable[[], T_Result],
        etc_zulu: typing.Callable[[], T_Result],
        europe_amsterdam: typing.Callable[[], T_Result],
        europe_andorra: typing.Callable[[], T_Result],
        europe_astrakhan: typing.Callable[[], T_Result],
        europe_athens: typing.Callable[[], T_Result],
        europe_belfast: typing.Callable[[], T_Result],
        europe_belgrade: typing.Callable[[], T_Result],
        europe_berlin: typing.Callable[[], T_Result],
        europe_bratislava: typing.Callable[[], T_Result],
        europe_brussels: typing.Callable[[], T_Result],
        europe_bucharest: typing.Callable[[], T_Result],
        europe_budapest: typing.Callable[[], T_Result],
        europe_busingen: typing.Callable[[], T_Result],
        europe_chisinau: typing.Callable[[], T_Result],
        europe_copenhagen: typing.Callable[[], T_Result],
        europe_dublin: typing.Callable[[], T_Result],
        europe_gibraltar: typing.Callable[[], T_Result],
        europe_guernsey: typing.Callable[[], T_Result],
        europe_helsinki: typing.Callable[[], T_Result],
        europe_isle_of_man: typing.Callable[[], T_Result],
        europe_istanbul: typing.Callable[[], T_Result],
        europe_jersey: typing.Callable[[], T_Result],
        europe_kaliningrad: typing.Callable[[], T_Result],
        europe_kiev: typing.Callable[[], T_Result],
        europe_kirov: typing.Callable[[], T_Result],
        europe_lisbon: typing.Callable[[], T_Result],
        europe_ljubljana: typing.Callable[[], T_Result],
        europe_london: typing.Callable[[], T_Result],
        europe_luxembourg: typing.Callable[[], T_Result],
        europe_madrid: typing.Callable[[], T_Result],
        europe_malta: typing.Callable[[], T_Result],
        europe_mariehamn: typing.Callable[[], T_Result],
        europe_minsk: typing.Callable[[], T_Result],
        europe_monaco: typing.Callable[[], T_Result],
        europe_moscow: typing.Callable[[], T_Result],
        europe_nicosia: typing.Callable[[], T_Result],
        europe_oslo: typing.Callable[[], T_Result],
        europe_paris: typing.Callable[[], T_Result],
        europe_podgorica: typing.Callable[[], T_Result],
        europe_prague: typing.Callable[[], T_Result],
        europe_riga: typing.Callable[[], T_Result],
        europe_rome: typing.Callable[[], T_Result],
        europe_samara: typing.Callable[[], T_Result],
        europe_san_marino: typing.Callable[[], T_Result],
        europe_sarajevo: typing.Callable[[], T_Result],
        europe_saratov: typing.Callable[[], T_Result],
        europe_simferopol: typing.Callable[[], T_Result],
        europe_skopje: typing.Callable[[], T_Result],
        europe_sofia: typing.Callable[[], T_Result],
        europe_stockholm: typing.Callable[[], T_Result],
        europe_tallinn: typing.Callable[[], T_Result],
        europe_tirane: typing.Callable[[], T_Result],
        europe_tiraspol: typing.Callable[[], T_Result],
        europe_ulyanovsk: typing.Callable[[], T_Result],
        europe_uzhgorod: typing.Callable[[], T_Result],
        europe_vaduz: typing.Callable[[], T_Result],
        europe_vatican: typing.Callable[[], T_Result],
        europe_vienna: typing.Callable[[], T_Result],
        europe_vilnius: typing.Callable[[], T_Result],
        europe_volgograd: typing.Callable[[], T_Result],
        europe_warsaw: typing.Callable[[], T_Result],
        europe_zagreb: typing.Callable[[], T_Result],
        europe_zaporozhye: typing.Callable[[], T_Result],
        europe_zurich: typing.Callable[[], T_Result],
        gb: typing.Callable[[], T_Result],
        gb_eire: typing.Callable[[], T_Result],
        gmt: typing.Callable[[], T_Result],
        gmt0: typing.Callable[[], T_Result],
        greenwich: typing.Callable[[], T_Result],
        hst: typing.Callable[[], T_Result],
        hongkong: typing.Callable[[], T_Result],
        iceland: typing.Callable[[], T_Result],
        indian_antananarivo: typing.Callable[[], T_Result],
        indian_chagos: typing.Callable[[], T_Result],
        indian_christmas: typing.Callable[[], T_Result],
        indian_cocos: typing.Callable[[], T_Result],
        indian_comoro: typing.Callable[[], T_Result],
        indian_kerguelen: typing.Callable[[], T_Result],
        indian_mahe: typing.Callable[[], T_Result],
        indian_maldives: typing.Callable[[], T_Result],
        indian_mauritius: typing.Callable[[], T_Result],
        indian_mayotte: typing.Callable[[], T_Result],
        indian_reunion: typing.Callable[[], T_Result],
        iran: typing.Callable[[], T_Result],
        israel: typing.Callable[[], T_Result],
        jamaica: typing.Callable[[], T_Result],
        japan: typing.Callable[[], T_Result],
        kwajalein: typing.Callable[[], T_Result],
        libya: typing.Callable[[], T_Result],
        met: typing.Callable[[], T_Result],
        mst: typing.Callable[[], T_Result],
        mst7mdt: typing.Callable[[], T_Result],
        mexico_baja_norte: typing.Callable[[], T_Result],
        mexico_baja_sur: typing.Callable[[], T_Result],
        mexico_general: typing.Callable[[], T_Result],
        nz: typing.Callable[[], T_Result],
        nz_chat: typing.Callable[[], T_Result],
        navajo: typing.Callable[[], T_Result],
        prc: typing.Callable[[], T_Result],
        pst8pdt: typing.Callable[[], T_Result],
        pacific_apia: typing.Callable[[], T_Result],
        pacific_auckland: typing.Callable[[], T_Result],
        pacific_bougainville: typing.Callable[[], T_Result],
        pacific_chatham: typing.Callable[[], T_Result],
        pacific_chuuk: typing.Callable[[], T_Result],
        pacific_easter: typing.Callable[[], T_Result],
        pacific_efate: typing.Callable[[], T_Result],
        pacific_enderbury: typing.Callable[[], T_Result],
        pacific_fakaofo: typing.Callable[[], T_Result],
        pacific_fiji: typing.Callable[[], T_Result],
        pacific_funafuti: typing.Callable[[], T_Result],
        pacific_galapagos: typing.Callable[[], T_Result],
        pacific_gambier: typing.Callable[[], T_Result],
        pacific_guadalcanal: typing.Callable[[], T_Result],
        pacific_guam: typing.Callable[[], T_Result],
        pacific_honolulu: typing.Callable[[], T_Result],
        pacific_johnston: typing.Callable[[], T_Result],
        pacific_kiritimati: typing.Callable[[], T_Result],
        pacific_kosrae: typing.Callable[[], T_Result],
        pacific_kwajalein: typing.Callable[[], T_Result],
        pacific_majuro: typing.Callable[[], T_Result],
        pacific_marquesas: typing.Callable[[], T_Result],
        pacific_midway: typing.Callable[[], T_Result],
        pacific_nauru: typing.Callable[[], T_Result],
        pacific_niue: typing.Callable[[], T_Result],
        pacific_norfolk: typing.Callable[[], T_Result],
        pacific_noumea: typing.Callable[[], T_Result],
        pacific_pago_pago: typing.Callable[[], T_Result],
        pacific_palau: typing.Callable[[], T_Result],
        pacific_pitcairn: typing.Callable[[], T_Result],
        pacific_pohnpei: typing.Callable[[], T_Result],
        pacific_ponape: typing.Callable[[], T_Result],
        pacific_port_moresby: typing.Callable[[], T_Result],
        pacific_rarotonga: typing.Callable[[], T_Result],
        pacific_saipan: typing.Callable[[], T_Result],
        pacific_samoa: typing.Callable[[], T_Result],
        pacific_tahiti: typing.Callable[[], T_Result],
        pacific_tarawa: typing.Callable[[], T_Result],
        pacific_tongatapu: typing.Callable[[], T_Result],
        pacific_truk: typing.Callable[[], T_Result],
        pacific_wake: typing.Callable[[], T_Result],
        pacific_wallis: typing.Callable[[], T_Result],
        pacific_yap: typing.Callable[[], T_Result],
        poland: typing.Callable[[], T_Result],
        portugal: typing.Callable[[], T_Result],
        roc: typing.Callable[[], T_Result],
        rok: typing.Callable[[], T_Result],
        singapore: typing.Callable[[], T_Result],
        turkey: typing.Callable[[], T_Result],
        uct: typing.Callable[[], T_Result],
        us_alaska: typing.Callable[[], T_Result],
        us_aleutian: typing.Callable[[], T_Result],
        us_arizona: typing.Callable[[], T_Result],
        us_central: typing.Callable[[], T_Result],
        us_east_indiana: typing.Callable[[], T_Result],
        us_eastern: typing.Callable[[], T_Result],
        us_hawaii: typing.Callable[[], T_Result],
        us_indiana_starke: typing.Callable[[], T_Result],
        us_michigan: typing.Callable[[], T_Result],
        us_mountain: typing.Callable[[], T_Result],
        us_pacific: typing.Callable[[], T_Result],
        us_samoa: typing.Callable[[], T_Result],
        utc: typing.Callable[[], T_Result],
        universal: typing.Callable[[], T_Result],
        w_su: typing.Callable[[], T_Result],
        wet: typing.Callable[[], T_Result],
        zulu: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ScheduleRequestTimezone.AFRICA_ABIDJAN:
            return africa_abidjan()
        if self is ScheduleRequestTimezone.AFRICA_ACCRA:
            return africa_accra()
        if self is ScheduleRequestTimezone.AFRICA_ADDIS_ABABA:
            return africa_addis_ababa()
        if self is ScheduleRequestTimezone.AFRICA_ALGIERS:
            return africa_algiers()
        if self is ScheduleRequestTimezone.AFRICA_ASMARA:
            return africa_asmara()
        if self is ScheduleRequestTimezone.AFRICA_ASMERA:
            return africa_asmera()
        if self is ScheduleRequestTimezone.AFRICA_BAMAKO:
            return africa_bamako()
        if self is ScheduleRequestTimezone.AFRICA_BANGUI:
            return africa_bangui()
        if self is ScheduleRequestTimezone.AFRICA_BANJUL:
            return africa_banjul()
        if self is ScheduleRequestTimezone.AFRICA_BISSAU:
            return africa_bissau()
        if self is ScheduleRequestTimezone.AFRICA_BLANTYRE:
            return africa_blantyre()
        if self is ScheduleRequestTimezone.AFRICA_BRAZZAVILLE:
            return africa_brazzaville()
        if self is ScheduleRequestTimezone.AFRICA_BUJUMBURA:
            return africa_bujumbura()
        if self is ScheduleRequestTimezone.AFRICA_CAIRO:
            return africa_cairo()
        if self is ScheduleRequestTimezone.AFRICA_CASABLANCA:
            return africa_casablanca()
        if self is ScheduleRequestTimezone.AFRICA_CEUTA:
            return africa_ceuta()
        if self is ScheduleRequestTimezone.AFRICA_CONAKRY:
            return africa_conakry()
        if self is ScheduleRequestTimezone.AFRICA_DAKAR:
            return africa_dakar()
        if self is ScheduleRequestTimezone.AFRICA_DAR_ES_SALAAM:
            return africa_dar_es_salaam()
        if self is ScheduleRequestTimezone.AFRICA_DJIBOUTI:
            return africa_djibouti()
        if self is ScheduleRequestTimezone.AFRICA_DOUALA:
            return africa_douala()
        if self is ScheduleRequestTimezone.AFRICA_EL_AAIUN:
            return africa_el_aaiun()
        if self is ScheduleRequestTimezone.AFRICA_FREETOWN:
            return africa_freetown()
        if self is ScheduleRequestTimezone.AFRICA_GABORONE:
            return africa_gaborone()
        if self is ScheduleRequestTimezone.AFRICA_HARARE:
            return africa_harare()
        if self is ScheduleRequestTimezone.AFRICA_JOHANNESBURG:
            return africa_johannesburg()
        if self is ScheduleRequestTimezone.AFRICA_JUBA:
            return africa_juba()
        if self is ScheduleRequestTimezone.AFRICA_KAMPALA:
            return africa_kampala()
        if self is ScheduleRequestTimezone.AFRICA_KHARTOUM:
            return africa_khartoum()
        if self is ScheduleRequestTimezone.AFRICA_KIGALI:
            return africa_kigali()
        if self is ScheduleRequestTimezone.AFRICA_KINSHASA:
            return africa_kinshasa()
        if self is ScheduleRequestTimezone.AFRICA_LAGOS:
            return africa_lagos()
        if self is ScheduleRequestTimezone.AFRICA_LIBREVILLE:
            return africa_libreville()
        if self is ScheduleRequestTimezone.AFRICA_LOME:
            return africa_lome()
        if self is ScheduleRequestTimezone.AFRICA_LUANDA:
            return africa_luanda()
        if self is ScheduleRequestTimezone.AFRICA_LUBUMBASHI:
            return africa_lubumbashi()
        if self is ScheduleRequestTimezone.AFRICA_LUSAKA:
            return africa_lusaka()
        if self is ScheduleRequestTimezone.AFRICA_MALABO:
            return africa_malabo()
        if self is ScheduleRequestTimezone.AFRICA_MAPUTO:
            return africa_maputo()
        if self is ScheduleRequestTimezone.AFRICA_MASERU:
            return africa_maseru()
        if self is ScheduleRequestTimezone.AFRICA_MBABANE:
            return africa_mbabane()
        if self is ScheduleRequestTimezone.AFRICA_MOGADISHU:
            return africa_mogadishu()
        if self is ScheduleRequestTimezone.AFRICA_MONROVIA:
            return africa_monrovia()
        if self is ScheduleRequestTimezone.AFRICA_NAIROBI:
            return africa_nairobi()
        if self is ScheduleRequestTimezone.AFRICA_NDJAMENA:
            return africa_ndjamena()
        if self is ScheduleRequestTimezone.AFRICA_NIAMEY:
            return africa_niamey()
        if self is ScheduleRequestTimezone.AFRICA_NOUAKCHOTT:
            return africa_nouakchott()
        if self is ScheduleRequestTimezone.AFRICA_OUAGADOUGOU:
            return africa_ouagadougou()
        if self is ScheduleRequestTimezone.AFRICA_PORTO_NOVO:
            return africa_porto_novo()
        if self is ScheduleRequestTimezone.AFRICA_SAO_TOME:
            return africa_sao_tome()
        if self is ScheduleRequestTimezone.AFRICA_TIMBUKTU:
            return africa_timbuktu()
        if self is ScheduleRequestTimezone.AFRICA_TRIPOLI:
            return africa_tripoli()
        if self is ScheduleRequestTimezone.AFRICA_TUNIS:
            return africa_tunis()
        if self is ScheduleRequestTimezone.AFRICA_WINDHOEK:
            return africa_windhoek()
        if self is ScheduleRequestTimezone.AMERICA_ADAK:
            return america_adak()
        if self is ScheduleRequestTimezone.AMERICA_ANCHORAGE:
            return america_anchorage()
        if self is ScheduleRequestTimezone.AMERICA_ANGUILLA:
            return america_anguilla()
        if self is ScheduleRequestTimezone.AMERICA_ANTIGUA:
            return america_antigua()
        if self is ScheduleRequestTimezone.AMERICA_ARAGUAINA:
            return america_araguaina()
        if self is ScheduleRequestTimezone.AMERICA_ARGENTINA_BUENOS_AIRES:
            return america_argentina_buenos_aires()
        if self is ScheduleRequestTimezone.AMERICA_ARGENTINA_CATAMARCA:
            return america_argentina_catamarca()
        if self is ScheduleRequestTimezone.AMERICA_ARGENTINA_COMOD_RIVADAVIA:
            return america_argentina_comod_rivadavia()
        if self is ScheduleRequestTimezone.AMERICA_ARGENTINA_CORDOBA:
            return america_argentina_cordoba()
        if self is ScheduleRequestTimezone.AMERICA_ARGENTINA_JUJUY:
            return america_argentina_jujuy()
        if self is ScheduleRequestTimezone.AMERICA_ARGENTINA_LA_RIOJA:
            return america_argentina_la_rioja()
        if self is ScheduleRequestTimezone.AMERICA_ARGENTINA_MENDOZA:
            return america_argentina_mendoza()
        if self is ScheduleRequestTimezone.AMERICA_ARGENTINA_RIO_GALLEGOS:
            return america_argentina_rio_gallegos()
        if self is ScheduleRequestTimezone.AMERICA_ARGENTINA_SALTA:
            return america_argentina_salta()
        if self is ScheduleRequestTimezone.AMERICA_ARGENTINA_SAN_JUAN:
            return america_argentina_san_juan()
        if self is ScheduleRequestTimezone.AMERICA_ARGENTINA_SAN_LUIS:
            return america_argentina_san_luis()
        if self is ScheduleRequestTimezone.AMERICA_ARGENTINA_TUCUMAN:
            return america_argentina_tucuman()
        if self is ScheduleRequestTimezone.AMERICA_ARGENTINA_USHUAIA:
            return america_argentina_ushuaia()
        if self is ScheduleRequestTimezone.AMERICA_ARUBA:
            return america_aruba()
        if self is ScheduleRequestTimezone.AMERICA_ASUNCION:
            return america_asuncion()
        if self is ScheduleRequestTimezone.AMERICA_ATIKOKAN:
            return america_atikokan()
        if self is ScheduleRequestTimezone.AMERICA_ATKA:
            return america_atka()
        if self is ScheduleRequestTimezone.AMERICA_BAHIA:
            return america_bahia()
        if self is ScheduleRequestTimezone.AMERICA_BAHIA_BANDERAS:
            return america_bahia_banderas()
        if self is ScheduleRequestTimezone.AMERICA_BARBADOS:
            return america_barbados()
        if self is ScheduleRequestTimezone.AMERICA_BELEM:
            return america_belem()
        if self is ScheduleRequestTimezone.AMERICA_BELIZE:
            return america_belize()
        if self is ScheduleRequestTimezone.AMERICA_BLANC_SABLON:
            return america_blanc_sablon()
        if self is ScheduleRequestTimezone.AMERICA_BOA_VISTA:
            return america_boa_vista()
        if self is ScheduleRequestTimezone.AMERICA_BOGOTA:
            return america_bogota()
        if self is ScheduleRequestTimezone.AMERICA_BOISE:
            return america_boise()
        if self is ScheduleRequestTimezone.AMERICA_BUENOS_AIRES:
            return america_buenos_aires()
        if self is ScheduleRequestTimezone.AMERICA_CAMBRIDGE_BAY:
            return america_cambridge_bay()
        if self is ScheduleRequestTimezone.AMERICA_CAMPO_GRANDE:
            return america_campo_grande()
        if self is ScheduleRequestTimezone.AMERICA_CANCUN:
            return america_cancun()
        if self is ScheduleRequestTimezone.AMERICA_CARACAS:
            return america_caracas()
        if self is ScheduleRequestTimezone.AMERICA_CATAMARCA:
            return america_catamarca()
        if self is ScheduleRequestTimezone.AMERICA_CAYENNE:
            return america_cayenne()
        if self is ScheduleRequestTimezone.AMERICA_CAYMAN:
            return america_cayman()
        if self is ScheduleRequestTimezone.AMERICA_CHICAGO:
            return america_chicago()
        if self is ScheduleRequestTimezone.AMERICA_CHIHUAHUA:
            return america_chihuahua()
        if self is ScheduleRequestTimezone.AMERICA_CORAL_HARBOUR:
            return america_coral_harbour()
        if self is ScheduleRequestTimezone.AMERICA_CORDOBA:
            return america_cordoba()
        if self is ScheduleRequestTimezone.AMERICA_COSTA_RICA:
            return america_costa_rica()
        if self is ScheduleRequestTimezone.AMERICA_CRESTON:
            return america_creston()
        if self is ScheduleRequestTimezone.AMERICA_CUIABA:
            return america_cuiaba()
        if self is ScheduleRequestTimezone.AMERICA_CURACAO:
            return america_curacao()
        if self is ScheduleRequestTimezone.AMERICA_DANMARKSHAVN:
            return america_danmarkshavn()
        if self is ScheduleRequestTimezone.AMERICA_DAWSON:
            return america_dawson()
        if self is ScheduleRequestTimezone.AMERICA_DAWSON_CREEK:
            return america_dawson_creek()
        if self is ScheduleRequestTimezone.AMERICA_DENVER:
            return america_denver()
        if self is ScheduleRequestTimezone.AMERICA_DETROIT:
            return america_detroit()
        if self is ScheduleRequestTimezone.AMERICA_DOMINICA:
            return america_dominica()
        if self is ScheduleRequestTimezone.AMERICA_EDMONTON:
            return america_edmonton()
        if self is ScheduleRequestTimezone.AMERICA_EIRUNEPE:
            return america_eirunepe()
        if self is ScheduleRequestTimezone.AMERICA_EL_SALVADOR:
            return america_el_salvador()
        if self is ScheduleRequestTimezone.AMERICA_ENSENADA:
            return america_ensenada()
        if self is ScheduleRequestTimezone.AMERICA_FORT_NELSON:
            return america_fort_nelson()
        if self is ScheduleRequestTimezone.AMERICA_FORT_WAYNE:
            return america_fort_wayne()
        if self is ScheduleRequestTimezone.AMERICA_FORTALEZA:
            return america_fortaleza()
        if self is ScheduleRequestTimezone.AMERICA_GLACE_BAY:
            return america_glace_bay()
        if self is ScheduleRequestTimezone.AMERICA_GODTHAB:
            return america_godthab()
        if self is ScheduleRequestTimezone.AMERICA_GOOSE_BAY:
            return america_goose_bay()
        if self is ScheduleRequestTimezone.AMERICA_GRAND_TURK:
            return america_grand_turk()
        if self is ScheduleRequestTimezone.AMERICA_GRENADA:
            return america_grenada()
        if self is ScheduleRequestTimezone.AMERICA_GUADELOUPE:
            return america_guadeloupe()
        if self is ScheduleRequestTimezone.AMERICA_GUATEMALA:
            return america_guatemala()
        if self is ScheduleRequestTimezone.AMERICA_GUAYAQUIL:
            return america_guayaquil()
        if self is ScheduleRequestTimezone.AMERICA_GUYANA:
            return america_guyana()
        if self is ScheduleRequestTimezone.AMERICA_HALIFAX:
            return america_halifax()
        if self is ScheduleRequestTimezone.AMERICA_HAVANA:
            return america_havana()
        if self is ScheduleRequestTimezone.AMERICA_HERMOSILLO:
            return america_hermosillo()
        if self is ScheduleRequestTimezone.AMERICA_INDIANA_INDIANAPOLIS:
            return america_indiana_indianapolis()
        if self is ScheduleRequestTimezone.AMERICA_INDIANA_KNOX:
            return america_indiana_knox()
        if self is ScheduleRequestTimezone.AMERICA_INDIANA_MARENGO:
            return america_indiana_marengo()
        if self is ScheduleRequestTimezone.AMERICA_INDIANA_PETERSBURG:
            return america_indiana_petersburg()
        if self is ScheduleRequestTimezone.AMERICA_INDIANA_TELL_CITY:
            return america_indiana_tell_city()
        if self is ScheduleRequestTimezone.AMERICA_INDIANA_VEVAY:
            return america_indiana_vevay()
        if self is ScheduleRequestTimezone.AMERICA_INDIANA_VINCENNES:
            return america_indiana_vincennes()
        if self is ScheduleRequestTimezone.AMERICA_INDIANA_WINAMAC:
            return america_indiana_winamac()
        if self is ScheduleRequestTimezone.AMERICA_INDIANAPOLIS:
            return america_indianapolis()
        if self is ScheduleRequestTimezone.AMERICA_INUVIK:
            return america_inuvik()
        if self is ScheduleRequestTimezone.AMERICA_IQALUIT:
            return america_iqaluit()
        if self is ScheduleRequestTimezone.AMERICA_JAMAICA:
            return america_jamaica()
        if self is ScheduleRequestTimezone.AMERICA_JUJUY:
            return america_jujuy()
        if self is ScheduleRequestTimezone.AMERICA_JUNEAU:
            return america_juneau()
        if self is ScheduleRequestTimezone.AMERICA_KENTUCKY_LOUISVILLE:
            return america_kentucky_louisville()
        if self is ScheduleRequestTimezone.AMERICA_KENTUCKY_MONTICELLO:
            return america_kentucky_monticello()
        if self is ScheduleRequestTimezone.AMERICA_KNOX_IN:
            return america_knox_in()
        if self is ScheduleRequestTimezone.AMERICA_KRALENDIJK:
            return america_kralendijk()
        if self is ScheduleRequestTimezone.AMERICA_LA_PAZ:
            return america_la_paz()
        if self is ScheduleRequestTimezone.AMERICA_LIMA:
            return america_lima()
        if self is ScheduleRequestTimezone.AMERICA_LOS_ANGELES:
            return america_los_angeles()
        if self is ScheduleRequestTimezone.AMERICA_LOUISVILLE:
            return america_louisville()
        if self is ScheduleRequestTimezone.AMERICA_LOWER_PRINCES:
            return america_lower_princes()
        if self is ScheduleRequestTimezone.AMERICA_MACEIO:
            return america_maceio()
        if self is ScheduleRequestTimezone.AMERICA_MANAGUA:
            return america_managua()
        if self is ScheduleRequestTimezone.AMERICA_MANAUS:
            return america_manaus()
        if self is ScheduleRequestTimezone.AMERICA_MARIGOT:
            return america_marigot()
        if self is ScheduleRequestTimezone.AMERICA_MARTINIQUE:
            return america_martinique()
        if self is ScheduleRequestTimezone.AMERICA_MATAMOROS:
            return america_matamoros()
        if self is ScheduleRequestTimezone.AMERICA_MAZATLAN:
            return america_mazatlan()
        if self is ScheduleRequestTimezone.AMERICA_MENDOZA:
            return america_mendoza()
        if self is ScheduleRequestTimezone.AMERICA_MENOMINEE:
            return america_menominee()
        if self is ScheduleRequestTimezone.AMERICA_MERIDA:
            return america_merida()
        if self is ScheduleRequestTimezone.AMERICA_METLAKATLA:
            return america_metlakatla()
        if self is ScheduleRequestTimezone.AMERICA_MEXICO_CITY:
            return america_mexico_city()
        if self is ScheduleRequestTimezone.AMERICA_MIQUELON:
            return america_miquelon()
        if self is ScheduleRequestTimezone.AMERICA_MONCTON:
            return america_moncton()
        if self is ScheduleRequestTimezone.AMERICA_MONTERREY:
            return america_monterrey()
        if self is ScheduleRequestTimezone.AMERICA_MONTEVIDEO:
            return america_montevideo()
        if self is ScheduleRequestTimezone.AMERICA_MONTREAL:
            return america_montreal()
        if self is ScheduleRequestTimezone.AMERICA_MONTSERRAT:
            return america_montserrat()
        if self is ScheduleRequestTimezone.AMERICA_NASSAU:
            return america_nassau()
        if self is ScheduleRequestTimezone.AMERICA_NEW_YORK:
            return america_new_york()
        if self is ScheduleRequestTimezone.AMERICA_NIPIGON:
            return america_nipigon()
        if self is ScheduleRequestTimezone.AMERICA_NOME:
            return america_nome()
        if self is ScheduleRequestTimezone.AMERICA_NORONHA:
            return america_noronha()
        if self is ScheduleRequestTimezone.AMERICA_NORTH_DAKOTA_BEULAH:
            return america_north_dakota_beulah()
        if self is ScheduleRequestTimezone.AMERICA_NORTH_DAKOTA_CENTER:
            return america_north_dakota_center()
        if self is ScheduleRequestTimezone.AMERICA_NORTH_DAKOTA_NEW_SALEM:
            return america_north_dakota_new_salem()
        if self is ScheduleRequestTimezone.AMERICA_NUUK:
            return america_nuuk()
        if self is ScheduleRequestTimezone.AMERICA_OJINAGA:
            return america_ojinaga()
        if self is ScheduleRequestTimezone.AMERICA_PANAMA:
            return america_panama()
        if self is ScheduleRequestTimezone.AMERICA_PANGNIRTUNG:
            return america_pangnirtung()
        if self is ScheduleRequestTimezone.AMERICA_PARAMARIBO:
            return america_paramaribo()
        if self is ScheduleRequestTimezone.AMERICA_PHOENIX:
            return america_phoenix()
        if self is ScheduleRequestTimezone.AMERICA_PORT_AU_PRINCE:
            return america_port_au_prince()
        if self is ScheduleRequestTimezone.AMERICA_PORT_OF_SPAIN:
            return america_port_of_spain()
        if self is ScheduleRequestTimezone.AMERICA_PORTO_ACRE:
            return america_porto_acre()
        if self is ScheduleRequestTimezone.AMERICA_PORTO_VELHO:
            return america_porto_velho()
        if self is ScheduleRequestTimezone.AMERICA_PUERTO_RICO:
            return america_puerto_rico()
        if self is ScheduleRequestTimezone.AMERICA_PUNTA_ARENAS:
            return america_punta_arenas()
        if self is ScheduleRequestTimezone.AMERICA_RAINY_RIVER:
            return america_rainy_river()
        if self is ScheduleRequestTimezone.AMERICA_RANKIN_INLET:
            return america_rankin_inlet()
        if self is ScheduleRequestTimezone.AMERICA_RECIFE:
            return america_recife()
        if self is ScheduleRequestTimezone.AMERICA_REGINA:
            return america_regina()
        if self is ScheduleRequestTimezone.AMERICA_RESOLUTE:
            return america_resolute()
        if self is ScheduleRequestTimezone.AMERICA_RIO_BRANCO:
            return america_rio_branco()
        if self is ScheduleRequestTimezone.AMERICA_ROSARIO:
            return america_rosario()
        if self is ScheduleRequestTimezone.AMERICA_SANTA_ISABEL:
            return america_santa_isabel()
        if self is ScheduleRequestTimezone.AMERICA_SANTAREM:
            return america_santarem()
        if self is ScheduleRequestTimezone.AMERICA_SANTIAGO:
            return america_santiago()
        if self is ScheduleRequestTimezone.AMERICA_SANTO_DOMINGO:
            return america_santo_domingo()
        if self is ScheduleRequestTimezone.AMERICA_SAO_PAULO:
            return america_sao_paulo()
        if self is ScheduleRequestTimezone.AMERICA_SCORESBYSUND:
            return america_scoresbysund()
        if self is ScheduleRequestTimezone.AMERICA_SHIPROCK:
            return america_shiprock()
        if self is ScheduleRequestTimezone.AMERICA_SITKA:
            return america_sitka()
        if self is ScheduleRequestTimezone.AMERICA_ST_BARTHELEMY:
            return america_st_barthelemy()
        if self is ScheduleRequestTimezone.AMERICA_ST_JOHNS:
            return america_st_johns()
        if self is ScheduleRequestTimezone.AMERICA_ST_KITTS:
            return america_st_kitts()
        if self is ScheduleRequestTimezone.AMERICA_ST_LUCIA:
            return america_st_lucia()
        if self is ScheduleRequestTimezone.AMERICA_ST_THOMAS:
            return america_st_thomas()
        if self is ScheduleRequestTimezone.AMERICA_ST_VINCENT:
            return america_st_vincent()
        if self is ScheduleRequestTimezone.AMERICA_SWIFT_CURRENT:
            return america_swift_current()
        if self is ScheduleRequestTimezone.AMERICA_TEGUCIGALPA:
            return america_tegucigalpa()
        if self is ScheduleRequestTimezone.AMERICA_THULE:
            return america_thule()
        if self is ScheduleRequestTimezone.AMERICA_THUNDER_BAY:
            return america_thunder_bay()
        if self is ScheduleRequestTimezone.AMERICA_TIJUANA:
            return america_tijuana()
        if self is ScheduleRequestTimezone.AMERICA_TORONTO:
            return america_toronto()
        if self is ScheduleRequestTimezone.AMERICA_TORTOLA:
            return america_tortola()
        if self is ScheduleRequestTimezone.AMERICA_VANCOUVER:
            return america_vancouver()
        if self is ScheduleRequestTimezone.AMERICA_VIRGIN:
            return america_virgin()
        if self is ScheduleRequestTimezone.AMERICA_WHITEHORSE:
            return america_whitehorse()
        if self is ScheduleRequestTimezone.AMERICA_WINNIPEG:
            return america_winnipeg()
        if self is ScheduleRequestTimezone.AMERICA_YAKUTAT:
            return america_yakutat()
        if self is ScheduleRequestTimezone.AMERICA_YELLOWKNIFE:
            return america_yellowknife()
        if self is ScheduleRequestTimezone.ANTARCTICA_CASEY:
            return antarctica_casey()
        if self is ScheduleRequestTimezone.ANTARCTICA_DAVIS:
            return antarctica_davis()
        if self is ScheduleRequestTimezone.ANTARCTICA_DUMONT_D_URVILLE:
            return antarctica_dumont_d_urville()
        if self is ScheduleRequestTimezone.ANTARCTICA_MACQUARIE:
            return antarctica_macquarie()
        if self is ScheduleRequestTimezone.ANTARCTICA_MAWSON:
            return antarctica_mawson()
        if self is ScheduleRequestTimezone.ANTARCTICA_MC_MURDO:
            return antarctica_mc_murdo()
        if self is ScheduleRequestTimezone.ANTARCTICA_PALMER:
            return antarctica_palmer()
        if self is ScheduleRequestTimezone.ANTARCTICA_ROTHERA:
            return antarctica_rothera()
        if self is ScheduleRequestTimezone.ANTARCTICA_SOUTH_POLE:
            return antarctica_south_pole()
        if self is ScheduleRequestTimezone.ANTARCTICA_SYOWA:
            return antarctica_syowa()
        if self is ScheduleRequestTimezone.ANTARCTICA_TROLL:
            return antarctica_troll()
        if self is ScheduleRequestTimezone.ANTARCTICA_VOSTOK:
            return antarctica_vostok()
        if self is ScheduleRequestTimezone.ARCTIC_LONGYEARBYEN:
            return arctic_longyearbyen()
        if self is ScheduleRequestTimezone.ASIA_ADEN:
            return asia_aden()
        if self is ScheduleRequestTimezone.ASIA_ALMATY:
            return asia_almaty()
        if self is ScheduleRequestTimezone.ASIA_AMMAN:
            return asia_amman()
        if self is ScheduleRequestTimezone.ASIA_ANADYR:
            return asia_anadyr()
        if self is ScheduleRequestTimezone.ASIA_AQTAU:
            return asia_aqtau()
        if self is ScheduleRequestTimezone.ASIA_AQTOBE:
            return asia_aqtobe()
        if self is ScheduleRequestTimezone.ASIA_ASHGABAT:
            return asia_ashgabat()
        if self is ScheduleRequestTimezone.ASIA_ASHKHABAD:
            return asia_ashkhabad()
        if self is ScheduleRequestTimezone.ASIA_ATYRAU:
            return asia_atyrau()
        if self is ScheduleRequestTimezone.ASIA_BAGHDAD:
            return asia_baghdad()
        if self is ScheduleRequestTimezone.ASIA_BAHRAIN:
            return asia_bahrain()
        if self is ScheduleRequestTimezone.ASIA_BAKU:
            return asia_baku()
        if self is ScheduleRequestTimezone.ASIA_BANGKOK:
            return asia_bangkok()
        if self is ScheduleRequestTimezone.ASIA_BARNAUL:
            return asia_barnaul()
        if self is ScheduleRequestTimezone.ASIA_BEIRUT:
            return asia_beirut()
        if self is ScheduleRequestTimezone.ASIA_BISHKEK:
            return asia_bishkek()
        if self is ScheduleRequestTimezone.ASIA_BRUNEI:
            return asia_brunei()
        if self is ScheduleRequestTimezone.ASIA_CALCUTTA:
            return asia_calcutta()
        if self is ScheduleRequestTimezone.ASIA_CHITA:
            return asia_chita()
        if self is ScheduleRequestTimezone.ASIA_CHOIBALSAN:
            return asia_choibalsan()
        if self is ScheduleRequestTimezone.ASIA_CHONGQING:
            return asia_chongqing()
        if self is ScheduleRequestTimezone.ASIA_CHUNGKING:
            return asia_chungking()
        if self is ScheduleRequestTimezone.ASIA_COLOMBO:
            return asia_colombo()
        if self is ScheduleRequestTimezone.ASIA_DACCA:
            return asia_dacca()
        if self is ScheduleRequestTimezone.ASIA_DAMASCUS:
            return asia_damascus()
        if self is ScheduleRequestTimezone.ASIA_DHAKA:
            return asia_dhaka()
        if self is ScheduleRequestTimezone.ASIA_DILI:
            return asia_dili()
        if self is ScheduleRequestTimezone.ASIA_DUBAI:
            return asia_dubai()
        if self is ScheduleRequestTimezone.ASIA_DUSHANBE:
            return asia_dushanbe()
        if self is ScheduleRequestTimezone.ASIA_FAMAGUSTA:
            return asia_famagusta()
        if self is ScheduleRequestTimezone.ASIA_GAZA:
            return asia_gaza()
        if self is ScheduleRequestTimezone.ASIA_HARBIN:
            return asia_harbin()
        if self is ScheduleRequestTimezone.ASIA_HEBRON:
            return asia_hebron()
        if self is ScheduleRequestTimezone.ASIA_HO_CHI_MINH:
            return asia_ho_chi_minh()
        if self is ScheduleRequestTimezone.ASIA_HONG_KONG:
            return asia_hong_kong()
        if self is ScheduleRequestTimezone.ASIA_HOVD:
            return asia_hovd()
        if self is ScheduleRequestTimezone.ASIA_IRKUTSK:
            return asia_irkutsk()
        if self is ScheduleRequestTimezone.ASIA_ISTANBUL:
            return asia_istanbul()
        if self is ScheduleRequestTimezone.ASIA_JAKARTA:
            return asia_jakarta()
        if self is ScheduleRequestTimezone.ASIA_JAYAPURA:
            return asia_jayapura()
        if self is ScheduleRequestTimezone.ASIA_JERUSALEM:
            return asia_jerusalem()
        if self is ScheduleRequestTimezone.ASIA_KABUL:
            return asia_kabul()
        if self is ScheduleRequestTimezone.ASIA_KAMCHATKA:
            return asia_kamchatka()
        if self is ScheduleRequestTimezone.ASIA_KARACHI:
            return asia_karachi()
        if self is ScheduleRequestTimezone.ASIA_KASHGAR:
            return asia_kashgar()
        if self is ScheduleRequestTimezone.ASIA_KATHMANDU:
            return asia_kathmandu()
        if self is ScheduleRequestTimezone.ASIA_KATMANDU:
            return asia_katmandu()
        if self is ScheduleRequestTimezone.ASIA_KHANDYGA:
            return asia_khandyga()
        if self is ScheduleRequestTimezone.ASIA_KOLKATA:
            return asia_kolkata()
        if self is ScheduleRequestTimezone.ASIA_KRASNOYARSK:
            return asia_krasnoyarsk()
        if self is ScheduleRequestTimezone.ASIA_KUALA_LUMPUR:
            return asia_kuala_lumpur()
        if self is ScheduleRequestTimezone.ASIA_KUCHING:
            return asia_kuching()
        if self is ScheduleRequestTimezone.ASIA_KUWAIT:
            return asia_kuwait()
        if self is ScheduleRequestTimezone.ASIA_MACAO:
            return asia_macao()
        if self is ScheduleRequestTimezone.ASIA_MACAU:
            return asia_macau()
        if self is ScheduleRequestTimezone.ASIA_MAGADAN:
            return asia_magadan()
        if self is ScheduleRequestTimezone.ASIA_MAKASSAR:
            return asia_makassar()
        if self is ScheduleRequestTimezone.ASIA_MANILA:
            return asia_manila()
        if self is ScheduleRequestTimezone.ASIA_MUSCAT:
            return asia_muscat()
        if self is ScheduleRequestTimezone.ASIA_NICOSIA:
            return asia_nicosia()
        if self is ScheduleRequestTimezone.ASIA_NOVOKUZNETSK:
            return asia_novokuznetsk()
        if self is ScheduleRequestTimezone.ASIA_NOVOSIBIRSK:
            return asia_novosibirsk()
        if self is ScheduleRequestTimezone.ASIA_OMSK:
            return asia_omsk()
        if self is ScheduleRequestTimezone.ASIA_ORAL:
            return asia_oral()
        if self is ScheduleRequestTimezone.ASIA_PHNOM_PENH:
            return asia_phnom_penh()
        if self is ScheduleRequestTimezone.ASIA_PONTIANAK:
            return asia_pontianak()
        if self is ScheduleRequestTimezone.ASIA_PYONGYANG:
            return asia_pyongyang()
        if self is ScheduleRequestTimezone.ASIA_QATAR:
            return asia_qatar()
        if self is ScheduleRequestTimezone.ASIA_QOSTANAY:
            return asia_qostanay()
        if self is ScheduleRequestTimezone.ASIA_QYZYLORDA:
            return asia_qyzylorda()
        if self is ScheduleRequestTimezone.ASIA_RANGOON:
            return asia_rangoon()
        if self is ScheduleRequestTimezone.ASIA_RIYADH:
            return asia_riyadh()
        if self is ScheduleRequestTimezone.ASIA_SAIGON:
            return asia_saigon()
        if self is ScheduleRequestTimezone.ASIA_SAKHALIN:
            return asia_sakhalin()
        if self is ScheduleRequestTimezone.ASIA_SAMARKAND:
            return asia_samarkand()
        if self is ScheduleRequestTimezone.ASIA_SEOUL:
            return asia_seoul()
        if self is ScheduleRequestTimezone.ASIA_SHANGHAI:
            return asia_shanghai()
        if self is ScheduleRequestTimezone.ASIA_SINGAPORE:
            return asia_singapore()
        if self is ScheduleRequestTimezone.ASIA_SREDNEKOLYMSK:
            return asia_srednekolymsk()
        if self is ScheduleRequestTimezone.ASIA_TAIPEI:
            return asia_taipei()
        if self is ScheduleRequestTimezone.ASIA_TASHKENT:
            return asia_tashkent()
        if self is ScheduleRequestTimezone.ASIA_TBILISI:
            return asia_tbilisi()
        if self is ScheduleRequestTimezone.ASIA_TEHRAN:
            return asia_tehran()
        if self is ScheduleRequestTimezone.ASIA_TEL_AVIV:
            return asia_tel_aviv()
        if self is ScheduleRequestTimezone.ASIA_THIMBU:
            return asia_thimbu()
        if self is ScheduleRequestTimezone.ASIA_THIMPHU:
            return asia_thimphu()
        if self is ScheduleRequestTimezone.ASIA_TOKYO:
            return asia_tokyo()
        if self is ScheduleRequestTimezone.ASIA_TOMSK:
            return asia_tomsk()
        if self is ScheduleRequestTimezone.ASIA_UJUNG_PANDANG:
            return asia_ujung_pandang()
        if self is ScheduleRequestTimezone.ASIA_ULAANBAATAR:
            return asia_ulaanbaatar()
        if self is ScheduleRequestTimezone.ASIA_ULAN_BATOR:
            return asia_ulan_bator()
        if self is ScheduleRequestTimezone.ASIA_URUMQI:
            return asia_urumqi()
        if self is ScheduleRequestTimezone.ASIA_UST_NERA:
            return asia_ust_nera()
        if self is ScheduleRequestTimezone.ASIA_VIENTIANE:
            return asia_vientiane()
        if self is ScheduleRequestTimezone.ASIA_VLADIVOSTOK:
            return asia_vladivostok()
        if self is ScheduleRequestTimezone.ASIA_YAKUTSK:
            return asia_yakutsk()
        if self is ScheduleRequestTimezone.ASIA_YANGON:
            return asia_yangon()
        if self is ScheduleRequestTimezone.ASIA_YEKATERINBURG:
            return asia_yekaterinburg()
        if self is ScheduleRequestTimezone.ASIA_YEREVAN:
            return asia_yerevan()
        if self is ScheduleRequestTimezone.ATLANTIC_AZORES:
            return atlantic_azores()
        if self is ScheduleRequestTimezone.ATLANTIC_BERMUDA:
            return atlantic_bermuda()
        if self is ScheduleRequestTimezone.ATLANTIC_CANARY:
            return atlantic_canary()
        if self is ScheduleRequestTimezone.ATLANTIC_CAPE_VERDE:
            return atlantic_cape_verde()
        if self is ScheduleRequestTimezone.ATLANTIC_FAEROE:
            return atlantic_faeroe()
        if self is ScheduleRequestTimezone.ATLANTIC_FAROE:
            return atlantic_faroe()
        if self is ScheduleRequestTimezone.ATLANTIC_JAN_MAYEN:
            return atlantic_jan_mayen()
        if self is ScheduleRequestTimezone.ATLANTIC_MADEIRA:
            return atlantic_madeira()
        if self is ScheduleRequestTimezone.ATLANTIC_REYKJAVIK:
            return atlantic_reykjavik()
        if self is ScheduleRequestTimezone.ATLANTIC_SOUTH_GEORGIA:
            return atlantic_south_georgia()
        if self is ScheduleRequestTimezone.ATLANTIC_ST_HELENA:
            return atlantic_st_helena()
        if self is ScheduleRequestTimezone.ATLANTIC_STANLEY:
            return atlantic_stanley()
        if self is ScheduleRequestTimezone.AUSTRALIA_ACT:
            return australia_act()
        if self is ScheduleRequestTimezone.AUSTRALIA_ADELAIDE:
            return australia_adelaide()
        if self is ScheduleRequestTimezone.AUSTRALIA_BRISBANE:
            return australia_brisbane()
        if self is ScheduleRequestTimezone.AUSTRALIA_BROKEN_HILL:
            return australia_broken_hill()
        if self is ScheduleRequestTimezone.AUSTRALIA_CANBERRA:
            return australia_canberra()
        if self is ScheduleRequestTimezone.AUSTRALIA_CURRIE:
            return australia_currie()
        if self is ScheduleRequestTimezone.AUSTRALIA_DARWIN:
            return australia_darwin()
        if self is ScheduleRequestTimezone.AUSTRALIA_EUCLA:
            return australia_eucla()
        if self is ScheduleRequestTimezone.AUSTRALIA_HOBART:
            return australia_hobart()
        if self is ScheduleRequestTimezone.AUSTRALIA_LHI:
            return australia_lhi()
        if self is ScheduleRequestTimezone.AUSTRALIA_LINDEMAN:
            return australia_lindeman()
        if self is ScheduleRequestTimezone.AUSTRALIA_LORD_HOWE:
            return australia_lord_howe()
        if self is ScheduleRequestTimezone.AUSTRALIA_MELBOURNE:
            return australia_melbourne()
        if self is ScheduleRequestTimezone.AUSTRALIA_NSW:
            return australia_nsw()
        if self is ScheduleRequestTimezone.AUSTRALIA_NORTH:
            return australia_north()
        if self is ScheduleRequestTimezone.AUSTRALIA_PERTH:
            return australia_perth()
        if self is ScheduleRequestTimezone.AUSTRALIA_QUEENSLAND:
            return australia_queensland()
        if self is ScheduleRequestTimezone.AUSTRALIA_SOUTH:
            return australia_south()
        if self is ScheduleRequestTimezone.AUSTRALIA_SYDNEY:
            return australia_sydney()
        if self is ScheduleRequestTimezone.AUSTRALIA_TASMANIA:
            return australia_tasmania()
        if self is ScheduleRequestTimezone.AUSTRALIA_VICTORIA:
            return australia_victoria()
        if self is ScheduleRequestTimezone.AUSTRALIA_WEST:
            return australia_west()
        if self is ScheduleRequestTimezone.AUSTRALIA_YANCOWINNA:
            return australia_yancowinna()
        if self is ScheduleRequestTimezone.BRAZIL_ACRE:
            return brazil_acre()
        if self is ScheduleRequestTimezone.BRAZIL_DE_NORONHA:
            return brazil_de_noronha()
        if self is ScheduleRequestTimezone.BRAZIL_EAST:
            return brazil_east()
        if self is ScheduleRequestTimezone.BRAZIL_WEST:
            return brazil_west()
        if self is ScheduleRequestTimezone.CET:
            return cet()
        if self is ScheduleRequestTimezone.CST6CDT:
            return cst6cdt()
        if self is ScheduleRequestTimezone.CANADA_ATLANTIC:
            return canada_atlantic()
        if self is ScheduleRequestTimezone.CANADA_CENTRAL:
            return canada_central()
        if self is ScheduleRequestTimezone.CANADA_EASTERN:
            return canada_eastern()
        if self is ScheduleRequestTimezone.CANADA_MOUNTAIN:
            return canada_mountain()
        if self is ScheduleRequestTimezone.CANADA_NEWFOUNDLAND:
            return canada_newfoundland()
        if self is ScheduleRequestTimezone.CANADA_PACIFIC:
            return canada_pacific()
        if self is ScheduleRequestTimezone.CANADA_SASKATCHEWAN:
            return canada_saskatchewan()
        if self is ScheduleRequestTimezone.CANADA_YUKON:
            return canada_yukon()
        if self is ScheduleRequestTimezone.CHILE_CONTINENTAL:
            return chile_continental()
        if self is ScheduleRequestTimezone.CHILE_EASTER_ISLAND:
            return chile_easter_island()
        if self is ScheduleRequestTimezone.CUBA:
            return cuba()
        if self is ScheduleRequestTimezone.EET:
            return eet()
        if self is ScheduleRequestTimezone.EST:
            return est()
        if self is ScheduleRequestTimezone.EST5EDT:
            return est5edt()
        if self is ScheduleRequestTimezone.EGYPT:
            return egypt()
        if self is ScheduleRequestTimezone.EIRE:
            return eire()
        if self is ScheduleRequestTimezone.ETC_GMT:
            return etc_gmt()
        if self is ScheduleRequestTimezone.ETC_GMT0:
            return etc_gmt0()
        if self is ScheduleRequestTimezone.ETC_GMT1:
            return etc_gmt1()
        if self is ScheduleRequestTimezone.ETC_GMT10:
            return etc_gmt10()
        if self is ScheduleRequestTimezone.ETC_GMT11:
            return etc_gmt11()
        if self is ScheduleRequestTimezone.ETC_GMT12:
            return etc_gmt12()
        if self is ScheduleRequestTimezone.ETC_GMT2:
            return etc_gmt2()
        if self is ScheduleRequestTimezone.ETC_GMT3:
            return etc_gmt3()
        if self is ScheduleRequestTimezone.ETC_GMT4:
            return etc_gmt4()
        if self is ScheduleRequestTimezone.ETC_GMT5:
            return etc_gmt5()
        if self is ScheduleRequestTimezone.ETC_GMT6:
            return etc_gmt6()
        if self is ScheduleRequestTimezone.ETC_GMT7:
            return etc_gmt7()
        if self is ScheduleRequestTimezone.ETC_GMT8:
            return etc_gmt8()
        if self is ScheduleRequestTimezone.ETC_GMT9:
            return etc_gmt9()
        if self is ScheduleRequestTimezone.ETC_GMT13:
            return etc_gmt13()
        if self is ScheduleRequestTimezone.ETC_GMT14:
            return etc_gmt14()
        if self is ScheduleRequestTimezone.ETC_GREENWICH:
            return etc_greenwich()
        if self is ScheduleRequestTimezone.ETC_UCT:
            return etc_uct()
        if self is ScheduleRequestTimezone.ETC_UTC:
            return etc_utc()
        if self is ScheduleRequestTimezone.ETC_UNIVERSAL:
            return etc_universal()
        if self is ScheduleRequestTimezone.ETC_ZULU:
            return etc_zulu()
        if self is ScheduleRequestTimezone.EUROPE_AMSTERDAM:
            return europe_amsterdam()
        if self is ScheduleRequestTimezone.EUROPE_ANDORRA:
            return europe_andorra()
        if self is ScheduleRequestTimezone.EUROPE_ASTRAKHAN:
            return europe_astrakhan()
        if self is ScheduleRequestTimezone.EUROPE_ATHENS:
            return europe_athens()
        if self is ScheduleRequestTimezone.EUROPE_BELFAST:
            return europe_belfast()
        if self is ScheduleRequestTimezone.EUROPE_BELGRADE:
            return europe_belgrade()
        if self is ScheduleRequestTimezone.EUROPE_BERLIN:
            return europe_berlin()
        if self is ScheduleRequestTimezone.EUROPE_BRATISLAVA:
            return europe_bratislava()
        if self is ScheduleRequestTimezone.EUROPE_BRUSSELS:
            return europe_brussels()
        if self is ScheduleRequestTimezone.EUROPE_BUCHAREST:
            return europe_bucharest()
        if self is ScheduleRequestTimezone.EUROPE_BUDAPEST:
            return europe_budapest()
        if self is ScheduleRequestTimezone.EUROPE_BUSINGEN:
            return europe_busingen()
        if self is ScheduleRequestTimezone.EUROPE_CHISINAU:
            return europe_chisinau()
        if self is ScheduleRequestTimezone.EUROPE_COPENHAGEN:
            return europe_copenhagen()
        if self is ScheduleRequestTimezone.EUROPE_DUBLIN:
            return europe_dublin()
        if self is ScheduleRequestTimezone.EUROPE_GIBRALTAR:
            return europe_gibraltar()
        if self is ScheduleRequestTimezone.EUROPE_GUERNSEY:
            return europe_guernsey()
        if self is ScheduleRequestTimezone.EUROPE_HELSINKI:
            return europe_helsinki()
        if self is ScheduleRequestTimezone.EUROPE_ISLE_OF_MAN:
            return europe_isle_of_man()
        if self is ScheduleRequestTimezone.EUROPE_ISTANBUL:
            return europe_istanbul()
        if self is ScheduleRequestTimezone.EUROPE_JERSEY:
            return europe_jersey()
        if self is ScheduleRequestTimezone.EUROPE_KALININGRAD:
            return europe_kaliningrad()
        if self is ScheduleRequestTimezone.EUROPE_KIEV:
            return europe_kiev()
        if self is ScheduleRequestTimezone.EUROPE_KIROV:
            return europe_kirov()
        if self is ScheduleRequestTimezone.EUROPE_LISBON:
            return europe_lisbon()
        if self is ScheduleRequestTimezone.EUROPE_LJUBLJANA:
            return europe_ljubljana()
        if self is ScheduleRequestTimezone.EUROPE_LONDON:
            return europe_london()
        if self is ScheduleRequestTimezone.EUROPE_LUXEMBOURG:
            return europe_luxembourg()
        if self is ScheduleRequestTimezone.EUROPE_MADRID:
            return europe_madrid()
        if self is ScheduleRequestTimezone.EUROPE_MALTA:
            return europe_malta()
        if self is ScheduleRequestTimezone.EUROPE_MARIEHAMN:
            return europe_mariehamn()
        if self is ScheduleRequestTimezone.EUROPE_MINSK:
            return europe_minsk()
        if self is ScheduleRequestTimezone.EUROPE_MONACO:
            return europe_monaco()
        if self is ScheduleRequestTimezone.EUROPE_MOSCOW:
            return europe_moscow()
        if self is ScheduleRequestTimezone.EUROPE_NICOSIA:
            return europe_nicosia()
        if self is ScheduleRequestTimezone.EUROPE_OSLO:
            return europe_oslo()
        if self is ScheduleRequestTimezone.EUROPE_PARIS:
            return europe_paris()
        if self is ScheduleRequestTimezone.EUROPE_PODGORICA:
            return europe_podgorica()
        if self is ScheduleRequestTimezone.EUROPE_PRAGUE:
            return europe_prague()
        if self is ScheduleRequestTimezone.EUROPE_RIGA:
            return europe_riga()
        if self is ScheduleRequestTimezone.EUROPE_ROME:
            return europe_rome()
        if self is ScheduleRequestTimezone.EUROPE_SAMARA:
            return europe_samara()
        if self is ScheduleRequestTimezone.EUROPE_SAN_MARINO:
            return europe_san_marino()
        if self is ScheduleRequestTimezone.EUROPE_SARAJEVO:
            return europe_sarajevo()
        if self is ScheduleRequestTimezone.EUROPE_SARATOV:
            return europe_saratov()
        if self is ScheduleRequestTimezone.EUROPE_SIMFEROPOL:
            return europe_simferopol()
        if self is ScheduleRequestTimezone.EUROPE_SKOPJE:
            return europe_skopje()
        if self is ScheduleRequestTimezone.EUROPE_SOFIA:
            return europe_sofia()
        if self is ScheduleRequestTimezone.EUROPE_STOCKHOLM:
            return europe_stockholm()
        if self is ScheduleRequestTimezone.EUROPE_TALLINN:
            return europe_tallinn()
        if self is ScheduleRequestTimezone.EUROPE_TIRANE:
            return europe_tirane()
        if self is ScheduleRequestTimezone.EUROPE_TIRASPOL:
            return europe_tiraspol()
        if self is ScheduleRequestTimezone.EUROPE_ULYANOVSK:
            return europe_ulyanovsk()
        if self is ScheduleRequestTimezone.EUROPE_UZHGOROD:
            return europe_uzhgorod()
        if self is ScheduleRequestTimezone.EUROPE_VADUZ:
            return europe_vaduz()
        if self is ScheduleRequestTimezone.EUROPE_VATICAN:
            return europe_vatican()
        if self is ScheduleRequestTimezone.EUROPE_VIENNA:
            return europe_vienna()
        if self is ScheduleRequestTimezone.EUROPE_VILNIUS:
            return europe_vilnius()
        if self is ScheduleRequestTimezone.EUROPE_VOLGOGRAD:
            return europe_volgograd()
        if self is ScheduleRequestTimezone.EUROPE_WARSAW:
            return europe_warsaw()
        if self is ScheduleRequestTimezone.EUROPE_ZAGREB:
            return europe_zagreb()
        if self is ScheduleRequestTimezone.EUROPE_ZAPOROZHYE:
            return europe_zaporozhye()
        if self is ScheduleRequestTimezone.EUROPE_ZURICH:
            return europe_zurich()
        if self is ScheduleRequestTimezone.GB:
            return gb()
        if self is ScheduleRequestTimezone.GB_EIRE:
            return gb_eire()
        if self is ScheduleRequestTimezone.GMT:
            return gmt()
        if self is ScheduleRequestTimezone.GMT0:
            return gmt0()
        if self is ScheduleRequestTimezone.GREENWICH:
            return greenwich()
        if self is ScheduleRequestTimezone.HST:
            return hst()
        if self is ScheduleRequestTimezone.HONGKONG:
            return hongkong()
        if self is ScheduleRequestTimezone.ICELAND:
            return iceland()
        if self is ScheduleRequestTimezone.INDIAN_ANTANANARIVO:
            return indian_antananarivo()
        if self is ScheduleRequestTimezone.INDIAN_CHAGOS:
            return indian_chagos()
        if self is ScheduleRequestTimezone.INDIAN_CHRISTMAS:
            return indian_christmas()
        if self is ScheduleRequestTimezone.INDIAN_COCOS:
            return indian_cocos()
        if self is ScheduleRequestTimezone.INDIAN_COMORO:
            return indian_comoro()
        if self is ScheduleRequestTimezone.INDIAN_KERGUELEN:
            return indian_kerguelen()
        if self is ScheduleRequestTimezone.INDIAN_MAHE:
            return indian_mahe()
        if self is ScheduleRequestTimezone.INDIAN_MALDIVES:
            return indian_maldives()
        if self is ScheduleRequestTimezone.INDIAN_MAURITIUS:
            return indian_mauritius()
        if self is ScheduleRequestTimezone.INDIAN_MAYOTTE:
            return indian_mayotte()
        if self is ScheduleRequestTimezone.INDIAN_REUNION:
            return indian_reunion()
        if self is ScheduleRequestTimezone.IRAN:
            return iran()
        if self is ScheduleRequestTimezone.ISRAEL:
            return israel()
        if self is ScheduleRequestTimezone.JAMAICA:
            return jamaica()
        if self is ScheduleRequestTimezone.JAPAN:
            return japan()
        if self is ScheduleRequestTimezone.KWAJALEIN:
            return kwajalein()
        if self is ScheduleRequestTimezone.LIBYA:
            return libya()
        if self is ScheduleRequestTimezone.MET:
            return met()
        if self is ScheduleRequestTimezone.MST:
            return mst()
        if self is ScheduleRequestTimezone.MST7MDT:
            return mst7mdt()
        if self is ScheduleRequestTimezone.MEXICO_BAJA_NORTE:
            return mexico_baja_norte()
        if self is ScheduleRequestTimezone.MEXICO_BAJA_SUR:
            return mexico_baja_sur()
        if self is ScheduleRequestTimezone.MEXICO_GENERAL:
            return mexico_general()
        if self is ScheduleRequestTimezone.NZ:
            return nz()
        if self is ScheduleRequestTimezone.NZ_CHAT:
            return nz_chat()
        if self is ScheduleRequestTimezone.NAVAJO:
            return navajo()
        if self is ScheduleRequestTimezone.PRC:
            return prc()
        if self is ScheduleRequestTimezone.PST8PDT:
            return pst8pdt()
        if self is ScheduleRequestTimezone.PACIFIC_APIA:
            return pacific_apia()
        if self is ScheduleRequestTimezone.PACIFIC_AUCKLAND:
            return pacific_auckland()
        if self is ScheduleRequestTimezone.PACIFIC_BOUGAINVILLE:
            return pacific_bougainville()
        if self is ScheduleRequestTimezone.PACIFIC_CHATHAM:
            return pacific_chatham()
        if self is ScheduleRequestTimezone.PACIFIC_CHUUK:
            return pacific_chuuk()
        if self is ScheduleRequestTimezone.PACIFIC_EASTER:
            return pacific_easter()
        if self is ScheduleRequestTimezone.PACIFIC_EFATE:
            return pacific_efate()
        if self is ScheduleRequestTimezone.PACIFIC_ENDERBURY:
            return pacific_enderbury()
        if self is ScheduleRequestTimezone.PACIFIC_FAKAOFO:
            return pacific_fakaofo()
        if self is ScheduleRequestTimezone.PACIFIC_FIJI:
            return pacific_fiji()
        if self is ScheduleRequestTimezone.PACIFIC_FUNAFUTI:
            return pacific_funafuti()
        if self is ScheduleRequestTimezone.PACIFIC_GALAPAGOS:
            return pacific_galapagos()
        if self is ScheduleRequestTimezone.PACIFIC_GAMBIER:
            return pacific_gambier()
        if self is ScheduleRequestTimezone.PACIFIC_GUADALCANAL:
            return pacific_guadalcanal()
        if self is ScheduleRequestTimezone.PACIFIC_GUAM:
            return pacific_guam()
        if self is ScheduleRequestTimezone.PACIFIC_HONOLULU:
            return pacific_honolulu()
        if self is ScheduleRequestTimezone.PACIFIC_JOHNSTON:
            return pacific_johnston()
        if self is ScheduleRequestTimezone.PACIFIC_KIRITIMATI:
            return pacific_kiritimati()
        if self is ScheduleRequestTimezone.PACIFIC_KOSRAE:
            return pacific_kosrae()
        if self is ScheduleRequestTimezone.PACIFIC_KWAJALEIN:
            return pacific_kwajalein()
        if self is ScheduleRequestTimezone.PACIFIC_MAJURO:
            return pacific_majuro()
        if self is ScheduleRequestTimezone.PACIFIC_MARQUESAS:
            return pacific_marquesas()
        if self is ScheduleRequestTimezone.PACIFIC_MIDWAY:
            return pacific_midway()
        if self is ScheduleRequestTimezone.PACIFIC_NAURU:
            return pacific_nauru()
        if self is ScheduleRequestTimezone.PACIFIC_NIUE:
            return pacific_niue()
        if self is ScheduleRequestTimezone.PACIFIC_NORFOLK:
            return pacific_norfolk()
        if self is ScheduleRequestTimezone.PACIFIC_NOUMEA:
            return pacific_noumea()
        if self is ScheduleRequestTimezone.PACIFIC_PAGO_PAGO:
            return pacific_pago_pago()
        if self is ScheduleRequestTimezone.PACIFIC_PALAU:
            return pacific_palau()
        if self is ScheduleRequestTimezone.PACIFIC_PITCAIRN:
            return pacific_pitcairn()
        if self is ScheduleRequestTimezone.PACIFIC_POHNPEI:
            return pacific_pohnpei()
        if self is ScheduleRequestTimezone.PACIFIC_PONAPE:
            return pacific_ponape()
        if self is ScheduleRequestTimezone.PACIFIC_PORT_MORESBY:
            return pacific_port_moresby()
        if self is ScheduleRequestTimezone.PACIFIC_RAROTONGA:
            return pacific_rarotonga()
        if self is ScheduleRequestTimezone.PACIFIC_SAIPAN:
            return pacific_saipan()
        if self is ScheduleRequestTimezone.PACIFIC_SAMOA:
            return pacific_samoa()
        if self is ScheduleRequestTimezone.PACIFIC_TAHITI:
            return pacific_tahiti()
        if self is ScheduleRequestTimezone.PACIFIC_TARAWA:
            return pacific_tarawa()
        if self is ScheduleRequestTimezone.PACIFIC_TONGATAPU:
            return pacific_tongatapu()
        if self is ScheduleRequestTimezone.PACIFIC_TRUK:
            return pacific_truk()
        if self is ScheduleRequestTimezone.PACIFIC_WAKE:
            return pacific_wake()
        if self is ScheduleRequestTimezone.PACIFIC_WALLIS:
            return pacific_wallis()
        if self is ScheduleRequestTimezone.PACIFIC_YAP:
            return pacific_yap()
        if self is ScheduleRequestTimezone.POLAND:
            return poland()
        if self is ScheduleRequestTimezone.PORTUGAL:
            return portugal()
        if self is ScheduleRequestTimezone.ROC:
            return roc()
        if self is ScheduleRequestTimezone.ROK:
            return rok()
        if self is ScheduleRequestTimezone.SINGAPORE:
            return singapore()
        if self is ScheduleRequestTimezone.TURKEY:
            return turkey()
        if self is ScheduleRequestTimezone.UCT:
            return uct()
        if self is ScheduleRequestTimezone.US_ALASKA:
            return us_alaska()
        if self is ScheduleRequestTimezone.US_ALEUTIAN:
            return us_aleutian()
        if self is ScheduleRequestTimezone.US_ARIZONA:
            return us_arizona()
        if self is ScheduleRequestTimezone.US_CENTRAL:
            return us_central()
        if self is ScheduleRequestTimezone.US_EAST_INDIANA:
            return us_east_indiana()
        if self is ScheduleRequestTimezone.US_EASTERN:
            return us_eastern()
        if self is ScheduleRequestTimezone.US_HAWAII:
            return us_hawaii()
        if self is ScheduleRequestTimezone.US_INDIANA_STARKE:
            return us_indiana_starke()
        if self is ScheduleRequestTimezone.US_MICHIGAN:
            return us_michigan()
        if self is ScheduleRequestTimezone.US_MOUNTAIN:
            return us_mountain()
        if self is ScheduleRequestTimezone.US_PACIFIC:
            return us_pacific()
        if self is ScheduleRequestTimezone.US_SAMOA:
            return us_samoa()
        if self is ScheduleRequestTimezone.UTC:
            return utc()
        if self is ScheduleRequestTimezone.UNIVERSAL:
            return universal()
        if self is ScheduleRequestTimezone.W_SU:
            return w_su()
        if self is ScheduleRequestTimezone.WET:
            return wet()
        if self is ScheduleRequestTimezone.ZULU:
            return zulu()
