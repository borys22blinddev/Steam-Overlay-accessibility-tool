# Przełącznik Steam Overlay Access (dodatek NVDA)

Dodatek do NVDA, który jednym skrótem włącza i wyłącza program
Steam Overlay Access
(czytanie nakładki Steam, osiągnięć itp.). NVDA mówi, czy program został włączony, czy wyłączony.

## Instalacja

1. Zainstaluj Steam Overlay Access (plik `steam-overlay-access.exe` z zakładki Releases).
2. Pobierz z Releases plik `steamOverlayToggle-*.nvda-addon`, naciśnij na nim Enter i potwierdź instalację.
3. Zrestartuj NVDA.

## Użycie

- **NVDA+Shift+O** – włącza lub wyłącza Steam Overlay Access.
- Skrót zmienisz w NVDA: menu NVDA → Preferencje → Zdarzenia wejścia → kategoria „Steam Overlay Access”.

Wyłączenie działa do następnego uruchomienia komputera, bo Steam Overlay Access
sam włącza się przy starcie Windowsa.

## Ograniczenia

Dodatek szuka programu w `%LOCALAPPDATA%\steam-overlay-access\steam-overlay-access.exe`,
czyli tam, gdzie instaluje go oficjalny plik z Releases. Wersji uruchamianej ze źródeł
(`install.bat`, Python) nie obsługuje.

## Budowanie

    python build.py
