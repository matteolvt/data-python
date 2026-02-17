# ============================================================================
# Dataset : Lamborghini : Ventes mondiales par modèle, région, couleur et type de carburant
# ============================================================================

import pandas as pd
import plotly.express as px

print("Chargement des données en cours...")
df = pd.read_csv('lamborghini_sales_2020_2025.csv')
print("✅ Données chargées et préparées.")
print(f"📊 {len(df)} lignes, {len(df.columns)} colonnes\n")


# ============================================================================
# AFFICHAGE ET FILTRAGE SIMPLE
# ============================================================================

print("=" * 80)
print("NIVEAU 1 : AFFICHAGE ET FILTRAGE SIMPLE")
print("=" * 80)

# 1. Afficher toutes les colonnes du dataset
print("\n1. Afficher toutes les colonnes disponibles")
print(df.columns.tolist())

# 2. Afficher tous les modèles disponibles
print("\n2. Afficher tous les modèles uniques")
print(df['Model'].unique())

# 3. Afficher toutes les années
print("\n3. Afficher toutes les années disponibles")
print(sorted(df['Year'].unique()))

# 4. Afficher toutes les régions
print("\n4. Afficher toutes les régions")
print(df['Region'].unique())

# 5. Afficher toutes les couleurs disponibles
print("\n5. Afficher toutes les couleurs disponibles")
print(df['Color'].unique())

# 6. Afficher les types de carburant
print("\n6. Afficher les types de carburant")
print(df['Fuel Type'].unique())


# ============================================================================
# REQUÊTES CIBLÉES (FILTRAGE AVEC CONDITIONS)
# ============================================================================

print("\n" + "=" * 80)
print("NIVEAU 2 : REQUÊTES CIBLÉES")
print("=" * 80)

# 1. Quel est le volume de ventes de l'Urus en 2022 ?
print("\n1. Volume de ventes de l'Urus en 2022")
result = df[(df['Model'] == 'Urus') & (df['Year'] == 2022)]['Sales Volume'].sum()
print(f"Réponse : {result:,} unités vendues")

# 2. Quel est le prix de base du Revuelto ?
print("\n2. Prix de base du Revuelto")
prix_revuelto = df[df['Model'] == 'Revuelto']['Base Price (USD)'].unique()
print(f"Réponse : {[f'${p:,}' for p in sorted(prix_revuelto)]}")

# 3. Combien d'unités de l'Aventador ont été vendues en EMEA en 2021 ?
print("\n3. Ventes Aventador en EMEA en 2021")
aventador_emea_2021 = df[
    (df['Model'] == 'Aventador') &
    (df['Region'] == 'EMEA') &
    (df['Year'] == 2021)
]['Sales Volume'].sum()
print(f"Réponse : {aventador_emea_2021:,} unités")

# 4. Quels modèles sont disponibles en motorisation Hybride ?
print("\n4. Modèles disponibles en motorisation Hybride")
modeles_hybrid = df[df['Fuel Type'] == 'Hybrid']['Model'].unique()
print(f"Réponse : {list(modeles_hybrid)}")

# 5. Quel est le volume total vendu en Americas en 2023 ?
print("\n5. Volume total vendu en Americas en 2023")
americas_2023 = df[(df['Region'] == 'Americas') & (df['Year'] == 2023)]['Sales Volume'].sum()
print(f"Réponse : {americas_2023:,} unités")


# ============================================================================
# AGRÉGATIONS (GROUPBY, SUM, MEAN)
# ============================================================================

print("\n" + "=" * 80)
print("NIVEAU 3 : AGRÉGATIONS")
print("=" * 80)

# 1. Volume total des ventes par année
print("\n1. Volume total des ventes par année")
ventes_par_annee = df.groupby('Year')['Sales Volume'].sum()
print(ventes_par_annee)

# 2. Volume total des ventes par modèle (toutes années confondues)
print("\n2. Volume total des ventes par modèle")
ventes_par_modele = df.groupby('Model')['Sales Volume'].sum().sort_values(ascending=False)
print(ventes_par_modele)

# 3. Volume moyen des ventes par région
print("\n3. Volume moyen des ventes par région")
moy_par_region = df.groupby('Region')['Sales Volume'].mean()
print(moy_par_region.apply(lambda x: f"{x:,.0f} unités en moyenne"))

# 4. Chiffre d'affaires estimé par année (Prix de base x Volume)
print("\n4. Chiffre d'affaires estimé par année (en milliards USD)")
df['Revenue'] = df['Base Price (USD)'] * df['Sales Volume']
ca_par_annee = df.groupby('Year')['Revenue'].sum()
print(ca_par_annee.apply(lambda x: f"${x / 1e9:.2f} Mrd"))

# 5. Volume des ventes par type de carburant
print("\n5. Volume total des ventes par type de carburant")
ventes_par_carburant = df.groupby('Fuel Type')['Sales Volume'].sum()
print(ventes_par_carburant)

# 6. Puissance moyenne par modèle
print("\n6. Puissance (HP) par modèle")
hp_par_modele = df.groupby('Model')['Horsepower'].mean().sort_values(ascending=False)
print(hp_par_modele.apply(lambda x: f"{x:.0f} HP"))


# ============================================================================
# FILTRES AVANCÉS (CONDITIONS MULTIPLES)
# ============================================================================

print("\n" + "=" * 80)
print("NIVEAU 4 : FILTRES AVANCÉS")
print("=" * 80)

# 1. Quels modèles ont dépassé 5 000 ventes dans une même région sur une année ?
print("\n1. Entrées avec plus de 5 000 ventes (modèle + région + année)")
gros_volumes = df[df['Sales Volume'] > 5000][['Model', 'Year', 'Region', 'Sales Volume']]
print(gros_volumes.sort_values('Sales Volume', ascending=False).to_string(index=False))

# 2. Quels sont les modèles hybrides vendus après 2023 ?
print("\n2. Modèles hybrides vendus après 2023")
hybrid_recent = df[(df['Fuel Type'] == 'Hybrid') & (df['Year'] > 2023)][['Model', 'Year', 'Region', 'Sales Volume']]
print(hybrid_recent.sort_values(['Year', 'Model']).to_string(index=False))

# 3. Quelles combinaisons (modèle + région) ont un CA estimé supérieur à 1 milliard USD ?
print("\n3. Combinaisons Modèle/Région avec CA > 1 milliard USD")
ca_modele_region = df.groupby(['Model', 'Region'])['Revenue'].sum().reset_index()
ca_milliard = ca_modele_region[ca_modele_region['Revenue'] > 1_000_000_000].copy()
ca_milliard['Revenue_Mrd'] = ca_milliard['Revenue'].apply(lambda x: f"${x/1e9:.2f} Mrd")
print(ca_milliard.sort_values('Revenue', ascending=False)[['Model', 'Region', 'Revenue_Mrd']].to_string(index=False))

# 4. Dans quelles régions l'Urus SE a-t-il vendu plus de 4 000 unités en 2025 ?
print("\n4. Régions où l'Urus SE a vendu plus de 4 000 unités en 2025")
urus_se_2025 = df[(df['Model'] == 'Urus SE') & (df['Year'] == 2025) & (df['Sales Volume'] > 4000)]
print(urus_se_2025[['Region', 'Sales Volume']].to_string(index=False))


# ============================================================================
# TRIS ET CLASSEMENTS (SORT, HEAD, TAIL)
# ============================================================================

print("\n" + "=" * 80)
print("NIVEAU 5 : TRIS ET CLASSEMENTS")
print("=" * 80)

# 1. Quelle est l'année avec le plus de ventes totales ?
print("\n1. Année avec le plus de ventes")
ventes_par_annee = df.groupby('Year')['Sales Volume'].sum()
annee_max = ventes_par_annee.idxmax()
print(f"Réponse : {annee_max} avec {ventes_par_annee.max():,} unités vendues")

# 2. Top 5 des meilleures entrées de vente (modèle + année + région)
print("\n2. Top 5 des meilleures entrées de vente")
top5 = df.nlargest(5, 'Sales Volume')[['Model', 'Year', 'Region', 'Sales Volume']]
print(top5.to_string(index=False))

# 3. Quel est le modèle le moins vendu sur toute la période ?
print("\n3. Modèle le moins vendu sur toute la période")
bottom_modele = df.groupby('Model')['Sales Volume'].sum().sort_values()
print(f"Réponse : {bottom_modele.index[0]} avec {bottom_modele.iloc[0]:,} unités")

# 4. Top 3 des régions par chiffre d'affaires total
print("\n4. Top 3 des régions par CA total estimé")
top3_ca_region = df.groupby('Region')['Revenue'].sum().sort_values(ascending=False).head(3)
print(top3_ca_region.apply(lambda x: f"${x/1e9:.2f} Mrd"))

# 5. Classement des modèles par prix moyen (du plus cher au moins cher)
print("\n5. Classement des modèles par prix de base moyen")
prix_moy = df.groupby('Model')['Base Price (USD)'].mean().sort_values(ascending=False)
print(prix_moy.apply(lambda x: f"${x:,.0f}"))


# ============================================================================
# VISUALISATIONS AVEC PLOTLY
# ============================================================================

print("\n" + "=" * 80)
print("NIVEAU 6 : VISUALISATIONS")
print("=" * 80)

# 1. Évolution des ventes totales par année
print("\n1. Création du graphique : Évolution des ventes (2020-2025)")
ventes_annuelles = df.groupby('Year')['Sales Volume'].sum().reset_index()
fig1 = px.line(
    ventes_annuelles,
    x='Year', y='Sales Volume',
    title='Évolution des ventes totales Lamborghini (2020-2025)',
    labels={'Sales Volume': 'Unités vendues', 'Year': 'Année'},
    markers=True
)
fig1.update_traces(line_color='#FFD700', marker=dict(size=8, color='black'))
fig1.update_layout(plot_bgcolor='black', paper_bgcolor='#1a1a1a',
                   font_color='white', title_font_size=16)
fig1.show()
print("✅ Graphique 1 créé")

# 2. Répartition des ventes par modèle (Pie Chart)
print("\n2. Création du graphique : Répartition par modèle")
ventes_modele = df.groupby('Model')['Sales Volume'].sum().reset_index()
fig2 = px.pie(
    ventes_modele,
    values='Sales Volume', names='Model',
    title='Répartition des ventes par modèle (2020-2025)',
    color_discrete_sequence=px.colors.sequential.Plasma
)
fig2.show()
print("✅ Graphique 2 créé")

# 3. Ventes par modèle ET par année (Bar Chart groupé)
print("\n3. Création du graphique : Ventes par modèle et par année")
ventes_modele_annee = df.groupby(['Year', 'Model'])['Sales Volume'].sum().reset_index()
fig3 = px.bar(
    ventes_modele_annee,
    x='Year', y='Sales Volume', color='Model',
    title='Ventes annuelles par modèle Lamborghini',
    labels={'Sales Volume': 'Unités vendues', 'Year': 'Année'},
    barmode='group',
    color_discrete_sequence=px.colors.qualitative.Bold
)
fig3.show()
print("✅ Graphique 3 créé")

# 4. Évolution des ventes par région
print("\n4. Création du graphique : Évolution des ventes par région")
ventes_region_annee = df.groupby(['Year', 'Region'])['Sales Volume'].sum().reset_index()
fig4 = px.line(
    ventes_region_annee,
    x='Year', y='Sales Volume', color='Region',
    title='Évolution des ventes par région (2020-2025)',
    labels={'Sales Volume': 'Unités vendues', 'Year': 'Année'},
    markers=True,
    color_discrete_sequence=['#FFD700', '#FF6B35', '#00B4D8']
)
fig4.show()
print("✅ Graphique 4 créé")

# 5. Chiffre d'affaires estimé par modèle (Bar Chart horizontal)
print("\n5. Création du graphique : CA estimé par modèle")
ca_modele = df.groupby('Model')['Revenue'].sum().reset_index().sort_values('Revenue', ascending=True)
ca_modele['Revenue_Mrd'] = ca_modele['Revenue'] / 1e9
fig5 = px.bar(
    ca_modele,
    x='Revenue_Mrd', y='Model',
    orientation='h',
    title="Chiffre d'affaires estimé par modèle (2020-2025, en Mrd USD)",
    labels={'Revenue_Mrd': 'CA (Milliards USD)', 'Model': 'Modèle'},
    color='Revenue_Mrd',
    color_continuous_scale='YlOrRd'
)
fig5.show()
print("✅ Graphique 5 créé")

# 6. Corrélation : Puissance (HP) vs Volume de ventes
print("\n6. Création du graphique : Corrélation HP vs Ventes")
fig6 = px.scatter(
    df,
    x='Horsepower', y='Sales Volume',
    color='Model', size='Base Price (USD)',
    hover_data=['Year', 'Region', 'Fuel Type'],
    title='Corrélation : Puissance (HP) vs Volume de ventes',
    labels={'Horsepower': 'Puissance (HP)', 'Sales Volume': 'Unités vendues'},
    color_discrete_sequence=px.colors.qualitative.Vivid
)
fig6.show()
print("✅ Graphique 6 créé")


# ============================================================================
# ANALYSES AVANCÉES
# ============================================================================

print("\n" + "=" * 80)
print("BONUS : ANALYSES AVANCÉES")
print("=" * 80)

# 1. Taux de croissance des ventes par modèle (première vs dernière année dispo)
print("\n1. Taux de croissance des ventes par modèle")
modeles_multi_annees = df.groupby('Model')['Year'].nunique()
modeles_valides = modeles_multi_annees[modeles_multi_annees > 1].index
for modele in modeles_valides:
    annees = sorted(df[df['Model'] == modele]['Year'].unique())
    ventes_debut = df[(df['Model'] == modele) & (df['Year'] == annees[0])]['Sales Volume'].sum()
    ventes_fin = df[(df['Model'] == modele) & (df['Year'] == annees[-1])]['Sales Volume'].sum()
    croissance = ((ventes_fin - ventes_debut) / ventes_debut) * 100
    print(f"  {modele} ({annees[0]}→{annees[-1]}) : {ventes_debut:,} → {ventes_fin:,} unités ({croissance:+.1f}%)")

# 2. Part des ventes hybrides par année
print("\n2. Évolution de la part des ventes hybrides")
ventes_totales_annee = df.groupby('Year')['Sales Volume'].sum()
ventes_hybrid_annee = df[df['Fuel Type'] == 'Hybrid'].groupby('Year')['Sales Volume'].sum()
for annee in sorted(df['Year'].unique()):
    total = ventes_totales_annee.get(annee, 0)
    hybrid = ventes_hybrid_annee.get(annee, 0)
    part = (hybrid / total * 100) if total > 0 else 0
    print(f"  {annee} : {part:.1f}% de ventes hybrides ({hybrid:,} / {total:,})")

# 3. Modèle le plus rentable par région
print("\n3. Modèle le plus rentable par région")
ca_par_modele_region = df.groupby(['Region', 'Model'])['Revenue'].sum().reset_index()
for region in sorted(df['Region'].unique()):
    top = ca_par_modele_region[ca_par_modele_region['Region'] == region].nlargest(1, 'Revenue')
    modele = top['Model'].values[0]
    ca = top['Revenue'].values[0]
    print(f"  {region} → {modele} (${ca/1e9:.2f} Mrd)")

# 4. Couleur la plus populaire par modèle
print("\n4. Couleur la plus populaire par modèle")
couleur_pop = df.groupby(['Model', 'Color'])['Sales Volume'].sum().reset_index()
for modele in sorted(df['Model'].unique()):
    top_couleur = couleur_pop[couleur_pop['Model'] == modele].nlargest(1, 'Sales Volume')
    couleur = top_couleur['Color'].values[0]
    vol = top_couleur['Sales Volume'].values[0]
    print(f"  {modele} → {couleur} ({vol:,} unités)")

# 5. Bilan Essence vs Hybride sur toute la période
print("\n5. Bilan Essence vs Hybride sur toute la période")
total_essence = df[df['Fuel Type'] == 'Gasoline']['Sales Volume'].sum()
total_hybrid  = df[df['Fuel Type'] == 'Hybrid']['Sales Volume'].sum()
total_global  = total_essence + total_hybrid
print(f"  Essence  : {total_essence:,} unités ({total_essence/total_global*100:.1f}%)")
print(f"  Hybride  : {total_hybrid:,} unités ({total_hybrid/total_global*100:.1f}%)")
print(f"  Total    : {total_global:,} unités")


print("\n" + "=" * 80)
print("✅ PROJET TERMINÉ !")
print("=" * 80)