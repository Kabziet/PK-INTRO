# Prosty bot Discord (wejście na kanał + odtworzenie dźwięku)

Bot:
- dołącza na kanał głosowy, gdy użytkownik do niego wejdzie,
- odtwarza krótki plik dźwiękowy,
- automatycznie wychodzi z kanału po zakończeniu odtwarzania.

## 1. Przygotowanie bota Discord

1. Wejdź na stronę [Discord Developer Portal].
2. Utwórz nową aplikację, a następnie dodaj do niej **Bot**.
3. W zakładce **Bot**:
   - włącz **PRESENCE INTENT**, **SERVER MEMBERS INTENT** oraz **MESSAGE CONTENT INTENT** (opcjonalne, ale bezpiecznie mieć włączone),
   - skopiuj **Token** bota.
4. W zakładce **OAuth2 → URL Generator** zaznacz:
   - `bot`,
   - uprawnienia bota: co najmniej `Connect`, `Speak`, `View Channels`.
   Wygeneruj link, wejdź w niego i dodaj bota na swój serwer.

## 2. Zmienne środowiskowe

Bot oczekuje zmiennej:

- `DISCORD_TOKEN` – token Twojego bota z Discord Developer Portal
- (opcjonalnie) `AUDIO_FILE` – ścieżka do pliku audio, domyślnie `audio/sample.wav`

## 3. Struktura projektu

```
.
├── main.py
├── requirements.txt
├── railway.toml
└── audio
    └── sample.wav
```

Plik `audio/sample.wav` możesz podmienić na własny dźwięk (najwygodniej .wav lub .mp3).
Jeśli zmienisz nazwę/ścieżkę, ustaw odpowiednio zmienną `AUDIO_FILE`.

## 4. Uruchomienie lokalnie

1. Zainstaluj Pythona (3.10+).
2. W katalogu projektu:

   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Ustaw zmienną środowiskową:

   **Linux / macOS:**
   ```bash
   export DISCORD_TOKEN="TWÓJ_TOKEN"
   ```

   **Windows (PowerShell):**
   ```powershell
   setx DISCORD_TOKEN "TWÓJ_TOKEN"
   ```

4. Uruchom bota:
   ```bash
   python main.py
   ```

Pamiętaj, że do działania odtwarzania dźwięku wymagany jest `ffmpeg` w systemie
(komenda `ffmpeg` musi być dostępna w PATH).

## 5. Deploy na Railway

1. Utwórz nowe repozytorium na GitHub i wrzuć tam zawartość tego projektu.
2. Na [Railway] utwórz nowy projekt `New Project → Deploy from GitHub repo` i wybierz repozytorium z botem.
3. Railway automatycznie wykryje Pythona (przez `requirements.txt`) i użyje Nixpacks.
4. W zakładce **Variables** dodaj zmienną:
   - `DISCORD_TOKEN` = Twój token bota
   - (opcjonalnie) `AUDIO_FILE` jeśli używasz innej ścieżki/plików.
5. W zakładce **Deployments** uruchom deploy / redeploy.
6. Po starcie logi powinny pokazać:

   ```
   Zalogowano jako ...
   Bot jest gotowy.
   ```

Jeśli bot nie odtwarza dźwięku, upewnij się, że środowisko ma dostępny `ffmpeg`.
W większości wypadków Railway Nixpacks ma ffmpeg jako pakiet systemowy; jeśli nie,
trzeba dodać warstwę z ffmpeg w konfiguracji Nixpacks.

## 6. Dostosowanie

- Jeśli chcesz, aby bot reagował tylko na konkretne kanały lub role,
  można dodać dodatkowe warunki w `on_voice_state_update`.
- Możesz też dodać komendę, np. `!ping`, aby łatwo sprawdzić, czy bot żyje.

Miłego korzystania!
