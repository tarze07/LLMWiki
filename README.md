# LLMWiki Workspace

Witaj w swoim projekcie typu **LLMWiki** (zainspirowanym koncepcją Andreja Karpathy'ego dotyczącą systematycznego kompilowania wiedzy przez agenta AI). 

Zamiast wykonywać kosztowne wyszukiwanie semantyczne (RAG) na surowych, chaotycznych plikach przy każdym zapytaniu, **LLMWiki** opiera się na ciągłym kompilowaniu i syntezie informacji do ustrukturyzowanych, połączonych stron w formacie Markdown.

---

## 📂 Struktura katalogów

* **[sources/](file:///home/tarze07/Poligon/LLMWiki/sources/)**: Miejsce na surowe, nieprzetworzone materiały (pliki tekstowe, transkrypcje, notatki, wycinki stron).
* **[wiki/](file:///home/tarze07/Poligon/LLMWiki/wiki/)**: Główna przestrzeń wiki.
  * **[Home.md](file:///home/tarze07/Poligon/LLMWiki/wiki/Home.md)**: Strona główna wiki.
  * **[index.md](file:///home/tarze07/Poligon/LLMWiki/wiki/index.md)**: Automatycznie generowany indeks alfabetyczny i kategorie.
  * **[concepts/](file:///home/tarze07/Poligon/LLMWiki/wiki/concepts/)**: Strony poświęcone abstrakcyjnym pojęciom, algorytmom i technologiom (zawiera szablon `Template.md`).
  * **[entities/](file:///home/tarze07/Poligon/LLMWiki/wiki/entities/)**: Profile osób, firm, narzędzi programistycznych i repozytoriów (zawiera szablon `Template.md`).
  * **[logs/](file:///home/tarze07/Poligon/LLMWiki/wiki/logs/)**: Logi z procesu kompilacji.
* **[scripts/](file:///home/tarze07/Poligon/LLMWiki/scripts/)**: Skrypty automatyzujące zarządzanie wiki.
  * **[build_index.py](file:///home/tarze07/Poligon/LLMWiki/scripts/build_index.py)**: Automatycznie skanuje wiki i aktualizuje `index.md`.
  * **[link_checker.py](file:///home/tarze07/Poligon/LLMWiki/scripts/link_checker.py)**: Wyszukuje uszkodzone linki wewnętrzne i Markdown.

---

## 🛠️ Instrukcja obsługi

### 1. Dodawanie źródeł
Wgraj dowolne materiały źródłowe do folderu `sources/`.

### 2. Kompilacja za pomocą Asystenta AI (Antigravity)
Zainstalowaliśmy dedykowanego **Skilla (`llmwiki`)** w Antigravity. Możesz poprosić asystenta o przetworzenie źródeł:
> *"Przeanalizuj nowe pliki w folderze sources i stwórz/zaktualizuj odpowiednie pojęcia (concepts) i podmioty (entities) w naszym wiki, zachowując szablony."*

### 3. Uruchamianie skryptów pomocniczych
Możesz uruchomić skrypty z poziomu terminala w katalogu głównym projektu:

* **Aktualizacja Indeksu**:
  ```bash
  python3 scripts/build_index.py
  ```
  *Skrypt ten przeskanuje wszystkie pliki w `wiki/entities/` i `wiki/concepts/`, po czym przebuduje spis treści `wiki/index.md` alfabetycznie oraz według kategorii.*

* **Sprawdzenie linków**:
  ```bash
  python3 scripts/link_checker.py
  ```
  *Skrypt ten wyszuka uszkodzone linki wewnętrzne typu `[[NieistniejacyPlik]]` oraz standardowe ścieżki Markdown.*
