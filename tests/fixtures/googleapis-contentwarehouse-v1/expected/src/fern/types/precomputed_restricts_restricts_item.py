

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PrecomputedRestrictsRestrictsItem(enum.StrEnum):
    INVALID = "INVALID"
    COLOR_BLACK = "COLOR_BLACK"
    COLOR_BLUE = "COLOR_BLUE"
    COLOR_BROWN = "COLOR_BROWN"
    COLOR_GRAY = "COLOR_GRAY"
    COLOR_GREEN = "COLOR_GREEN"
    COLOR_ORANGE = "COLOR_ORANGE"
    COLOR_PINK = "COLOR_PINK"
    COLOR_PURPLE = "COLOR_PURPLE"
    COLOR_RED = "COLOR_RED"
    COLOR_TEAL = "COLOR_TEAL"
    COLOR_WHITE = "COLOR_WHITE"
    COLOR_YELLOW = "COLOR_YELLOW"
    HAS_SIMILAR = "HAS_SIMILAR"
    ALL = "ALL"
    CLIPART = "CLIPART"
    CLIPART_HR = "CLIPART_HR"
    LINEART = "LINEART"
    PHOTO = "PHOTO"
    ANIMATED = "ANIMATED"
    TRANSPARENT = "TRANSPARENT"
    PANORAMIC = "PANORAMIC"
    STOCK = "STOCK"
    MONO = "MONO"
    TOLERANT_GRAY = "TOLERANT_GRAY"
    COLOR = "COLOR"
    NOT_UNIVERSAL = "NOT_UNIVERSAL"
    PORTRAIT = "PORTRAIT"
    FACES_ONE = "FACES_ONE"
    FACES_TWO = "FACES_TWO"
    FACES_SEVERAL = "FACES_SEVERAL"
    FACES_MANY = "FACES_MANY"
    FACE_MALE = "FACE_MALE"
    FACE_FEMALE = "FACE_FEMALE"
    IMG_PORN_MODERATE = "_img_porn_moderate"
    IMG_PORN_STRICT = "_img_porn_strict"
    IMG_PORN_VERY_STRICT = "_img_porn_very_strict"
    IMAGE_ASPECT16X10 = "_image_aspect_16x10"
    IMAGE_ASPECT16X9 = "_image_aspect_16x9"
    IMAGE_ASPECT4X3 = "_image_aspect_4x3"
    IMAGE_ASPECT_SQUARE = "_image_aspect_square"
    IMAGE_ASPECT_NEARSQUARE = "_image_aspect_nearsquare"
    IMAGE_ASPECT_TALL = "_image_aspect_tall"
    IMAGE_ASPECT_XTALL = "_image_aspect_xtall"
    IMAGE_ASPECT_WIDE = "_image_aspect_wide"
    IMAGE_ASPECT_XWIDE = "_image_aspect_xwide"
    IMAGE_SIZE_ATLEAST400X300 = "_image_size_atleast_400x300"
    IMAGE_SIZE_ATLEAST640X480 = "_image_size_atleast_640x480"
    IMAGE_SIZE_ATLEAST800X600 = "_image_size_atleast_800x600"
    IMAGE_SIZE_ATLEAST1024X768 = "_image_size_atleast_1024x768"
    IMAGE_SIZE_ATLEAST1280X800 = "_image_size_atleast_1280x800"
    IMAGE_SIZE_ATLEAST1440X900 = "_image_size_atleast_1440x900"
    IMAGE_SIZE_ATLEAST2MP = "_image_size_atleast_2MP"
    IMAGE_SIZE_ATLEAST4MP = "_image_size_atleast_4MP"
    IMAGE_SIZE_ATLEAST6MP = "_image_size_atleast_6MP"
    IMAGE_SIZE_ATLEAST8MP = "_image_size_atleast_8MP"
    IMAGE_SIZE_ATLEAST10MP = "_image_size_atleast_10MP"
    IMAGE_SIZE_ATLEAST12MP = "_image_size_atleast_12MP"
    IMAGE_SIZE_ATLEAST15MP = "_image_size_atleast_15MP"
    IMAGE_SIZE_ATLEAST20MP = "_image_size_atleast_20MP"
    IMAGE_SIZE_ATLEAST40MP = "_image_size_atleast_40MP"
    IMAGE_SIZE_ATLEAST70MP = "_image_size_atleast_70MP"
    IMAGE_SIZE_ATLEAST140MP = "_image_size_atleast_140MP"
    IMAGE_SIZE_ICON = "_image_size_icon"
    IMAGE_SIZE_SMALL = "_image_size_small"
    IMAGE_SIZE_MEDIUM = "_image_size_medium"
    FILETYPE_JPG = "FILETYPE_JPG"
    FILETYPE_GIF = "FILETYPE_GIF"
    FILETYPE_PNG = "FILETYPE_PNG"
    FILETYPE_BMP = "FILETYPE_BMP"
    FILETYPE_SVG = "FILETYPE_SVG"
    FILETYPE_WEBP = "FILETYPE_WEBP"
    FILETYPE_ICO = "FILETYPE_ICO"
    FILETYPE_CRAW = "FILETYPE_CRAW"
    FILETYPE_HEIF = "FILETYPE_HEIF"
    CC_LICENSE = "CC_LICENSE"
    NON_CC_LICENSE = "NON_CC_LICENSE"
    BEST = "BEST"
    ICON = "ICON"
    SMALL = "SMALL"
    MEDIUM = "MEDIUM"
    LARGE = "LARGE"
    XLARGE = "XLARGE"
    XXLARGE = "XXLARGE"
    IMAGEHUGE = "_imagehuge"
    DEPRECATED65 = "DEPRECATED_65"
    DEPRECATED72 = "DEPRECATED_72"

    def visit(
        self,
        invalid: typing.Callable[[], T_Result],
        color_black: typing.Callable[[], T_Result],
        color_blue: typing.Callable[[], T_Result],
        color_brown: typing.Callable[[], T_Result],
        color_gray: typing.Callable[[], T_Result],
        color_green: typing.Callable[[], T_Result],
        color_orange: typing.Callable[[], T_Result],
        color_pink: typing.Callable[[], T_Result],
        color_purple: typing.Callable[[], T_Result],
        color_red: typing.Callable[[], T_Result],
        color_teal: typing.Callable[[], T_Result],
        color_white: typing.Callable[[], T_Result],
        color_yellow: typing.Callable[[], T_Result],
        has_similar: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
        clipart: typing.Callable[[], T_Result],
        clipart_hr: typing.Callable[[], T_Result],
        lineart: typing.Callable[[], T_Result],
        photo: typing.Callable[[], T_Result],
        animated: typing.Callable[[], T_Result],
        transparent: typing.Callable[[], T_Result],
        panoramic: typing.Callable[[], T_Result],
        stock: typing.Callable[[], T_Result],
        mono: typing.Callable[[], T_Result],
        tolerant_gray: typing.Callable[[], T_Result],
        color: typing.Callable[[], T_Result],
        not_universal: typing.Callable[[], T_Result],
        portrait: typing.Callable[[], T_Result],
        faces_one: typing.Callable[[], T_Result],
        faces_two: typing.Callable[[], T_Result],
        faces_several: typing.Callable[[], T_Result],
        faces_many: typing.Callable[[], T_Result],
        face_male: typing.Callable[[], T_Result],
        face_female: typing.Callable[[], T_Result],
        img_porn_moderate: typing.Callable[[], T_Result],
        img_porn_strict: typing.Callable[[], T_Result],
        img_porn_very_strict: typing.Callable[[], T_Result],
        image_aspect16x10: typing.Callable[[], T_Result],
        image_aspect16x9: typing.Callable[[], T_Result],
        image_aspect4x3: typing.Callable[[], T_Result],
        image_aspect_square: typing.Callable[[], T_Result],
        image_aspect_nearsquare: typing.Callable[[], T_Result],
        image_aspect_tall: typing.Callable[[], T_Result],
        image_aspect_xtall: typing.Callable[[], T_Result],
        image_aspect_wide: typing.Callable[[], T_Result],
        image_aspect_xwide: typing.Callable[[], T_Result],
        image_size_atleast400x300: typing.Callable[[], T_Result],
        image_size_atleast640x480: typing.Callable[[], T_Result],
        image_size_atleast800x600: typing.Callable[[], T_Result],
        image_size_atleast1024x768: typing.Callable[[], T_Result],
        image_size_atleast1280x800: typing.Callable[[], T_Result],
        image_size_atleast1440x900: typing.Callable[[], T_Result],
        image_size_atleast2mp: typing.Callable[[], T_Result],
        image_size_atleast4mp: typing.Callable[[], T_Result],
        image_size_atleast6mp: typing.Callable[[], T_Result],
        image_size_atleast8mp: typing.Callable[[], T_Result],
        image_size_atleast10mp: typing.Callable[[], T_Result],
        image_size_atleast12mp: typing.Callable[[], T_Result],
        image_size_atleast15mp: typing.Callable[[], T_Result],
        image_size_atleast20mp: typing.Callable[[], T_Result],
        image_size_atleast40mp: typing.Callable[[], T_Result],
        image_size_atleast70mp: typing.Callable[[], T_Result],
        image_size_atleast140mp: typing.Callable[[], T_Result],
        image_size_icon: typing.Callable[[], T_Result],
        image_size_small: typing.Callable[[], T_Result],
        image_size_medium: typing.Callable[[], T_Result],
        filetype_jpg: typing.Callable[[], T_Result],
        filetype_gif: typing.Callable[[], T_Result],
        filetype_png: typing.Callable[[], T_Result],
        filetype_bmp: typing.Callable[[], T_Result],
        filetype_svg: typing.Callable[[], T_Result],
        filetype_webp: typing.Callable[[], T_Result],
        filetype_ico: typing.Callable[[], T_Result],
        filetype_craw: typing.Callable[[], T_Result],
        filetype_heif: typing.Callable[[], T_Result],
        cc_license: typing.Callable[[], T_Result],
        non_cc_license: typing.Callable[[], T_Result],
        best: typing.Callable[[], T_Result],
        icon: typing.Callable[[], T_Result],
        small: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        large: typing.Callable[[], T_Result],
        xlarge: typing.Callable[[], T_Result],
        xxlarge: typing.Callable[[], T_Result],
        imagehuge: typing.Callable[[], T_Result],
        deprecated65: typing.Callable[[], T_Result],
        deprecated72: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PrecomputedRestrictsRestrictsItem.INVALID:
            return invalid()
        if self is PrecomputedRestrictsRestrictsItem.COLOR_BLACK:
            return color_black()
        if self is PrecomputedRestrictsRestrictsItem.COLOR_BLUE:
            return color_blue()
        if self is PrecomputedRestrictsRestrictsItem.COLOR_BROWN:
            return color_brown()
        if self is PrecomputedRestrictsRestrictsItem.COLOR_GRAY:
            return color_gray()
        if self is PrecomputedRestrictsRestrictsItem.COLOR_GREEN:
            return color_green()
        if self is PrecomputedRestrictsRestrictsItem.COLOR_ORANGE:
            return color_orange()
        if self is PrecomputedRestrictsRestrictsItem.COLOR_PINK:
            return color_pink()
        if self is PrecomputedRestrictsRestrictsItem.COLOR_PURPLE:
            return color_purple()
        if self is PrecomputedRestrictsRestrictsItem.COLOR_RED:
            return color_red()
        if self is PrecomputedRestrictsRestrictsItem.COLOR_TEAL:
            return color_teal()
        if self is PrecomputedRestrictsRestrictsItem.COLOR_WHITE:
            return color_white()
        if self is PrecomputedRestrictsRestrictsItem.COLOR_YELLOW:
            return color_yellow()
        if self is PrecomputedRestrictsRestrictsItem.HAS_SIMILAR:
            return has_similar()
        if self is PrecomputedRestrictsRestrictsItem.ALL:
            return all_()
        if self is PrecomputedRestrictsRestrictsItem.CLIPART:
            return clipart()
        if self is PrecomputedRestrictsRestrictsItem.CLIPART_HR:
            return clipart_hr()
        if self is PrecomputedRestrictsRestrictsItem.LINEART:
            return lineart()
        if self is PrecomputedRestrictsRestrictsItem.PHOTO:
            return photo()
        if self is PrecomputedRestrictsRestrictsItem.ANIMATED:
            return animated()
        if self is PrecomputedRestrictsRestrictsItem.TRANSPARENT:
            return transparent()
        if self is PrecomputedRestrictsRestrictsItem.PANORAMIC:
            return panoramic()
        if self is PrecomputedRestrictsRestrictsItem.STOCK:
            return stock()
        if self is PrecomputedRestrictsRestrictsItem.MONO:
            return mono()
        if self is PrecomputedRestrictsRestrictsItem.TOLERANT_GRAY:
            return tolerant_gray()
        if self is PrecomputedRestrictsRestrictsItem.COLOR:
            return color()
        if self is PrecomputedRestrictsRestrictsItem.NOT_UNIVERSAL:
            return not_universal()
        if self is PrecomputedRestrictsRestrictsItem.PORTRAIT:
            return portrait()
        if self is PrecomputedRestrictsRestrictsItem.FACES_ONE:
            return faces_one()
        if self is PrecomputedRestrictsRestrictsItem.FACES_TWO:
            return faces_two()
        if self is PrecomputedRestrictsRestrictsItem.FACES_SEVERAL:
            return faces_several()
        if self is PrecomputedRestrictsRestrictsItem.FACES_MANY:
            return faces_many()
        if self is PrecomputedRestrictsRestrictsItem.FACE_MALE:
            return face_male()
        if self is PrecomputedRestrictsRestrictsItem.FACE_FEMALE:
            return face_female()
        if self is PrecomputedRestrictsRestrictsItem.IMG_PORN_MODERATE:
            return img_porn_moderate()
        if self is PrecomputedRestrictsRestrictsItem.IMG_PORN_STRICT:
            return img_porn_strict()
        if self is PrecomputedRestrictsRestrictsItem.IMG_PORN_VERY_STRICT:
            return img_porn_very_strict()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_ASPECT16X10:
            return image_aspect16x10()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_ASPECT16X9:
            return image_aspect16x9()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_ASPECT4X3:
            return image_aspect4x3()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_ASPECT_SQUARE:
            return image_aspect_square()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_ASPECT_NEARSQUARE:
            return image_aspect_nearsquare()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_ASPECT_TALL:
            return image_aspect_tall()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_ASPECT_XTALL:
            return image_aspect_xtall()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_ASPECT_WIDE:
            return image_aspect_wide()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_ASPECT_XWIDE:
            return image_aspect_xwide()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST400X300:
            return image_size_atleast400x300()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST640X480:
            return image_size_atleast640x480()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST800X600:
            return image_size_atleast800x600()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST1024X768:
            return image_size_atleast1024x768()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST1280X800:
            return image_size_atleast1280x800()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST1440X900:
            return image_size_atleast1440x900()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST2MP:
            return image_size_atleast2mp()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST4MP:
            return image_size_atleast4mp()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST6MP:
            return image_size_atleast6mp()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST8MP:
            return image_size_atleast8mp()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST10MP:
            return image_size_atleast10mp()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST12MP:
            return image_size_atleast12mp()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST15MP:
            return image_size_atleast15mp()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST20MP:
            return image_size_atleast20mp()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST40MP:
            return image_size_atleast40mp()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST70MP:
            return image_size_atleast70mp()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ATLEAST140MP:
            return image_size_atleast140mp()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_ICON:
            return image_size_icon()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_SMALL:
            return image_size_small()
        if self is PrecomputedRestrictsRestrictsItem.IMAGE_SIZE_MEDIUM:
            return image_size_medium()
        if self is PrecomputedRestrictsRestrictsItem.FILETYPE_JPG:
            return filetype_jpg()
        if self is PrecomputedRestrictsRestrictsItem.FILETYPE_GIF:
            return filetype_gif()
        if self is PrecomputedRestrictsRestrictsItem.FILETYPE_PNG:
            return filetype_png()
        if self is PrecomputedRestrictsRestrictsItem.FILETYPE_BMP:
            return filetype_bmp()
        if self is PrecomputedRestrictsRestrictsItem.FILETYPE_SVG:
            return filetype_svg()
        if self is PrecomputedRestrictsRestrictsItem.FILETYPE_WEBP:
            return filetype_webp()
        if self is PrecomputedRestrictsRestrictsItem.FILETYPE_ICO:
            return filetype_ico()
        if self is PrecomputedRestrictsRestrictsItem.FILETYPE_CRAW:
            return filetype_craw()
        if self is PrecomputedRestrictsRestrictsItem.FILETYPE_HEIF:
            return filetype_heif()
        if self is PrecomputedRestrictsRestrictsItem.CC_LICENSE:
            return cc_license()
        if self is PrecomputedRestrictsRestrictsItem.NON_CC_LICENSE:
            return non_cc_license()
        if self is PrecomputedRestrictsRestrictsItem.BEST:
            return best()
        if self is PrecomputedRestrictsRestrictsItem.ICON:
            return icon()
        if self is PrecomputedRestrictsRestrictsItem.SMALL:
            return small()
        if self is PrecomputedRestrictsRestrictsItem.MEDIUM:
            return medium()
        if self is PrecomputedRestrictsRestrictsItem.LARGE:
            return large()
        if self is PrecomputedRestrictsRestrictsItem.XLARGE:
            return xlarge()
        if self is PrecomputedRestrictsRestrictsItem.XXLARGE:
            return xxlarge()
        if self is PrecomputedRestrictsRestrictsItem.IMAGEHUGE:
            return imagehuge()
        if self is PrecomputedRestrictsRestrictsItem.DEPRECATED65:
            return deprecated65()
        if self is PrecomputedRestrictsRestrictsItem.DEPRECATED72:
            return deprecated72()
