from types import MappingProxyType
import re


def mkReTag(*args: str):
    arr: list[str] = []
    for a in map(str.strip, args):
        if a:
            arr.append(r"[\-\s_]*".join(a.split()))
    r = r"^\s*(" + "|".join(arr) + r")\s*$"
    return re.compile(r, flags=re.I)


TAGS = MappingProxyType({
    "CSO La Rosa": mkReTag(
        "CSO La Rosa", "La Rosa",
    ),
    "La Villana": mkReTag(
        "La Villana",
    ),
    "Asesoría abierta": mkReTag(
        r"Asesor[ií]a abierta",
    ),
    "Cinefórum": mkReTag(
        r"Cine f[óo]rum"
        r"Video F[oó]rum"
    ),
    "Huelga 11N": mkReTag(
        r"Huelga 11 N",
    ),
    "Taller cocina vegana": mkReTag(
        "taller cocina vegana",
    ),
    "CS La Brecha": mkReTag(
        "CS La Brecha",
        "La Brecha"
    ),
    "Sanidad pública": mkReTag(
        r"Sanidad P[úu]blica"
    ),
    "CSOA La Enredadera": mkReTag(
        r"CSOA La Enredadera"
    ),
    "Swing de barrio": mkReTag(
        r"Swing De Barrio"
    ),
    "Baile social": mkReTag(
        r"Baile Social"
    ),
    "Rebelión o Extinción": mkReTag(
        r"Rebeli[oó]n o Extinci[oó]n"
    ),
    "La Farma": mkReTag(
        r"Arranca La Farma",
        r"La Farma",
    ),
    "Templo Afro": mkReTag(
        r"Templo Afro"
    ),
    "Presentación libro": mkReTag(
        r"Presentaci[oó]n( de)? Libro",
    ),
    "Ocio Libre": mkReTag(
        r"OcioLibre"
    ),
    "Club de lectura": mkReTag(
        r"(Club|Grupo) de lectura",
    ),
    "Sindicato de inquilinas": mkReTag(
        r"Sindicato De Inquilinas"
    ),
    "Es la EKO": mkReTag(
        r"ES LA EKO",
        r"EKO",
        r"eko carabanchel"
    ),
    "Espacio de igualdad": mkReTag(
        r"Espacio de Igualdad"
    ),
    "No a la tala": mkReTag(
        r"NO a la Tala"
    ),
    "No recortes en Madrid en igualdad": mkReTag(
        r"NO recortes En Madrid en Igualdad"
    )
})
