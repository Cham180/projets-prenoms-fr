from __future__ import annotations

import io
import zipfile
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# Source officielle du fichier national des prénoms, édition 2026 (naissances 1900-2025).
DATA_URL = "https://www.insee.fr/fr/statistiques/fichier/8595130/prenoms-2025-nat_csv.zip"
DATA_DIR = Path(__file__).parent / "data"
LOCAL_CSV = DATA_DIR / "prenoms-2025-nat.csv"

st.set_page_config(
    page_title="Les prénoms en France",
    page_icon="📊",
    layout="wide",
)


@st.cache_data(show_spinner="Chargement des données de l'INSEE…")
def load_official_data() -> pd.DataFrame:
    """Télécharge et lit le fichier national de l'INSEE."""
    import requests

    response = requests.get(DATA_URL, timeout=90)
    response.raise_for_status()
    content = response.content

    if zipfile.is_zipfile(io.BytesIO(content)):
        with zipfile.ZipFile(io.BytesIO(content)) as archive:
            csv_files = [name for name in archive.namelist() if name.lower().endswith(".csv")]
            if not csv_files:
                raise ValueError("Aucun fichier CSV n'a été trouvé dans l'archive INSEE.")
            # Le fichier national est l'archive utilisée ici ; on prend le premier CSV.
            with archive.open(csv_files[0]) as csv_file:
                raw = csv_file.read()
    else:
        raw = content

    try:
        frame = pd.read_csv(io.BytesIO(raw), sep=";", dtype=str, encoding="utf-8-sig")
        if len(frame.columns) == 1:
            frame = pd.read_csv(io.BytesIO(raw), sep=None, engine="python", dtype=str, encoding="utf-8-sig")
    except UnicodeDecodeError:
        frame = pd.read_csv(io.BytesIO(raw), sep=";", dtype=str, encoding="latin-1")

    return prepare_data(frame)


def prepare_data(frame: pd.DataFrame) -> pd.DataFrame:
    """Harmonise les noms de colonnes et prépare les variables utiles."""
    frame = frame.copy()
    frame.columns = [str(column).strip().upper() for column in frame.columns]

    # Quelques éditions anciennes peuvent utiliser des noms légèrement différents.
    aliases = {
        "ANNEE": "PERIODE",
        "ANNÉE": "PERIODE",
        "NOMBRE": "VALEUR",
        "EFFECTIF": "VALEUR",
    }
    frame = frame.rename(columns=aliases)

    required = {"SEXE", "PRENOM", "PERIODE", "VALEUR"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(
            "Colonnes absentes du fichier : " + ", ".join(sorted(missing))
            + ". Vérifie que tu as téléchargé le fichier national récent de l'INSEE."
        )

    frame["PRENOM"] = frame["PRENOM"].astype(str).str.strip().str.upper()
    frame["SEXE"] = frame["SEXE"].astype(str).str.strip()
    frame["PERIODE"] = pd.to_numeric(frame["PERIODE"], errors="coerce")
    frame["VALEUR"] = pd.to_numeric(frame["VALEUR"], errors="coerce")
    frame = frame.dropna(subset=["PERIODE", "VALEUR", "PRENOM"])
    frame["PERIODE"] = frame["PERIODE"].astype(int)
    frame = frame[frame["PERIODE"].between(1900, 2025)]
    frame = frame[frame["VALEUR"] >= 0]
    frame["SEXE_LIBELLE"] = frame["SEXE"].map({"1": "Garçons", "2": "Filles"})
    frame = frame.dropna(subset=["SEXE_LIBELLE"])

    return frame[["SEXE", "SEXE_LIBELLE", "PRENOM", "PERIODE", "VALEUR"]].copy()


def load_uploaded_csv(uploaded_file) -> pd.DataFrame:
    raw = uploaded_file.getvalue()
    try:
        frame = pd.read_csv(io.BytesIO(raw), sep=";", dtype=str, encoding="utf-8-sig")
        if len(frame.columns) == 1:
            frame = pd.read_csv(io.BytesIO(raw), sep=None, engine="python", dtype=str, encoding="utf-8-sig")
    except UnicodeDecodeError:
        frame = pd.read_csv(io.BytesIO(raw), sep=";", dtype=str, encoding="latin-1")
    return prepare_data(frame)


st.title("Les prénoms en France depuis 1900")
st.write(
    "Comment les prénoms donnés aux enfants ont-ils évolué au fil des générations ? "
    "Ce tableau de bord permet de suivre quelques prénoms dans le temps et de regarder "
    "les prénoms les plus attribués pour une année donnée."
)
st.caption("Données nationales de l'INSEE · Naissances de 1900 à 2025 · Effectifs arrondis au multiple de 5")

with st.sidebar:
    st.header("Filtres")
    uploaded = st.file_uploader("Importer le CSV national INSEE (facultatif)", type=["csv"])

try:
    data = load_uploaded_csv(uploaded) if uploaded is not None else load_official_data()
except Exception as error:
    st.error("Je n'arrive pas à charger automatiquement le fichier de l'INSEE.")
    st.write("Tu peux télécharger le fichier national depuis le site de l'INSEE puis l'importer dans le panneau de gauche.")
    st.link_button("Ouvrir la page officielle de l'INSEE", "https://www.insee.fr/fr/statistiques/8595130")
    with st.expander("Détail de l'erreur"):
        st.code(str(error))
    st.stop()

with st.sidebar:
    sex_choice = st.selectbox("Sexe", ["Tous", "Filles", "Garçons"], index=0)
    if sex_choice == "Filles":
        filtered_sex = data[data["SEXE_LIBELLE"] == "Filles"]
    elif sex_choice == "Garçons":
        filtered_sex = data[data["SEXE_LIBELLE"] == "Garçons"]
    else:
        filtered_sex = data

    min_year = int(filtered_sex["PERIODE"].min())
    max_year = int(filtered_sex["PERIODE"].max())
    years = st.slider("Période étudiée", min_value=min_year, max_value=max_year, value=(max(1900, min_year), max_year))
    year_for_ranking = st.selectbox("Année du classement", list(range(years[0], years[1] + 1)), index=years[1] - years[0])

period_data = filtered_sex[filtered_sex["PERIODE"].between(years[0], years[1])].copy()

# Palette stable : un prénom conserve la même couleur dans les deux graphiques.
palette = px.colors.qualitative.Safe
all_names = sorted(period_data["PRENOM"].dropna().unique().tolist())
def color_for_name(name: str) -> str:
    return palette[all_names.index(name) % len(palette)]

preferred_names = [name for name in ["EMMA", "JADE", "LOUISE"] if name in all_names]
default_names = preferred_names if preferred_names else all_names[:3]

with st.sidebar:
    selected_names = st.multiselect(
        "Prénoms à comparer",
        options=all_names,
        default=default_names,
        help="Choisis un ou plusieurs prénoms pour suivre leur évolution.",
    )

st.divider()

# Indicateurs calculés uniquement sur les filtres choisis.
ranking_data = filtered_sex[filtered_sex["PERIODE"] == year_for_ranking]
ranking = (
    ranking_data.groupby("PRENOM", as_index=False)["VALEUR"].sum()
    .sort_values("VALEUR", ascending=False)
)
if not ranking.empty:
    leading_name = ranking.iloc[0]["PRENOM"]
    leading_value = int(ranking.iloc[0]["VALEUR"])
else:
    leading_name, leading_value = "Non disponible", 0

selected_data = period_data[period_data["PRENOM"].isin(selected_names)]
total_selected = int(selected_data["VALEUR"].sum()) if not selected_data.empty else 0
peak_row = selected_data.loc[selected_data["VALEUR"].idxmax()] if not selected_data.empty else None

metric1, metric2, metric3 = st.columns(3)
metric1.metric(f"Prénom le plus donné en {year_for_ranking}", leading_name)
metric2.metric("Effectif de ce prénom", f"{leading_value:,}".replace(",", " "))
metric3.metric("Naissances des prénoms sélectionnés", f"{total_selected:,}".replace(",", " "))

st.subheader("1. Évolution des prénoms sélectionnés")
if selected_names:
    trend = (
        selected_data.groupby(["PERIODE", "PRENOM"], as_index=False)["VALEUR"].sum()
        .sort_values("PERIODE")
    )
    fig_trend = px.line(
        trend,
        x="PERIODE",
        y="VALEUR",
        color="PRENOM",
        color_discrete_map={name: color_for_name(name) for name in selected_names},
        markers=False,
        labels={"PERIODE": "Année de naissance", "VALEUR": "Nombre d'attributions", "PRENOM": "Prénom"},
    )
    fig_trend.update_layout(
        height=420,
        margin=dict(l=20, r=20, t=25, b=20),
        legend_title_text="Prénom",
        xaxis=dict(dtick=10, showgrid=False),
        yaxis=dict(rangemode="tozero", gridcolor="#E8E8E8"),
    )
    st.plotly_chart(fig_trend, use_container_width=True)
    st.caption("Les effectifs correspondent aux naissances enregistrées pour chaque prénom et sont arrondis par l'INSEE au multiple de 5.")
else:
    st.info("Sélectionne au moins un prénom dans le panneau de gauche pour afficher son évolution.")

st.subheader(f"2. Les 10 prénoms les plus donnés en {year_for_ranking}")
top10 = ranking.head(10).sort_values("VALEUR", ascending=True)
if not top10.empty:
    fig_top = px.bar(
        top10,
        x="VALEUR",
        y="PRENOM",
        orientation="h",
        color="PRENOM",
        color_discrete_map={name: color_for_name(name) for name in top10["PRENOM"]},
        labels={"VALEUR": "Nombre d'attributions", "PRENOM": "Prénom"},
    )
    fig_top.update_layout(
        height=420,
        showlegend=False,
        margin=dict(l=20, r=20, t=20, b=20),
        xaxis=dict(rangemode="tozero", gridcolor="#E8E8E8"),
        yaxis=dict(title=None),
    )
    st.plotly_chart(fig_top, use_container_width=True)
else:
    st.info("Aucune donnée disponible pour cette année et ces filtres.")

if peak_row is not None:
    peak_name = str(peak_row["PRENOM"])
    peak_year = int(peak_row["PERIODE"])
    peak_count = int(peak_row["VALEUR"])
    st.info(
        f"Dans la sélection actuelle, le maximum observé concerne **{peak_name}** en **{peak_year}**, "
        f"avec environ **{peak_count:,} attributions** (valeur arrondie par l'INSEE). "
        "Ce résultat dépend des prénoms et de la période choisis dans les filtres.".replace(",", " ")
    )

with st.expander("À propos des données et de leurs limites"):
    st.write(
        "Le fichier recense les prénoms attribués aux enfants nés en France, et non les personnes "
        "vivantes aujourd'hui. Les effectifs diffusés sont arrondis au multiple de 5. Les données "
        "antérieures à 2012 ne couvrent pas Mayotte. Il faut donc garder ces précautions en tête "
        "lorsqu'on compare les années et les effectifs."
    )
    st.markdown("Source : [INSEE – Fichier des prénoms](https://www.insee.fr/fr/statistiques/8595130).")

st.caption("Projet réalisé avec Python, Streamlit, Pandas et Plotly.")
