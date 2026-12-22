#!/usr/bin/env python3
"""Baut vorlage.pptx (Minimal-Design) aus der Pandoc-Standardvorlage.

Aufruf: python3 admin/vorlage_bauen.py <pandoc-reference.pptx> <vorlage.pptx>
Die Standardvorlage liefert: pandoc -o ref.pptx --print-default-data-file reference.pptx
"""
import re
import shutil
import sys
import tempfile
import zipfile
import os

AKZENT = "1F3A5F"
KONTRAST = "C8553D"
TEXT = "222222"
GRAU = "6B7280"
LINIE = "D0D4D9"
SCHRIFT = "Arial"
EMU = 914400


def emu(zoll):
    return str(int(round(zoll * EMU)))


def setze_xfrm(xml, ph_muster, x, y, w, h):
    """Setzt Position und Groesse des Platzhalters, dessen <p:ph .../> auf ph_muster passt."""
    def ersetze(m):
        sp = m.group(0)
        if not re.search(ph_muster, sp):
            return sp
        xfrm = '<a:xfrm><a:off x="%s" y="%s"/><a:ext cx="%s" cy="%s"/></a:xfrm>' % (
            emu(x), emu(y), emu(w), emu(h))
        if '<a:xfrm>' in sp:
            return re.sub(r'<a:xfrm>.*?</a:xfrm>', xfrm, sp, count=1, flags=re.S)
        return sp.replace('<p:spPr/>', '<p:spPr>%s</p:spPr>' % xfrm, 1)
    return re.sub(r'<p:sp>.*?</p:sp>', ersetze, xml, flags=re.S)


def akzentbalken(sid):
    return ('<p:sp><p:nvSpPr><p:cNvPr id="%d" name="Akzent"/><p:cNvSpPr/><p:nvPr userDrawn="1"/></p:nvSpPr>'
            '<p:spPr><a:xfrm><a:off x="%s" y="%s"/><a:ext cx="%s" cy="%s"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            '<a:solidFill><a:schemeClr val="accent2"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr>'
            '<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="de-DE"/></a:p></p:txBody></p:sp>'
            % (sid, emu(0.5), emu(1.0), emu(0.45), emu(0.035)))


TABELLENSTIL = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    '<a:tblStyleLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
    'def="{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}">'
    '<a:tblStyle styleId="{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}" styleName="Minimal">'
    '<a:wholeTbl><a:tcTxStyle><a:fontRef idx="minor"><a:prstClr val="black"/></a:fontRef>'
    '<a:schemeClr val="dk1"/></a:tcTxStyle><a:tcStyle><a:tcBdr>'
    '<a:left><a:ln><a:noFill/></a:ln></a:left><a:right><a:ln><a:noFill/></a:ln></a:right>'
    '<a:top><a:ln><a:noFill/></a:ln></a:top>'
    '<a:bottom><a:ln w="6350"><a:solidFill><a:srgbClr val="%(l)s"/></a:solidFill></a:ln></a:bottom>'
    '<a:insideH><a:ln w="6350"><a:solidFill><a:srgbClr val="%(l)s"/></a:solidFill></a:ln></a:insideH>'
    '<a:insideV><a:ln><a:noFill/></a:ln></a:insideV></a:tcBdr><a:fill><a:noFill/></a:fill></a:tcStyle></a:wholeTbl>'
    '<a:firstRow><a:tcTxStyle b="on"><a:fontRef idx="minor"><a:prstClr val="black"/></a:fontRef>'
    '<a:schemeClr val="accent1"/></a:tcTxStyle><a:tcStyle><a:tcBdr>'
    '<a:bottom><a:ln w="19050"><a:solidFill><a:schemeClr val="accent1"/></a:solidFill></a:ln></a:bottom>'
    '</a:tcBdr><a:fill><a:noFill/></a:fill></a:tcStyle></a:firstRow>'
    '</a:tblStyle></a:tblStyleLst>' % {"l": LINIE})


def main(quelle, ziel):
    arbeit = tempfile.mkdtemp()
    with zipfile.ZipFile(quelle) as z:
        namen = z.namelist()
        z.extractall(arbeit)

    def lies(n):
        with open(os.path.join(arbeit, n), encoding="utf-8") as fh:
            return fh.read()

    def schreibe(n, s):
        with open(os.path.join(arbeit, n), "w", encoding="utf-8") as fh:
            fh.write(s)

    # Farben und Schrift
    t = lies("ppt/theme/theme1.xml")
    t = re.sub(r'<a:dk1>.*?</a:dk1>', '<a:dk1><a:srgbClr val="%s"/></a:dk1>' % TEXT, t)
    t = re.sub(r'<a:dk2>.*?</a:dk2>', '<a:dk2><a:srgbClr val="%s"/></a:dk2>' % AKZENT, t)
    t = re.sub(r'<a:accent1>.*?</a:accent1>', '<a:accent1><a:srgbClr val="%s"/></a:accent1>' % AKZENT, t)
    t = re.sub(r'<a:accent2>.*?</a:accent2>', '<a:accent2><a:srgbClr val="%s"/></a:accent2>' % KONTRAST, t)
    t = re.sub(r'<a:hlink>.*?</a:hlink>', '<a:hlink><a:srgbClr val="%s"/></a:hlink>' % AKZENT, t)
    t = re.sub(r'(<a:(?:majorFont|minorFont)><a:latin typeface=")[^"]*"', r'\1%s"' % SCHRIFT, t)
    schreibe("ppt/theme/theme1.xml", t)

    # Master: Titel links, fett, kleiner; Text kleiner
    m = lies("ppt/slideMasters/slideMaster1.xml")
    a, b = m.index("<p:titleStyle>"), m.index("</p:titleStyle>")
    titel = m[a:b].replace('algn="ctr"', 'algn="l"').replace('sz="3300"', 'sz="2400" b="1"')
    m = m[:a] + titel + m[b:]
    a, b = m.index("<p:bodyStyle>"), m.index("</p:bodyStyle>")
    body = m[a:b]
    for alt, neu in (("2400", "1600"), ("2100", "1400"), ("1800", "1300"), ("1500", "1200")):
        body = body.replace('sz="%s"' % alt, 'sz="%s"' % neu)
    body = body.replace('<a:spcPct val="20000"/>', '<a:spcPct val="35000"/>')
    body = re.sub(r'(<a:lvl1pPr marL=")342900(" indent=")-342900', r'\g<1>228600\g<2>-228600', body)
    body = re.sub(r'(<a:lvl2pPr marL=")685800(" indent=")-342900', r'\g<1>457200\g<2>-228600', body)
    body = re.sub(r'(<a:lvl3pPr marL=")1028700(" indent=")-342900', r'\g<1>685800\g<2>-228600', body)
    m = m[:a] + body + m[b:]
    m = setze_xfrm(m, r'<p:ph type="title"', 0.5, 0.28, 9.0, 0.68)
    m = setze_xfrm(m, r'<p:ph type="body"', 0.5, 1.22, 9.0, 3.85)
    # Titel unten im Kasten verankern, damit ein- und zweizeilige Titel auf dem Balken sitzen
    m = re.sub(r'(<p:ph type="title"/></p:nvPr></p:nvSpPr><p:spPr>.*?</p:spPr><p:txBody><a:bodyPr[^>]*?)anchor="ctr"',
               r'\1anchor="b"', m, count=1, flags=re.S)
    schreibe("ppt/slideMasters/slideMaster1.xml", m)

    # Layouts
    for n in namen:
        if not re.match(r"ppt/slideLayouts/slideLayout\d+\.xml$", n):
            continue
        s = lies(n)
        name = re.search(r'<p:cSld name="([^"]*)"', s).group(1)
        if name == "Title Slide":
            s = setze_xfrm(s, r'type="ctrTitle"', 0.75, 1.55, 8.5, 1.3)
            s = setze_xfrm(s, r'type="subTitle"', 0.75, 3.0, 8.5, 1.2)
            s = s.replace('<a:bodyPr/><a:lstStyle/>',
                          '<a:bodyPr anchor="b"/><a:lstStyle><a:lvl1pPr algn="l"><a:defRPr sz="3200" b="1">'
                          '<a:solidFill><a:schemeClr val="accent1"/></a:solidFill></a:defRPr></a:lvl1pPr></a:lstStyle>', 1)
            s = s.replace('algn="ctr"', 'algn="l"')
            s = s.replace('<a:lvl1pPr marL="0" indent="0" algn="l"><a:buNone/><a:defRPr>',
                          '<a:lvl1pPr marL="0" indent="0" algn="l"><a:buNone/><a:defRPr sz="1600">', 1)
        elif name == "Section Header":
            s = s.replace('<a:defRPr sz="3000" b="1" cap="all"/>',
                          '<a:defRPr sz="3000" b="1"><a:solidFill><a:schemeClr val="accent1"/></a:solidFill></a:defRPr>')
            s = setze_xfrm(s, r'<p:ph type="title"', 0.75, 1.9, 8.5, 1.3)
            s = setze_xfrm(s, r'<p:ph type="body"', 0.75, 3.3, 8.5, 1.0)
            s = s.replace('<a:bodyPr anchor="t"/>', '<a:bodyPr anchor="b"/>', 1)
            s = s.replace('<a:bodyPr anchor="b"/><a:lstStyle><a:lvl1pPr marL="0"', '<a:bodyPr anchor="t"/><a:lstStyle><a:lvl1pPr marL="0"', 1)
        else:
            if name in ("Title and Content", "Title Only", "Title and Vertical Text"):
                s = setze_xfrm(s, r'<p:ph type="title"', 0.5, 0.28, 9.0, 0.68)
                s = setze_xfrm(s, r'<p:ph (?:type="body" (?:orient="vert" )?)?idx="1"', 0.5, 1.22, 9.0, 3.85)
            elif name == "Two Content":
                # gleiche Schriftgroessen wie auf einspaltigen Folien
                for alt, neu in (("2100", "1600"), ("1800", "1400"), ("1500", "1300"), ("1350", "1200")):
                    s = s.replace('sz="%s"' % alt, 'sz="%s"' % neu)
                s = setze_xfrm(s, r'<p:ph type="title"', 0.5, 0.28, 9.0, 0.68)
                s = setze_xfrm(s, r'idx="1"', 0.5, 1.22, 4.35, 3.85)
                s = setze_xfrm(s, r'idx="2"', 5.15, 1.22, 4.35, 3.85)
            elif name == "Comparison":
                s = setze_xfrm(s, r'<p:ph type="title"', 0.5, 0.28, 9.0, 0.68)
            if name in ("Title and Content", "Title Only", "Two Content", "Comparison"):
                s = s.replace("</p:spTree>", akzentbalken(90) + "</p:spTree>", 1)
        schreibe(n, s)

    # Tabellen und Bildunterschriften: kleinere Grundschrift, schlichter Tabellenstil
    p = lies("ppt/presentation.xml")
    a, b = p.index("<p:defaultTextStyle>"), p.index("</p:defaultTextStyle>")
    p = p[:a] + p[a:b].replace('sz="1800"', 'sz="1300"') + p[b:]
    schreibe("ppt/presentation.xml", p)
    schreibe("ppt/tableStyles.xml", TABELLENSTIL)

    with zipfile.ZipFile(ziel, "w", zipfile.ZIP_DEFLATED) as z:
        for n in namen:
            z.write(os.path.join(arbeit, n), n)
    shutil.rmtree(arbeit)
    print("geschrieben:", ziel)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
