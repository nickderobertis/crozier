

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerFetchReplyDataProtocolResponseContentType(enum.StrEnum):
    """
    Content type as inferred by the fetcher (webutil/http/content-type.proto)
    """

    CONTENT_FIRST_TYPE = "CONTENT_FIRST_TYPE"
    CONTENT_GOOGLE_ERROR = "CONTENT_GOOGLE_ERROR"
    CONTENT_GOOGLE_EMPTY = "CONTENT_GOOGLE_EMPTY"
    CONTENT_GOOGLE_OTHER = "CONTENT_GOOGLE_OTHER"
    CONTENT_TEXT_HTML = "CONTENT_TEXT_HTML"
    CONTENT_TEXT_PLAIN = "CONTENT_TEXT_PLAIN"
    CONTENT_APPLICATION_POSTSCRIPT = "CONTENT_APPLICATION_POSTSCRIPT"
    CONTENT_APPLICATION_PDF = "CONTENT_APPLICATION_PDF"
    CONTENT_TEXT_WML = "CONTENT_TEXT_WML"
    CONTENT_GOOGLE_WHITEPAGE = "CONTENT_GOOGLE_WHITEPAGE"
    CONTENT_TEXT_HDML = "CONTENT_TEXT_HDML"
    CONTENT_TEXT_PDF = "CONTENT_TEXT_PDF"
    CONTENT_GOOGLE_USENET = "CONTENT_GOOGLE_USENET"
    CONTENT_IMAGE = "CONTENT_IMAGE"
    CONTENT_IMAGE_THUMBNAIL = "CONTENT_IMAGE_THUMBNAIL"
    CONTENT_AUDIO_MP3 = "CONTENT_AUDIO_MP3"
    CONTENT_TEXT_POSTSCRIPT = "CONTENT_TEXT_POSTSCRIPT"
    CONTENT_APPLICATION_MSWORD = "CONTENT_APPLICATION_MSWORD"
    CONTENT_TEXT_MSWORD = "CONTENT_TEXT_MSWORD"
    CONTENT_APPLICATION_MS_POWERPOINT = "CONTENT_APPLICATION_MS_POWERPOINT"
    CONTENT_TEXT_MS_POWERPOINT = "CONTENT_TEXT_MS_POWERPOINT"
    CONTENT_APPLICATION_RTF = "CONTENT_APPLICATION_RTF"
    CONTENT_TEXT_RTF = "CONTENT_TEXT_RTF"
    CONTENT_APPLICATION_MS_EXCEL = "CONTENT_APPLICATION_MS_EXCEL"
    CONTENT_TEXT_MS_EXCEL = "CONTENT_TEXT_MS_EXCEL"
    CONTENT_TEXT_OTHER = "CONTENT_TEXT_OTHER"
    CONTENT_APPLICATION_XSHOCKWAVEFLASH = "CONTENT_APPLICATION_XSHOCKWAVEFLASH"
    CONTENT_TEXT_XSHOCKWAVEFLASH = "CONTENT_TEXT_XSHOCKWAVEFLASH"
    CONTENT_APPLICATION_XGZIP = "CONTENT_APPLICATION_XGZIP"
    CONTENT_IMAGE_JPEG = "CONTENT_IMAGE_JPEG"
    CONTENT_IMAGE_XDJVU = "CONTENT_IMAGE_XDJVU"
    CONTENT_SCAN_ATTR = "CONTENT_SCAN_ATTR"
    CONTENT_SCAN_FAKE_HTML = "CONTENT_SCAN_FAKE_HTML"
    CONTENT_GOOGLE_QECONOMY = "CONTENT_GOOGLE_QECONOMY"
    CONTENT_GOOGLE_FROOGLE_OFFER = "CONTENT_GOOGLE_FROOGLE_OFFER"
    CONTENT_GOOGLE_DPL = "CONTENT_GOOGLE_DPL"
    CONTENT_GOOGLE_YP = "CONTENT_GOOGLE_YP"
    CONTENT_APPLICATION_XML = "CONTENT_APPLICATION_XML"
    CONTENT_GOOGLE_OCEAN_METADATA = "CONTENT_GOOGLE_OCEAN_METADATA"
    CONTENT_GOOGLE_LOCALSEARCH = "CONTENT_GOOGLE_LOCALSEARCH"
    CONTENT_BINARY_OTHER = "CONTENT_BINARY_OTHER"
    CONTENT_APPLICATION_ATOM_XML = "CONTENT_APPLICATION_ATOM_XML"
    CONTENT_APPLICATION_RDF_XML = "CONTENT_APPLICATION_RDF_XML"
    CONTENT_APPLICATION_RSS_XML = "CONTENT_APPLICATION_RSS_XML"
    CONTENT_APPLICATION_XHTML_XML = "CONTENT_APPLICATION_XHTML_XML"
    CONTENT_APPLICATION_OCTET_STREAM = "CONTENT_APPLICATION_OCTET_STREAM"
    CONTENT_TEXT_XML = "CONTENT_TEXT_XML"
    CONTENT_GOOGLE_OCEAN_DOC = "CONTENT_GOOGLE_OCEAN_DOC"
    CONTENT_IMAGE_PNG = "CONTENT_IMAGE_PNG"
    CONTENT_IMAGE_GIF = "CONTENT_IMAGE_GIF"
    CONTENT_IMAGE_TIFF = "CONTENT_IMAGE_TIFF"
    CONTENT_APPLICATION_ZIP_ARCHIVE = "CONTENT_APPLICATION_ZIP_ARCHIVE"
    CONTENT_TEXT_ZIP_ARCHIVE = "CONTENT_TEXT_ZIP_ARCHIVE"
    CONTENT_APPLICATION_XGZIP_ARCHIVE = "CONTENT_APPLICATION_XGZIP_ARCHIVE"
    CONTENT_TEXT_XGZIP_ARCHIVE = "CONTENT_TEXT_XGZIP_ARCHIVE"
    CONTENT_APPLICATION_XTAR_ARCHIVE = "CONTENT_APPLICATION_XTAR_ARCHIVE"
    CONTENT_TEXT_XTAR_ARCHIVE = "CONTENT_TEXT_XTAR_ARCHIVE"
    CONTENT_APPLICATION_XCOMPRESS_ARCHIVE = "CONTENT_APPLICATION_XCOMPRESS_ARCHIVE"
    CONTENT_TEXT_XCOMPRESS_ARCHIVE = "CONTENT_TEXT_XCOMPRESS_ARCHIVE"
    CONTENT_APPLICATION_WAP_XHTML = "CONTENT_APPLICATION_WAP_XHTML"
    CONTENT_APPLICATION_XJAVASCRIPT = "CONTENT_APPLICATION_XJAVASCRIPT"
    CONTENT_APPLICATION_JAVASCRIPT = "CONTENT_APPLICATION_JAVASCRIPT"
    CONTENT_APPLICATION_ECMASCRIPT = "CONTENT_APPLICATION_ECMASCRIPT"
    CONTENT_TEXT_JAVASCRIPT = "CONTENT_TEXT_JAVASCRIPT"
    CONTENT_TEXT_ECMASCRIPT = "CONTENT_TEXT_ECMASCRIPT"
    CONTENT_APPLICATION_KML = "CONTENT_APPLICATION_KML"
    CONTENT_APPLICATION_KMZ_ARCHIVE = "CONTENT_APPLICATION_KMZ_ARCHIVE"
    CONTENT_TEXT_KML = "CONTENT_TEXT_KML"
    CONTENT_APPLICATION_DWF = "CONTENT_APPLICATION_DWF"
    CONTENT_DRAWING_DWF = "CONTENT_DRAWING_DWF"
    CONTENT_TEXT_DWF = "CONTENT_TEXT_DWF"
    CONTENT_APPLICATION_ODF = "CONTENT_APPLICATION_ODF"
    CONTENT_TEXT_ODF = "CONTENT_TEXT_ODF"
    CONTENT_GOOGLE_NEW = "CONTENT_GOOGLE_NEW"
    CONTENT_APPLICATION_OPENXML_WORD = "CONTENT_APPLICATION_OPENXML_WORD"
    CONTENT_TEXT_OPENXML_WORD = "CONTENT_TEXT_OPENXML_WORD"
    CONTENT_APPLICATION_OPENXML_EXCEL = "CONTENT_APPLICATION_OPENXML_EXCEL"
    CONTENT_TEXT_OPENXML_EXCEL = "CONTENT_TEXT_OPENXML_EXCEL"
    CONTENT_APPLICATION_OPENXML_POWERPOINT = "CONTENT_APPLICATION_OPENXML_POWERPOINT"
    CONTENT_TEXT_OPENXML_POWERPOINT = "CONTENT_TEXT_OPENXML_POWERPOINT"
    CONTENT_APPLICATION_OPENXML = "CONTENT_APPLICATION_OPENXML"
    CONTENT_TEXT_CSS = "CONTENT_TEXT_CSS"
    CONTENT_APPLICATION_JSON = "CONTENT_APPLICATION_JSON"
    CONTENT_TEXT_CROSS_DOMAIN_POLICY = "CONTENT_TEXT_CROSS_DOMAIN_POLICY"
    CONTENT_APPLICATION_GPX_XML = "CONTENT_APPLICATION_GPX_XML"
    CONTENT_APPLICATION_ENDNOTE_STYLE = "CONTENT_APPLICATION_ENDNOTE_STYLE"
    CONTENT_TEXT_ENDNOTE_STYLE = "CONTENT_TEXT_ENDNOTE_STYLE"
    CONTENT_APPLICATION_XPROTOBUFFER = "CONTENT_APPLICATION_XPROTOBUFFER"
    CONTENT_APPLICATION_OPENSEARCHDESCRIPTION_XML = "CONTENT_APPLICATION_OPENSEARCHDESCRIPTION_XML"
    CONTENT_TEXT_CACHE_MANIFEST = "CONTENT_TEXT_CACHE_MANIFEST"
    CONTENT_VIDEO3GPP = "CONTENT_VIDEO_3GPP"
    CONTENT_APPLICATION_ADOBE_ACSM = "CONTENT_APPLICATION_ADOBE_ACSM"
    CONTENT_MODEL_DWFX = "CONTENT_MODEL_DWFX"
    CONTENT_IMAGE_SVG_XML = "CONTENT_IMAGE_SVG_XML"
    CONTENT_APPLICATION_XHWP = "CONTENT_APPLICATION_XHWP"
    CONTENT_TEXT_XHWP = "CONTENT_TEXT_XHWP"
    CONTENT_APPLICATION_EPUB_ZIP = "CONTENT_APPLICATION_EPUB_ZIP"
    CONTENT_APPLICATION_X_WINDOWS_EXECUTABLE = "CONTENT_APPLICATION_X_WINDOWS_EXECUTABLE"
    CONTENT_APPLICATION_TEX_LATEX = "CONTENT_APPLICATION_TEX_LATEX"
    CONTENT_TEXT_TEX_LATEX = "CONTENT_TEXT_TEX_LATEX"
    CONTENT_APPLICATION_SAFEBROWSING_UPDATE = "CONTENT_APPLICATION_SAFEBROWSING_UPDATE"
    CONTENT_APPLICATION_SAFEBROWSING_CHUNK = "CONTENT_APPLICATION_SAFEBROWSING_CHUNK"
    CONTENT_APPLICATION_SAFEBROWSING_KEY = "CONTENT_APPLICATION_SAFEBROWSING_KEY"
    CONTENT_VIDEO_X_MS_ASF = "CONTENT_VIDEO_X_MS_ASF"
    CONTENT_APPLICATION_XBZIP = "CONTENT_APPLICATION_XBZIP"
    CONTENT_APPLICATION_OCTET_STREAM_COMPRESSIBLE = "CONTENT_APPLICATION_OCTET_STREAM_COMPRESSIBLE"
    CONTENT_IMAGE_X_ICON = "CONTENT_IMAGE_X_ICON"
    CONTENT_APPLICATION_ICS = "CONTENT_APPLICATION_ICS"
    CONTENT_IMAGE_WEBP = "CONTENT_IMAGE_WEBP"
    CONTENT_IMAGE_BMP = "CONTENT_IMAGE_BMP"
    CONTENT_FONT_TTF = "CONTENT_FONT_TTF"
    CONTENT_FONT_OTF = "CONTENT_FONT_OTF"
    CONTENT_FONT_WOFF = "CONTENT_FONT_WOFF"
    CONTENT_FONT_WOFF2 = "CONTENT_FONT_WOFF2"
    CONTENT_APPLICATION_CSP_REPORT = "CONTENT_APPLICATION_CSP_REPORT"
    CONTENT_VIDEO_MP2T = "CONTENT_VIDEO_MP2T"
    CONTENT_TEXT_X_VCALENDAR = "CONTENT_TEXT_X_VCALENDAR"
    CONTENT_FONT_EOT = "CONTENT_FONT_EOT"
    CONTENT_APPLICATION_XMPEG_URL = "CONTENT_APPLICATION_XMPEG_URL"
    CONTENT_APPLICATION_X_BROTLI_DICT_COMPRESSED = "CONTENT_APPLICATION_X_BROTLI_DICT_COMPRESSED"
    CONTENT_VIDEO_MP4 = "CONTENT_VIDEO_MP4"
    CONTENT_AUDIO_MP4 = "CONTENT_AUDIO_MP4"
    CONTENT_APPLICATION_MANIFEST_JSON = "CONTENT_APPLICATION_MANIFEST_JSON"
    CONTENT_APPLICATION_MS_TNEF = "CONTENT_APPLICATION_MS_TNEF"
    CONTENT_TEXT_EPUB_ZIP = "CONTENT_TEXT_EPUB_ZIP"
    CONTENT_APPLICATION_FB2XML = "CONTENT_APPLICATION_FB2_XML"
    CONTENT_TEXT_FB2XML = "CONTENT_TEXT_FB2_XML"
    CONTENT_APPLICATION_WASM = "CONTENT_APPLICATION_WASM"
    CONTENT_APPLICATION_GEO_JSON = "CONTENT_APPLICATION_GEO_JSON"
    CONTENT_TEXT_CSV = "CONTENT_TEXT_CSV"
    CONTENT_APPLICATION_XPROTOBUF = "CONTENT_APPLICATION_XPROTOBUF"
    CONTENT_VIDEO_WEBM = "CONTENT_VIDEO_WEBM"
    CONTENT_AUDIO_WEBM = "CONTENT_AUDIO_WEBM"
    CONTENT_TEXT_CONVERTED_XML = "CONTENT_TEXT_CONVERTED_XML"
    CONTENT_NUM_TYPES = "CONTENT_NUM_TYPES"

    def visit(
        self,
        content_first_type: typing.Callable[[], T_Result],
        content_google_error: typing.Callable[[], T_Result],
        content_google_empty: typing.Callable[[], T_Result],
        content_google_other: typing.Callable[[], T_Result],
        content_text_html: typing.Callable[[], T_Result],
        content_text_plain: typing.Callable[[], T_Result],
        content_application_postscript: typing.Callable[[], T_Result],
        content_application_pdf: typing.Callable[[], T_Result],
        content_text_wml: typing.Callable[[], T_Result],
        content_google_whitepage: typing.Callable[[], T_Result],
        content_text_hdml: typing.Callable[[], T_Result],
        content_text_pdf: typing.Callable[[], T_Result],
        content_google_usenet: typing.Callable[[], T_Result],
        content_image: typing.Callable[[], T_Result],
        content_image_thumbnail: typing.Callable[[], T_Result],
        content_audio_mp3: typing.Callable[[], T_Result],
        content_text_postscript: typing.Callable[[], T_Result],
        content_application_msword: typing.Callable[[], T_Result],
        content_text_msword: typing.Callable[[], T_Result],
        content_application_ms_powerpoint: typing.Callable[[], T_Result],
        content_text_ms_powerpoint: typing.Callable[[], T_Result],
        content_application_rtf: typing.Callable[[], T_Result],
        content_text_rtf: typing.Callable[[], T_Result],
        content_application_ms_excel: typing.Callable[[], T_Result],
        content_text_ms_excel: typing.Callable[[], T_Result],
        content_text_other: typing.Callable[[], T_Result],
        content_application_xshockwaveflash: typing.Callable[[], T_Result],
        content_text_xshockwaveflash: typing.Callable[[], T_Result],
        content_application_xgzip: typing.Callable[[], T_Result],
        content_image_jpeg: typing.Callable[[], T_Result],
        content_image_xdjvu: typing.Callable[[], T_Result],
        content_scan_attr: typing.Callable[[], T_Result],
        content_scan_fake_html: typing.Callable[[], T_Result],
        content_google_qeconomy: typing.Callable[[], T_Result],
        content_google_froogle_offer: typing.Callable[[], T_Result],
        content_google_dpl: typing.Callable[[], T_Result],
        content_google_yp: typing.Callable[[], T_Result],
        content_application_xml: typing.Callable[[], T_Result],
        content_google_ocean_metadata: typing.Callable[[], T_Result],
        content_google_localsearch: typing.Callable[[], T_Result],
        content_binary_other: typing.Callable[[], T_Result],
        content_application_atom_xml: typing.Callable[[], T_Result],
        content_application_rdf_xml: typing.Callable[[], T_Result],
        content_application_rss_xml: typing.Callable[[], T_Result],
        content_application_xhtml_xml: typing.Callable[[], T_Result],
        content_application_octet_stream: typing.Callable[[], T_Result],
        content_text_xml: typing.Callable[[], T_Result],
        content_google_ocean_doc: typing.Callable[[], T_Result],
        content_image_png: typing.Callable[[], T_Result],
        content_image_gif: typing.Callable[[], T_Result],
        content_image_tiff: typing.Callable[[], T_Result],
        content_application_zip_archive: typing.Callable[[], T_Result],
        content_text_zip_archive: typing.Callable[[], T_Result],
        content_application_xgzip_archive: typing.Callable[[], T_Result],
        content_text_xgzip_archive: typing.Callable[[], T_Result],
        content_application_xtar_archive: typing.Callable[[], T_Result],
        content_text_xtar_archive: typing.Callable[[], T_Result],
        content_application_xcompress_archive: typing.Callable[[], T_Result],
        content_text_xcompress_archive: typing.Callable[[], T_Result],
        content_application_wap_xhtml: typing.Callable[[], T_Result],
        content_application_xjavascript: typing.Callable[[], T_Result],
        content_application_javascript: typing.Callable[[], T_Result],
        content_application_ecmascript: typing.Callable[[], T_Result],
        content_text_javascript: typing.Callable[[], T_Result],
        content_text_ecmascript: typing.Callable[[], T_Result],
        content_application_kml: typing.Callable[[], T_Result],
        content_application_kmz_archive: typing.Callable[[], T_Result],
        content_text_kml: typing.Callable[[], T_Result],
        content_application_dwf: typing.Callable[[], T_Result],
        content_drawing_dwf: typing.Callable[[], T_Result],
        content_text_dwf: typing.Callable[[], T_Result],
        content_application_odf: typing.Callable[[], T_Result],
        content_text_odf: typing.Callable[[], T_Result],
        content_google_new: typing.Callable[[], T_Result],
        content_application_openxml_word: typing.Callable[[], T_Result],
        content_text_openxml_word: typing.Callable[[], T_Result],
        content_application_openxml_excel: typing.Callable[[], T_Result],
        content_text_openxml_excel: typing.Callable[[], T_Result],
        content_application_openxml_powerpoint: typing.Callable[[], T_Result],
        content_text_openxml_powerpoint: typing.Callable[[], T_Result],
        content_application_openxml: typing.Callable[[], T_Result],
        content_text_css: typing.Callable[[], T_Result],
        content_application_json: typing.Callable[[], T_Result],
        content_text_cross_domain_policy: typing.Callable[[], T_Result],
        content_application_gpx_xml: typing.Callable[[], T_Result],
        content_application_endnote_style: typing.Callable[[], T_Result],
        content_text_endnote_style: typing.Callable[[], T_Result],
        content_application_xprotobuffer: typing.Callable[[], T_Result],
        content_application_opensearchdescription_xml: typing.Callable[[], T_Result],
        content_text_cache_manifest: typing.Callable[[], T_Result],
        content_video3gpp: typing.Callable[[], T_Result],
        content_application_adobe_acsm: typing.Callable[[], T_Result],
        content_model_dwfx: typing.Callable[[], T_Result],
        content_image_svg_xml: typing.Callable[[], T_Result],
        content_application_xhwp: typing.Callable[[], T_Result],
        content_text_xhwp: typing.Callable[[], T_Result],
        content_application_epub_zip: typing.Callable[[], T_Result],
        content_application_x_windows_executable: typing.Callable[[], T_Result],
        content_application_tex_latex: typing.Callable[[], T_Result],
        content_text_tex_latex: typing.Callable[[], T_Result],
        content_application_safebrowsing_update: typing.Callable[[], T_Result],
        content_application_safebrowsing_chunk: typing.Callable[[], T_Result],
        content_application_safebrowsing_key: typing.Callable[[], T_Result],
        content_video_x_ms_asf: typing.Callable[[], T_Result],
        content_application_xbzip: typing.Callable[[], T_Result],
        content_application_octet_stream_compressible: typing.Callable[[], T_Result],
        content_image_x_icon: typing.Callable[[], T_Result],
        content_application_ics: typing.Callable[[], T_Result],
        content_image_webp: typing.Callable[[], T_Result],
        content_image_bmp: typing.Callable[[], T_Result],
        content_font_ttf: typing.Callable[[], T_Result],
        content_font_otf: typing.Callable[[], T_Result],
        content_font_woff: typing.Callable[[], T_Result],
        content_font_woff2: typing.Callable[[], T_Result],
        content_application_csp_report: typing.Callable[[], T_Result],
        content_video_mp2t: typing.Callable[[], T_Result],
        content_text_x_vcalendar: typing.Callable[[], T_Result],
        content_font_eot: typing.Callable[[], T_Result],
        content_application_xmpeg_url: typing.Callable[[], T_Result],
        content_application_x_brotli_dict_compressed: typing.Callable[[], T_Result],
        content_video_mp4: typing.Callable[[], T_Result],
        content_audio_mp4: typing.Callable[[], T_Result],
        content_application_manifest_json: typing.Callable[[], T_Result],
        content_application_ms_tnef: typing.Callable[[], T_Result],
        content_text_epub_zip: typing.Callable[[], T_Result],
        content_application_fb2xml: typing.Callable[[], T_Result],
        content_text_fb2xml: typing.Callable[[], T_Result],
        content_application_wasm: typing.Callable[[], T_Result],
        content_application_geo_json: typing.Callable[[], T_Result],
        content_text_csv: typing.Callable[[], T_Result],
        content_application_xprotobuf: typing.Callable[[], T_Result],
        content_video_webm: typing.Callable[[], T_Result],
        content_audio_webm: typing.Callable[[], T_Result],
        content_text_converted_xml: typing.Callable[[], T_Result],
        content_num_types: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_FIRST_TYPE:
            return content_first_type()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_GOOGLE_ERROR:
            return content_google_error()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_GOOGLE_EMPTY:
            return content_google_empty()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_GOOGLE_OTHER:
            return content_google_other()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_HTML:
            return content_text_html()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_PLAIN:
            return content_text_plain()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_POSTSCRIPT:
            return content_application_postscript()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_PDF:
            return content_application_pdf()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_WML:
            return content_text_wml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_GOOGLE_WHITEPAGE:
            return content_google_whitepage()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_HDML:
            return content_text_hdml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_PDF:
            return content_text_pdf()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_GOOGLE_USENET:
            return content_google_usenet()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_IMAGE:
            return content_image()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_IMAGE_THUMBNAIL:
            return content_image_thumbnail()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_AUDIO_MP3:
            return content_audio_mp3()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_POSTSCRIPT:
            return content_text_postscript()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_MSWORD:
            return content_application_msword()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_MSWORD:
            return content_text_msword()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_MS_POWERPOINT:
            return content_application_ms_powerpoint()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_MS_POWERPOINT:
            return content_text_ms_powerpoint()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_RTF:
            return content_application_rtf()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_RTF:
            return content_text_rtf()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_MS_EXCEL:
            return content_application_ms_excel()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_MS_EXCEL:
            return content_text_ms_excel()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_OTHER:
            return content_text_other()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_XSHOCKWAVEFLASH:
            return content_application_xshockwaveflash()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_XSHOCKWAVEFLASH:
            return content_text_xshockwaveflash()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_XGZIP:
            return content_application_xgzip()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_IMAGE_JPEG:
            return content_image_jpeg()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_IMAGE_XDJVU:
            return content_image_xdjvu()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_SCAN_ATTR:
            return content_scan_attr()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_SCAN_FAKE_HTML:
            return content_scan_fake_html()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_GOOGLE_QECONOMY:
            return content_google_qeconomy()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_GOOGLE_FROOGLE_OFFER:
            return content_google_froogle_offer()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_GOOGLE_DPL:
            return content_google_dpl()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_GOOGLE_YP:
            return content_google_yp()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_XML:
            return content_application_xml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_GOOGLE_OCEAN_METADATA:
            return content_google_ocean_metadata()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_GOOGLE_LOCALSEARCH:
            return content_google_localsearch()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_BINARY_OTHER:
            return content_binary_other()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_ATOM_XML:
            return content_application_atom_xml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_RDF_XML:
            return content_application_rdf_xml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_RSS_XML:
            return content_application_rss_xml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_XHTML_XML:
            return content_application_xhtml_xml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_OCTET_STREAM:
            return content_application_octet_stream()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_XML:
            return content_text_xml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_GOOGLE_OCEAN_DOC:
            return content_google_ocean_doc()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_IMAGE_PNG:
            return content_image_png()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_IMAGE_GIF:
            return content_image_gif()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_IMAGE_TIFF:
            return content_image_tiff()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_ZIP_ARCHIVE:
            return content_application_zip_archive()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_ZIP_ARCHIVE:
            return content_text_zip_archive()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_XGZIP_ARCHIVE:
            return content_application_xgzip_archive()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_XGZIP_ARCHIVE:
            return content_text_xgzip_archive()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_XTAR_ARCHIVE:
            return content_application_xtar_archive()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_XTAR_ARCHIVE:
            return content_text_xtar_archive()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_XCOMPRESS_ARCHIVE:
            return content_application_xcompress_archive()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_XCOMPRESS_ARCHIVE:
            return content_text_xcompress_archive()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_WAP_XHTML:
            return content_application_wap_xhtml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_XJAVASCRIPT:
            return content_application_xjavascript()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_JAVASCRIPT:
            return content_application_javascript()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_ECMASCRIPT:
            return content_application_ecmascript()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_JAVASCRIPT:
            return content_text_javascript()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_ECMASCRIPT:
            return content_text_ecmascript()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_KML:
            return content_application_kml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_KMZ_ARCHIVE:
            return content_application_kmz_archive()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_KML:
            return content_text_kml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_DWF:
            return content_application_dwf()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_DRAWING_DWF:
            return content_drawing_dwf()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_DWF:
            return content_text_dwf()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_ODF:
            return content_application_odf()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_ODF:
            return content_text_odf()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_GOOGLE_NEW:
            return content_google_new()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_OPENXML_WORD:
            return content_application_openxml_word()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_OPENXML_WORD:
            return content_text_openxml_word()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_OPENXML_EXCEL:
            return content_application_openxml_excel()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_OPENXML_EXCEL:
            return content_text_openxml_excel()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_OPENXML_POWERPOINT:
            return content_application_openxml_powerpoint()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_OPENXML_POWERPOINT:
            return content_text_openxml_powerpoint()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_OPENXML:
            return content_application_openxml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_CSS:
            return content_text_css()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_JSON:
            return content_application_json()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_CROSS_DOMAIN_POLICY:
            return content_text_cross_domain_policy()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_GPX_XML:
            return content_application_gpx_xml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_ENDNOTE_STYLE:
            return content_application_endnote_style()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_ENDNOTE_STYLE:
            return content_text_endnote_style()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_XPROTOBUFFER:
            return content_application_xprotobuffer()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_OPENSEARCHDESCRIPTION_XML:
            return content_application_opensearchdescription_xml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_CACHE_MANIFEST:
            return content_text_cache_manifest()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_VIDEO3GPP:
            return content_video3gpp()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_ADOBE_ACSM:
            return content_application_adobe_acsm()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_MODEL_DWFX:
            return content_model_dwfx()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_IMAGE_SVG_XML:
            return content_image_svg_xml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_XHWP:
            return content_application_xhwp()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_XHWP:
            return content_text_xhwp()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_EPUB_ZIP:
            return content_application_epub_zip()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_X_WINDOWS_EXECUTABLE:
            return content_application_x_windows_executable()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_TEX_LATEX:
            return content_application_tex_latex()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_TEX_LATEX:
            return content_text_tex_latex()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_SAFEBROWSING_UPDATE:
            return content_application_safebrowsing_update()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_SAFEBROWSING_CHUNK:
            return content_application_safebrowsing_chunk()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_SAFEBROWSING_KEY:
            return content_application_safebrowsing_key()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_VIDEO_X_MS_ASF:
            return content_video_x_ms_asf()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_XBZIP:
            return content_application_xbzip()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_OCTET_STREAM_COMPRESSIBLE:
            return content_application_octet_stream_compressible()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_IMAGE_X_ICON:
            return content_image_x_icon()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_ICS:
            return content_application_ics()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_IMAGE_WEBP:
            return content_image_webp()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_IMAGE_BMP:
            return content_image_bmp()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_FONT_TTF:
            return content_font_ttf()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_FONT_OTF:
            return content_font_otf()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_FONT_WOFF:
            return content_font_woff()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_FONT_WOFF2:
            return content_font_woff2()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_CSP_REPORT:
            return content_application_csp_report()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_VIDEO_MP2T:
            return content_video_mp2t()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_X_VCALENDAR:
            return content_text_x_vcalendar()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_FONT_EOT:
            return content_font_eot()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_XMPEG_URL:
            return content_application_xmpeg_url()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_X_BROTLI_DICT_COMPRESSED:
            return content_application_x_brotli_dict_compressed()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_VIDEO_MP4:
            return content_video_mp4()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_AUDIO_MP4:
            return content_audio_mp4()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_MANIFEST_JSON:
            return content_application_manifest_json()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_MS_TNEF:
            return content_application_ms_tnef()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_EPUB_ZIP:
            return content_text_epub_zip()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_FB2XML:
            return content_application_fb2xml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_FB2XML:
            return content_text_fb2xml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_WASM:
            return content_application_wasm()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_GEO_JSON:
            return content_application_geo_json()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_CSV:
            return content_text_csv()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_APPLICATION_XPROTOBUF:
            return content_application_xprotobuf()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_VIDEO_WEBM:
            return content_video_webm()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_AUDIO_WEBM:
            return content_audio_webm()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_TEXT_CONVERTED_XML:
            return content_text_converted_xml()
        if self is TrawlerFetchReplyDataProtocolResponseContentType.CONTENT_NUM_TYPES:
            return content_num_types()
