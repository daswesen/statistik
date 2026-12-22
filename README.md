# Statistik für die Angewandte Forschung

Kursmaterial zum Seminar "Statistik für die Angewandte Forschung" an der HAW Hamburg: Folien, Notebooks, Datensätze und Unterlagen zu den Referaten. Der Kurs führt ohne Vorkenntnisse in R und in statistische Methoden ein, mit Blick auf Forschungsprojekte und Bachelorarbeiten.

## Inhalt des Repositories

| Pfad | Inhalt |
|------|--------|
| `Statistik_Seminar.qmd` | Folien aller Sitzungen (Quarto, Ausgabe als PowerPoint) |
| `notebook.Rmd` | Notebook, das im Kurs live mitgeschrieben wird |
| `titanic_beispiel.Rmd` | Beispiel für ein Referats-Notebook |
| `data/` | Datensätze (`titanic.csv`, `Wohnungen_mit_Energieeffizienz.csv`, Book-Crossing als `BX-*.csv.gz`) |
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

## Book-Crossing-Daten

Der Abschnitt zu Sitzung 3 in `notebook.Rmd` nutzt den Book-Crossing-Datensatz. Die drei Dateien liegen gzip-komprimiert in `data/` (`BX-Books.csv.gz`, `BX-Users.csv.gz`, `BX-Book-Ratings.csv.gz`, zusammen rund 25 MB). `readr` liest sie direkt, Entpacken ist nicht nötig.

Quelle: Cai-Nicolas Ziegler, Sean M. McNee, Joseph A. Konstan, Georg Lausen: "Improving Recommendation Lists Through Topic Diversification", Proceedings of the 14th International World Wide Web Conference (WWW '05), 2005. Der Datensatz ist für Forschungszwecke frei nutzbar, wenn diese Quelle genannt wird.

## Prüfungsleistung

Im Stand dieser Folien ist die Prüfungsleistung ein Referat, das mit einem R-Notebook gehalten wird. Details stehen in den Folien zur ersten Sitzung und in `admin/checkliste_referate.pdf`.

In früheren Durchgängen war die Prüfungsleistung eine Hausarbeit als R-Markdown-Notebook. Die folgenden Unterlagen stammen aus dieser Form und lassen sich auf Referats-Notebooks übertragen.

### Checkliste vor der Abgabe

- Das Notebook läuft vollständig durch: RStudio neu starten, Arbeitsumgebung leeren, alles ausführen. Fehler führen zu Punktabzug.
- Keine absoluten Dateipfade
- Abzugeben sind mindestens die geknittete HTML-Datei, die Rmd-Datei und die Daten, sofern sie nicht aus dem Netz geladen werden
- Optional: Chat-Protokoll, falls ein Sprachmodell wie ChatGPT genutzt wurde

### Bewertungskriterien Hausarbeit (100 Punkte)

| Kriterium | Punkte |
|-----------|--------|
| Code-Ausführung | 10 |
| Code-Kommentierung | 10 |
| Dokumentation des Denkprozesses | 20 |
| Verwendung der richtigen statistischen Methoden | 30 |
| Genauigkeit der Code-Ergebnisse | 30 |

Die Abstufungen je Kriterium und die Umrechnung von Punkten in Noten stehen auf der [Homepage zum Kurs](https://tom.alby.de/lehre/statistik-seminar/).

### Beispiele und Vorlagen

- [Beispiel-Hausarbeit, Master HU Berlin](https://tom.alby.de/analysis/hausarbeit.html)
- [Beispiel-Hausarbeit, Bachelor HAW Hamburg](https://tom.alby.de/analysis/Hausarbeit_DoctorWho_Bachelor.html)
- [Vorlage logistische Regression (.rmd)](https://tom.alby.de/wp-content/uploads/2024/06/logistic-regression.rmd)
- `titanic_beispiel.Rmd` in diesem Repository

## Weitere Materialien

Die [Homepage zum Kurs](https://tom.alby.de/lehre/statistik-seminar/) bündelt die Materialien für Studierende.

Interaktive Werkzeuge und Nachschlagen:

- [Statistik- und Data-Science-Glossar](https://tom.alby.de/lehre/statistik-und-data-science-glossar/)
- [Ablehnungsbereiche für Würfel-Mittelwerte](https://tom.alby.de/analysis/dice_rejection_regions.html)
- [Chi-Quadrat-Test-Tool](https://tom.alby.de/analysis/chi_square_test_tool.html)
- [Übersicht Datenvisualisierung](https://tom.alby.de/en/data-visualization-overview/)
- [R Graph Gallery](https://r-graph-gallery.com)

R, RStudio und tidyverse:

- [R-Markdown-Cheat-Sheet](https://rstudio.github.io/cheatsheets/html/rmarkdown.html)
- [dplyr-Cheat-Sheet](https://nyu-cdsc.github.io/learningr/assets/data-transformation.pdf)
- [Beschreibung des Datensatzes nycflights23](https://cran.r-project.org/web/packages/nycflights23/nycflights23.pdf)
- Video: [Hadley Wickham, "Express yourself with R"](https://www.youtube.com/watch?v=wki0BqlztCo)

Videos zur Wiederholung:

- [dplyr und tidyverse](https://www.youtube.com/watch?v=HWZ3bfP5aCQ)
- [Tipps und Tricks zu R und RStudio](https://www.youtube.com/watch?v=WRvqBqblMQ4)
- [Daten in RStudio importieren](https://www.youtube.com/watch?v=usjOD1xlBVU)

## Kontakt

**Autor:** Dr. Tom Alby  
**E-Mail:** [tom@alby.de](mailto:tom@alby.de)

## Lizenz

Texte, Code und selbst erstellte Abbildungen stehen unter [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Abbildungen Dritter in `images/` und die Datensätze in `data/` sind davon ausgenommen, die Rechte liegen bei den jeweiligen Urhebern.
