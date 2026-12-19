# wordle
Joc Wordle cu explicația cuvântului, construit cu Python și C++

Proiect personal inspirat de jocul Wordle, cu o funcționalitate suplimentară propusă: afișarea explicației cuvântului la finalul rundei.

## Stadiul proiectului

**În dezvoltare.** Interfața este conectată la serverul Python și la motorul C++. Sunt implementate validarea în dicționarul englezesc, culorile și cele șase încercări.

## Funcționalități planificate

- [x] Alegerea aleatorie a unui cuvânt de cinci litere.
- [x] Introducerea și validarea încercărilor jucătorului.
- [x] Indicarea literelor corecte, a celor aflate pe altă poziție și a celor absente din cuvânt.
- [x] Limitarea unei runde la șase încercări și afișarea rezultatului final.
- [ ] Afișarea explicației cuvântului după încheierea rundei.

## Limbaje propuse

- Python
- C++

Proiectul are ca scop exersarea noțiunilor de programare, a lucrului cu șiruri de caractere și a organizării logicii unui joc.

## Pornire

Din folderul proiectului, compilează motorul cu `.\compileaza.cmd`, apoi
pornește o singură instanță a serverului cu `py server.py`.
Deschide http://127.0.0.1:8000/ în browser.

Dacă dicționarul lipsește, rulează `py importa_dictionar.py`.
Păstrează împreună cu lista fișierul `LICENTA_DICTIONAR.txt`.

Python verifică dicționarul și apelează executabilul C++ prin `motor_cpp.py`.
Rezultatul revine ca JSON, iar JavaScript colorează rândul folosind CSS.
Explicațiile despre moștenire, polimorfism și integrare sunt în
[cpp/LECTIA.md](cpp/LECTIA.md).

Secretul este ales la pornirea serverului și rămâne pe server. Tabla și
limita de șase încercări sunt gestionate în browser; reîncărcarea paginii
începe o tablă nouă cu același secret. Definiția și salvarea rundei urmează.

## Verificări

`py -B -m unittest discover -s tests -v`
