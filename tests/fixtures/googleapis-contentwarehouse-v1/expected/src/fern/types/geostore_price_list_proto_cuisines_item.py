

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostorePriceListProtoCuisinesItem(enum.StrEnum):
    CUISINE_UNDEFINED = "CUISINE_UNDEFINED"
    FAST_FOOD = "FAST_FOOD"
    AMERICAN = "AMERICAN"
    JAPANESE = "JAPANESE"
    BREAK_FAST = "BREAK_FAST"
    PIZZA = "PIZZA"
    HAMBURGER = "HAMBURGER"
    ITALIAN = "ITALIAN"
    SEAFOOD = "SEAFOOD"
    FAMILY = "FAMILY"
    MEXICAN = "MEXICAN"
    CHINESE = "CHINESE"
    VEGETARIAN = "VEGETARIAN"
    SUSHI = "SUSHI"
    CHICKEN = "CHICKEN"
    INDIAN = "INDIAN"
    ASIAN = "ASIAN"
    MEDITERRANEAN = "MEDITERRANEAN"
    FRENCH = "FRENCH"
    BRUNCH = "BRUNCH"
    KOREAN = "KOREAN"
    THAI = "THAI"
    SPANISH = "SPANISH"
    VIETNAMESE = "VIETNAMESE"
    LATIN_AMERICAN = "LATIN_AMERICAN"
    INDONESIAN = "INDONESIAN"
    GREEK = "GREEK"
    GERMAN = "GERMAN"
    TURKISH = "TURKISH"
    BRAZILIAN = "BRAZILIAN"
    PAKISTANI = "PAKISTANI"
    OTHER_CUISINE = "OTHER_CUISINE"

    def visit(
        self,
        cuisine_undefined: typing.Callable[[], T_Result],
        fast_food: typing.Callable[[], T_Result],
        american: typing.Callable[[], T_Result],
        japanese: typing.Callable[[], T_Result],
        break_fast: typing.Callable[[], T_Result],
        pizza: typing.Callable[[], T_Result],
        hamburger: typing.Callable[[], T_Result],
        italian: typing.Callable[[], T_Result],
        seafood: typing.Callable[[], T_Result],
        family: typing.Callable[[], T_Result],
        mexican: typing.Callable[[], T_Result],
        chinese: typing.Callable[[], T_Result],
        vegetarian: typing.Callable[[], T_Result],
        sushi: typing.Callable[[], T_Result],
        chicken: typing.Callable[[], T_Result],
        indian: typing.Callable[[], T_Result],
        asian: typing.Callable[[], T_Result],
        mediterranean: typing.Callable[[], T_Result],
        french: typing.Callable[[], T_Result],
        brunch: typing.Callable[[], T_Result],
        korean: typing.Callable[[], T_Result],
        thai: typing.Callable[[], T_Result],
        spanish: typing.Callable[[], T_Result],
        vietnamese: typing.Callable[[], T_Result],
        latin_american: typing.Callable[[], T_Result],
        indonesian: typing.Callable[[], T_Result],
        greek: typing.Callable[[], T_Result],
        german: typing.Callable[[], T_Result],
        turkish: typing.Callable[[], T_Result],
        brazilian: typing.Callable[[], T_Result],
        pakistani: typing.Callable[[], T_Result],
        other_cuisine: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostorePriceListProtoCuisinesItem.CUISINE_UNDEFINED:
            return cuisine_undefined()
        if self is GeostorePriceListProtoCuisinesItem.FAST_FOOD:
            return fast_food()
        if self is GeostorePriceListProtoCuisinesItem.AMERICAN:
            return american()
        if self is GeostorePriceListProtoCuisinesItem.JAPANESE:
            return japanese()
        if self is GeostorePriceListProtoCuisinesItem.BREAK_FAST:
            return break_fast()
        if self is GeostorePriceListProtoCuisinesItem.PIZZA:
            return pizza()
        if self is GeostorePriceListProtoCuisinesItem.HAMBURGER:
            return hamburger()
        if self is GeostorePriceListProtoCuisinesItem.ITALIAN:
            return italian()
        if self is GeostorePriceListProtoCuisinesItem.SEAFOOD:
            return seafood()
        if self is GeostorePriceListProtoCuisinesItem.FAMILY:
            return family()
        if self is GeostorePriceListProtoCuisinesItem.MEXICAN:
            return mexican()
        if self is GeostorePriceListProtoCuisinesItem.CHINESE:
            return chinese()
        if self is GeostorePriceListProtoCuisinesItem.VEGETARIAN:
            return vegetarian()
        if self is GeostorePriceListProtoCuisinesItem.SUSHI:
            return sushi()
        if self is GeostorePriceListProtoCuisinesItem.CHICKEN:
            return chicken()
        if self is GeostorePriceListProtoCuisinesItem.INDIAN:
            return indian()
        if self is GeostorePriceListProtoCuisinesItem.ASIAN:
            return asian()
        if self is GeostorePriceListProtoCuisinesItem.MEDITERRANEAN:
            return mediterranean()
        if self is GeostorePriceListProtoCuisinesItem.FRENCH:
            return french()
        if self is GeostorePriceListProtoCuisinesItem.BRUNCH:
            return brunch()
        if self is GeostorePriceListProtoCuisinesItem.KOREAN:
            return korean()
        if self is GeostorePriceListProtoCuisinesItem.THAI:
            return thai()
        if self is GeostorePriceListProtoCuisinesItem.SPANISH:
            return spanish()
        if self is GeostorePriceListProtoCuisinesItem.VIETNAMESE:
            return vietnamese()
        if self is GeostorePriceListProtoCuisinesItem.LATIN_AMERICAN:
            return latin_american()
        if self is GeostorePriceListProtoCuisinesItem.INDONESIAN:
            return indonesian()
        if self is GeostorePriceListProtoCuisinesItem.GREEK:
            return greek()
        if self is GeostorePriceListProtoCuisinesItem.GERMAN:
            return german()
        if self is GeostorePriceListProtoCuisinesItem.TURKISH:
            return turkish()
        if self is GeostorePriceListProtoCuisinesItem.BRAZILIAN:
            return brazilian()
        if self is GeostorePriceListProtoCuisinesItem.PAKISTANI:
            return pakistani()
        if self is GeostorePriceListProtoCuisinesItem.OTHER_CUISINE:
            return other_cuisine()
