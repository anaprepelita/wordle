# Primul motor Wordle în C++

Motorul este un program separat care compară două cuvinte. Acum este
apelat de serverul Python pentru fiecare încercare validă din website.

## Compilare și rulare

Un fișier `.cpp` conține cod sursă. Compilatorul îl transformă într-un
program `.exe`, pe care calculatorul îl poate executa.

Din terminalul aflat în `D:\Proiecte\wordle`:

```powershell
.\compileaza.cmd
.\build\motor_wordle.exe CARTE TAREA
```

`compileaza.cmd` folosește instalarea Visual Studio Build Tools 2026
existentă pe acest calculator. Are nevoie de componenta MSVC x64/x86 și
de Windows SDK. Configurează compilatorul și pune fișierele rezultate în
`build`. După modificarea codului C++, compilează din nou.

Programul primește mai întâi cuvântul secret, apoi încercarea și afișează:

```text
GVVG_
```

- `V` înseamnă verde.
- `G` înseamnă galben.
- `_` înseamnă gri.

În website, secretul este ales de Python din dicționar la pornirea
serverului. Browserul trimite doar încercarea; secretul nu este inclus
în JavaScript sau în răspunsurile de evaluare.

Motorul acceptă exact cinci litere mari A–Z. Python verifică formatul și
apartenența la dicționarul englezesc înainte să apeleze motorul. Exemplele
românești de mai jos testează numai algoritmul de comparare a literelor.

## Clase, obiecte și moștenire

O clasă definește datele și operațiile unui tip de obiect.

```cpp
EvaluatorWordle wordle;
```

`EvaluatorWordle` este clasa, iar `wordle` este obiectul creat din ea.

Clasa de bază `Evaluator` declară operația `evalueaza`. Cuvintele sunt
primite ca `const std::string&`: folosim o referință la textul existent și
nu îl modificăm prin acea referință. Metoda întoarce un `std::string` cu
cele cinci rezultate.

- `public:` permite apelarea metodei din afara clasei.
- `virtual` permite alegerea implementării în funcție de obiectul real.
- `= 0` declară o metodă virtuală pură. Clasa este abstractă: nu putem
  crea direct un obiect `Evaluator`.
- `const` de după parametri arată că evaluarea nu modifică starea obiectului.
- Destructorul virtual `~Evaluator()` permite distrugerea corectă și prin
  clasa de bază. `= default` cere implementarea implicită a compilatorului.

```cpp
class EvaluatorWordle : public Evaluator
```

Aceasta este moștenirea publică: `EvaluatorWordle` este un tip de
`Evaluator`. El implementează metoda cerută de clasa de bază.
`override` cere compilatorului să verifice că metoda chiar suprascrie o
metodă virtuală moștenită, cu semnătura corespunzătoare.

## Unde apare polimorfismul

```cpp
EvaluatorWordle wordle;
const Evaluator& evaluator = wordle;
std::cout << evaluator.evalueaza(argv[1], argv[2]) << '\n';
```

`evaluator` este o referință de tipul clasei de bază. Referința desemnează
același obiect `wordle`, nu o copie. La apelul `evalueaza`, C++ execută
implementarea din `EvaluatorWordle`, deoarece acesta este tipul real al
obiectului. Acesta este polimorfismul la rulare printr-o metodă virtuală.

Nu avem nevoie de alocare dinamică pentru acest exemplu. O referință la
clasa de bază este suficientă pentru apelul polimorfic.

## De ce evaluăm în două treceri

Verificăm întâi că ambele cuvinte au cinci litere A–Z. Altfel, aruncăm
`std::invalid_argument`, iar `main` afișează eroarea și întoarce codul 2.

`std::string rezultat(5, '_')` creează un text cu cinci poziții gri.
`std::array<int, 26> ramase{}` creează 26 de contoare inițializate cu zero,
câte unul pentru fiecare literă A–Z.

În prima buclă, marcăm verde literele aflate pe aceeași poziție. Numărăm
în `ramase` numai literele secretului care nu au fost folosite pentru verde.
Expresia `litera - 'A'` produce un indice între 0 și 25.

În a doua buclă, păstrăm verdele și verificăm celelalte litere ale încercării.
Dacă există o apariție disponibilă, marcăm galben și scădem contorul.
Altfel, poziția rămâne gri.

`int& disponibile` este o referință la un contor din tablou: atunci când
scădem `disponibile`, modificăm direct valoarea păstrată în `ramase`.

Pentru secretul `CARTE` și încercarea `AAAAA`, rezultatul este `_V___`.
Există un singur A în secret, iar acesta este deja folosit pentru verde.
Celelalte litere A din încercare rămân gri.

## Argumentele programului și testele

`main` este punctul de pornire al programului. `argc` reprezintă numărul
argumentelor, inclusiv numele programului. `argv[1]` conține secretul,
iar `argv[2]` încercarea. De aceea cerem `argc == 3`.

Pentru a verifica exemplele și literele repetate:

```powershell
py -B tests\test_motor.py
```

Exercițiu: înainte să rulezi, prezice rezultatul pentru `CARTE PARTE` și
pentru `CARTE AAAAA`. Apoi verifică folosind programul compilat.

Înainte să modifici algoritmul, găsește în cod clasa de bază, clasa
derivată și linia care face apelul prin referința la clasa de bază.

## Legătura cu website-ul, pas cu pas

1. `joc.js` trimite cuvântul la `/incercare` când apeși ENTER.
2. `server.py` verifică cele cinci litere și dicționarul englezesc.
3. `motor_cpp.py` pornește executabilul cu două argumente: secretul și încercarea.
4. C++ compară literele și scrie cinci coduri pe ieșirea standard.
5. Python pune rezultatul în JSON; JavaScript aplică clasele CSS.

Apelul care leagă limbajele este:

`subprocess.run([str(MOTOR), secret, incercare], ...)`

Lista conține programul și argumentele lui; nu construim o comandă de shell.
`check=True` detectează erorile de execuție, iar `timeout=5` limitează așteptarea.

Pentru secretul `APPLE` și încercarea `ALLEY`, rezultatul este `VG_G_`:
A este verde, primul L galben, al doilea L gri, E galben și Y gri.

În JavaScript, `randCurent` începe de la 0. `coloreazaRandul` aplică
clasele `verde`, `galben` sau `gri`. După o încercare validă fără victorie,
indicele crește cu 1 și cuvântul în curs devine gol. Un răspuns de eroare
păstrează cuvântul și rândul, ca să poți corecta încercarea.

La victorie sau după șase încercări valide, tastatura se blochează.
În etapa actuală, tabla și numărul încercărilor sunt păstrate în browser:
reîncărcarea paginii începe o tablă nouă. Secretul se schimbă la repornirea
serverului. Salvarea unei runde și definiția cuvântului sunt pași ulteriori.

Pentru motor și legătura HTTP:

`py -B -m unittest discover -s tests -v`
