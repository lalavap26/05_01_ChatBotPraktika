# Bideo-jokoetan Aditua den Txatbota (IA Programazioa)

Proiektu honetan kontsola bidezko elkarrizketa-txatbot bat garatu da Python erabiliz. Txatbotak bideo-jokoen inguruko aditu baten rola hartzen du (`system prompt`), elkarrizketaren testuingurua gordetzen du eta erantzunak denbora errealean (*streaming*) erakusten ditu.

---

## 1. Proiektuaren Egitura

* **`06_latxa.py`**: Txatbotaren logika nagusia (erabiltzailearen sarrera, elkarrizketa-historia eta *streaming* bidezko erantzuna).
* **`utils.py`**: Bezeroa eta eredua dinamikoki kargatzeko modulua (`getModel()`), ingurune-aldagaien arabera hornitzaile desberdinak (Ollama, GitHub Models, Azure, OpenAI) onartzen dituena.
* **`.env` / `.env.example`**: Konfigurazio-parametroak eta modeloaren izena gordetzeko fitxategia.
* **`.gitignore`**: Segurtasunagatik `.env` fitxategi lokala eta cache fitxategiak GitHub-era ez igotzeko.

---

## 2. Egindako Konfigurazioak eta Azalpena

### A. Ingurunearen eta Hornitzailearen Konfigurazioa (`.env` eta `utils.py`)
Kodea malgua izan dadin eta kredentzialak kodean bertan ez idazteko, `python-dotenv` liburutegia erabili da:
1. `.env` fitxategian `API_HOST=ollama` definitu da eredua lokalki exekutatzeko (konturik edo API giltza ordaindurik behar izan gabe).
2. `OLLAMA_ENDPOINT=http://localhost:11434/v1` helbidearen bidez, OpenAI-ren Python liburutegi estandarra (`openai.OpenAI`) Ollama zerbitzari lokalera bideratu da.
3. `OLLAMA_MODEL` aldagaian erabilitako eredua zehaztu da (adib. `latxa` / `llama3.1:8b`).

### B. Ereduaren Karga Lokala (Ollama + Hugging Face)
Eredua lokalki exekutatzeko **Ollama** instalatu da:
* Hugging Face-ko GGUF formatuko eredua deskargatu/inportatu da (`ollama pull` edo `Modelfile` eta `ollama create` bidez).
* Horri esker, inferentzia guztia ordenagailu lokalean egiten da pribatutasun osoz.

### C. Txatbotaren Parametroen Konfigurazioa (`main.py`)
`client.chat.completions.create()` deian honako parametro hauek konfiguratu dira:
* **`messages` (Elkarrizketa-memoria):** Zerrenda honetan `system` rola (*"Soy un experto en videojuegos."*), erabiltzailearen galderak (`user`) eta laguntzailearen erantzunak (`assistant`) pilatzen dira, txatbotak aurreko galderen testuingurua gogora dezan.
* **`stream=True`:** Erantzuna osorik sortu arte itxaron beharrean, *token*-ak sortu ahala pantailan idazten dira (`flush=True`), erabiltzaile-esperientzia hobetuz.
* **`temperature=1` eta `top_p=0.95`:** Erantzunei sormen eta aniztasun maila altua emateko konfiguratu dira.
* **`max_tokens=400`:** Erantzun bakoitzaren gehienezko luzera mugatzeko.
* **`frequency_penalty=0` eta `presence_penalty=0`:** Hitz errepikapenen zigorrak balio lehenetsian mantendu dira.

---

## 3. Nola Exekutatu Proiektua

1. **Menpekotasunak instalatu:**
   ```bash
   pip install openai python-dotenv
