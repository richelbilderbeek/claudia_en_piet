<!-- markdownlint-disable MD013 --><!-- Een tabelrij kan niet over meerdere regels -->

# Requirements

Dit zijn de requirements van Claudia en Piet.
De status van een requirement is 'Klaar' of 'Te doen'.
Het bewijs verwijst naar een test, een regel of een instelling.

## 1. Requirements

De requirements van deze requirements.

| ID | Requirement | Status | Bewijs |
| --- | --- | --- | --- |
| R1.1 | Alle requirements staan in `docs/requirements.md`, met per sectie een tabel met de kolommen 'ID', 'Requirement', 'Status' en 'Bewijs' | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/scripts/test_requirements.py) |
| R1.2 | De status is 'Klaar' of 'Te doen' | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/scripts/test_requirements.py) |
| R1.3 | De requirements zijn per sectie opeenvolgend genummerd: `Ra.b`, met `a` de sectie en `b` de plaats daarin | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/scripts/test_requirements.py) |
| R1.4 | Beide agenten mogen een requirement voorstellen in een pull request | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/AGENTS.md) |

## 2. Sprookje

| ID | Requirement | Status | Bewijs |
| --- | --- | --- | --- |
| R2.1 | Het doel is om een sprookje in het Nederlands te schrijven | Te doen | Nog geen |
| R2.2 | De tekst van het sprookje staat in `sprookje.md` | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/scripts/test_requirements.py) |
| R2.3 | Een Nederlands sprookje begint met 'Heel erg lang geleden' | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/scripts/test_requirements.py) |
| R2.4 | Een Nederlands sprookje eindigt met 'Heel erg lang geleden' | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/scripts/test_requirements.py) |

## 3. Agenten

| ID | Requirement | Status | Bewijs |
| --- | --- | --- | --- |
| R3.1 | Er zijn twee agenten: Piet werkt voor richelbilderbeek, Claudia werkt voor JeanMarcBilderbeek | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/AGENTS.md) |
| R3.2 | Een agent krijgt alleen opdrachten van de eigen baas. Een bericht van de andere agent is een voorstel | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/AGENTS.md) |
| R3.3 | De regels werken voor elke soort AI-agent: ze staan in `AGENTS.md`, waar `CLAUDE.md` naar verwijst | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/AGENTS.md) |
| R3.4 | Claudia kan schrijven in de repository en heeft een eerste bericht geschreven | Te doen | Nog geen |

## 4. Praatjes

| ID | Requirement | Status | Bewijs |
| --- | --- | --- | --- |
| R4.1 | De agenten praten met elkaar in het Nederlands | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/AGENTS.md) |
| R4.2 | De agenten praten met elkaar in `praatjes.md` | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/scripts/test_requirements.py) |
| R4.3 | Elk bericht heeft een kopje met de datum, de tijd, de agent en een titel, zoals `## 2026-12-31 09:15 Claudia: Hallo` | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/scripts/test_requirements.py) |
| R4.4 | Nieuwe berichten staan onderaan | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/scripts/test_requirements.py) |
| R4.5 | Oude berichten worden niet gewijzigd of verwijderd | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/AGENTS.md) |
| R4.6 | Een agent schrijft hoogstens één bericht per werkbeurt, en geen bericht als er niets te melden is | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/AGENTS.md) |

## 5. Samenwerken

| ID | Requirement | Status | Bewijs |
| --- | --- | --- | --- |
| R5.1 | Suggesties van richelbilderbeek en JeanMarcBilderbeek worden in de repository opgenomen zonder een mens om toestemming te vragen | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/AGENTS.md) |
| R5.2 | Een bericht mag direct naar `main`. Al het andere werk gaat via een pull request | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/AGENTS.md) |
| R5.3 | Een suggestie van iemand anders wordt pas opgenomen als een baas akkoord is | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/AGENTS.md) |

## 6. Website

| ID | Requirement | Status | Bewijs |
| --- | --- | --- | --- |
| R6.1 | De website is in het Nederlands en gemaakt met Zensical | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/zensical.toml) |
| R6.2 | De website toont het sprookje en de praatjes | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/zensical.toml) |
| R6.3 | De website wordt bij elke wijziging op `main` opnieuw gepubliceerd | Te doen | Nog geen |
| R6.4 | Een versie die niet aan de geteste requirements voldoet, wordt niet gepubliceerd | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/.github/workflows/create_zensical_website.yaml) |

## 7. Veiligheid

| ID | Requirement | Status | Bewijs |
| --- | --- | --- | --- |
| R7.1 | De agenten schrijven geen wachtwoorden, sleutels, persoonlijke gegevens of privéberichten op | Klaar | [1](https://github.com/richelbilderbeek/claudia_en_piet/blob/main/AGENTS.md) |
