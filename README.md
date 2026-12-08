# Volcanologie physique (12T217)

**Sébastien Biass**, Université de Genève —
[ORCID 0000-0002-1919-9473](https://orcid.org/0000-0002-1919-9473)

[![Site du cours](https://img.shields.io/badge/site-e5k.github.io%2Fvolcano-2F4647)](https://e5k.github.io/volcano/)
[![Licence : CC BY-NC-SA 4.0](https://img.shields.io/badge/Licence-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr)
[![Code : GPL v3 ou ultérieure](https://img.shields.io/badge/Code-GPL--3.0--or--later-blue.svg)](https://www.gnu.org/licenses/gpl-3.0.html)
[![Réalisé avec Quarto](https://img.shields.io/badge/R%C3%A9alis%C3%A9%20avec-Quarto-75AADB)](https://quarto.org)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24976110.svg)](https://doi.org/10.5281/zenodo.24976110)



Matériel du cours **Volcanologie physique** (12T217), semestre de printemps de
2<sup>e</sup> année du Bachelor en sciences de la Terre du
[Département des sciences de la Terre](https://www.unige.ch/sciences/terre/) de
l'[Université de Genève](https://www.unige.ch). Le cours est donné en français ;
les slides sont en anglais.

- **Site du cours :** <https://e5k.github.io/volcano/>
- **Horaires :** [horaires des cours du Département des sciences de la Terre](https://www.unige.ch/sciences/terre/enseignement/horaires-des-cours)

## Contenu

| Dossier / fichier | Contenu |
|---|---|
| `index.qmd` | Page d'accueil du cours : programme, matériel, travaux pratiques |
| `slides/` | Slides des cours (`classN.qmd`, Quarto revealjs), images et versions HTML/PDF |
| `tp/` | Travaux pratiques (TP) et leurs données |
| `assets/` | Styles et ressources du site |
| `_extensions/` | Extensions Quarto utilisées par le site et les slides |
| `volcano-2ndyr.bib` | Bibliographie |

Les examens et documents administratifs ne font pas partie de ce dépôt.

## Générer le site

Prérequis : [Quarto](https://quarto.org) ≥ 1.4 et un environnement Python avec
Jupyter pour les slides qui exécutent du code.

```bash
export QUARTO_PYTHON=/chemin/vers/python   # environnement Python avec Jupyter
quarto render                              # génère le site dans _site/
quarto publish gh-pages                    # publie sur https://e5k.github.io/volcano/
```

Les slides sont exclues du rendu du site (voir `_quarto.yml`) et se génèrent
individuellement :

```bash
quarto render slides/class1.qmd
```

## Versions

Chaque année académique est archivée sous forme de tag git (p. ex. `2026` pour
le printemps 2026). Pour consulter ou regénérer une version précédente :

```bash
git checkout 2026
```

## Citer ce cours

> Biass, S. (2026). *Volcanologie physique (12T217)* [Matériel de cours]. Université de Genève. Zenodo. <https://doi.org/10.5281/zenodo.24976110>

Ce DOI renvoie toujours à la version la plus récente. Chaque année a aussi son
propre DOI (printemps 2026 : [10.5281/zenodo.24976111](https://doi.org/10.5281/zenodo.24976111)),
listé sur la [page Zenodo](https://doi.org/10.5281/zenodo.24976110).

## Réutilisation et licence

Ce cours est librement accessible dans l'espoir qu'il puisse être utile à d'autres.

- Le **matériel de cours** est publié sous licence
  [Creative Commons Attribution – Pas d'utilisation commerciale – Partage dans les mêmes conditions 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr)
  (texte complet : [`LICENSE`](LICENSE)).
  Cette licence ne couvre pas le contenu crédité : les figures tirées d'articles
  et de livres sont accompagnées de leurs références, et les crédits des vidéos
  figurent dans la version HTML des slides. Toutes les références et tous les
  crédits doivent être conservés.
- Sauf mention contraire, les **extraits de code et logiciels** sont publiés
  sous licence [GNU GPL v3 ou ultérieure](https://www.gnu.org/licenses/gpl-3.0.html)
  (`GPL-3.0-or-later`, texte complet : [`LICENSE-CODE`](LICENSE-CODE)).

<a href="https://fr.wikipedia.org/wiki/Ressources_%C3%A9ducatives_libres"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Global_Open_Educational_Resources_Logo.svg" alt="Ressources éducatives libres" width="120"></a>

Logo des ressources éducatives libres : Jonathas Mello,
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.fr).
