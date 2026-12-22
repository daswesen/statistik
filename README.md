# Statistik für die Angewandte Forschung

Kursmaterial zum Seminar "Statistik für die Angewandte Forschung" an der HAW Hamburg: Folien, Notebooks, Datensätze und Unterlagen zu den Referaten. Der Kurs führt ohne Vorkenntnisse in R und in statistische Methoden ein, mit Blick auf Forschungsprojekte und Bachelorarbeiten.

## Inhalt des Repositories

| Pfad | Inhalt |
|------|--------|
| `Statistik_Seminar.qmd` | Folien aller Sitzungen (Quarto, Ausgabe als PowerPoint) |
| `notebook.Rmd` | Notebook, das im Kurs live mitgeschrieben wird |
| `titanic_beispiel.Rmd` | Beispiel für ein Referats-Notebook |
| `data/` | Datensätze (`titanic.csv`, `Wohnungen_mit_Energieeffizienz.csv`) |
| `images/` | Abbildungen für die Folien |
| `admin/` | Checkliste für die Referate |

Gerenderte Dateien (`.pptx`, `.html`) liegen nicht im Repository, sie werden aus den Quellen erzeugt.

## Sitzungen

| Sitzung | Thema |
|---------|-------|
| 1 | Einführung & Organisatorisches |
| 2 | Einführung in R |
| 3 | Datentransformation I |
| 4 | Deskriptive Statistik & Datentransformation II |
| 5 | Streuungsmaße & Visualisierung |
| 6 | Korrelation & Zusammenhangsmaße |
| 7 | Inferenzstatistik & Hypothesentests |
| 8 | Regression & Prinzipien der Visualisierung |
| 9 | Kognitive Verzerrungen |
| danach | Referate |

## Voraussetzungen

- Keine Vorkenntnisse in R oder Statistik erforderlich
- [R](https://www.r-project.org/) und [RStudio Desktop](https://posit.co/download/rstudio-desktop/), alternativ [posit.cloud](https://posit.cloud/) im Browser
- [Quarto](https://quarto.org/) zum Rendern der Folien (in aktuellen RStudio-Versionen enthalten)

## Einrichtung

1. Repository klonen oder als ZIP herunterladen
2. In RStudio: File → New Project → Existing Directory, den Ordner auswählen. Alle Pfade in den Quellen sind relativ zum Hauptverzeichnis.
3. Pakete installieren:

```r
install.packages(c("tidyverse", "knitr", "rmarkdown", "broom", "scales",
                   "corrplot", "rstatix", "reshape2", "scatterplot3d",
                   "ggalluvial", "treemapify", "titanic", "nycflights23"))
```

## Rendern

```bash
quarto render Statistik_Seminar.qmd          # erzeugt Statistik_Seminar.pptx
```

```r
rmarkdown::render("notebook.Rmd")            # erzeugt notebook.html
rmarkdown::render("titanic_beispiel.Rmd")    # erzeugt titanic_beispiel.html
```

## Book-Crossing-Daten für `notebook.Rmd`

Der Abschnitt zu Sitzung 3 in `notebook.Rmd` liest den Book-Crossing-Datensatz (Ziegler et al., 2005) aus `data/Archiv/`:

- `data/Archiv/BX-Books.csv`
- `data/Archiv/BX-Users.csv`
- `data/Archiv/BX-Book-Ratings.csv`

Die drei Dateien sind zusammen rund 120 MB groß und deshalb nicht Teil des Repositories. Sie müssen separat beschafft und in `data/Archiv/` abgelegt werden. Ohne sie läuft dieser Abschnitt nicht durch, alle anderen Abschnitte sind unabhängig davon.

## Prüfungsleistung

Die Prüfungsleistung ist ein Referat, das mit einem R-Notebook gehalten wird. Details stehen in den Folien zur ersten Sitzung und in `admin/checkliste_referate.pdf`.

## Ressourcen

Weitere Materialien auf der [Homepage zu diesem Kurs](https://tom.alby.de/lehre/statistik-seminar/)

## Kontakt

**Autor:** Dr. Tom Alby  
**E-Mail:** [tom@alby.de](mailto:tom@alby.de)

## Lizenz

Texte, Code und selbst erstellte Abbildungen stehen unter [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Abbildungen Dritter in `images/` sind davon ausgenommen, die Rechte liegen bei den jeweiligen Urhebern.
