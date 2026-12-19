const randuri = document.querySelectorAll(".tabla .rand");
const taste = document.querySelectorAll(".tasta");
const mesaj = document.querySelector("#mesaj");

const claseCulori = { V: "verde", G: "galben", _: "gri" };

let randCurent = 0;
let cuvant = "";
let inAsteptare = false;
let terminat = false;

function actualizeazaRandul() {
    const casute = randuri[randCurent].querySelectorAll(".casuta");
    casute.forEach((casuta, pozitie) => {
        casuta.textContent = cuvant[pozitie] || "";
    });
}

function coloreazaRandul(rezultat) {
    const casute = randuri[randCurent].querySelectorAll(".casuta");
    casute.forEach((casuta, pozitie) => {
        casuta.classList.add(claseCulori[rezultat[pozitie]]);
    });
}

function terminaJocul(text) {
    terminat = true;
    mesaj.textContent = text;
    taste.forEach((buton) => {
        buton.disabled = true;
    });
}

async function proceseazaTasta(tasta) {
    if (inAsteptare || terminat) return;
    if (tasta === "ENTER") {
        if (cuvant.length !== 5) {
            mesaj.textContent = "Introdu exact cinci litere.";
            return;
        }
        inAsteptare = true;
        mesaj.textContent = "Se verifică…";
        try {
            const raspuns = await fetch("/incercare", {
                method: "POST",
                body: new URLSearchParams({ cuvant }),
            });
            const date = await raspuns.json();

            // Un cuvânt respins nu colorează și nu consumă rândul.
            if (!raspuns.ok || !date.valid) {
                mesaj.textContent = date.mesaj;
                return;
            }
            if (typeof date.rezultat !== "string" || !/^[VG_]{5}$/.test(date.rezultat)) {
                throw new Error("Rezultat C++ invalid.");
            }
            coloreazaRandul(date.rezultat);

            if (date.rezultat === "VVVVV") {
                terminaJocul("Felicitări! Ai ghicit cuvântul.");
                return;
            }
            randCurent += 1;
            cuvant = "";
            if (randCurent === randuri.length) {
                terminaJocul("Ai folosit toate cele șase încercări. Joc încheiat.");
            } else {
                mesaj.textContent = "Încercarea " + (randCurent + 1) + " din " + randuri.length + ".";
            }
        } catch {
            mesaj.textContent = "Verificarea nu a reușit. Încearcă din nou.";
        } finally {
            inAsteptare = false;
        }
        return;
    }
    if (tasta === "⌫") {
        cuvant = cuvant.slice(0, -1);
    } else if (/^[A-Z]$/.test(tasta) && cuvant.length < 5) {
        cuvant += tasta;
    } else {
        return;
    }
    mesaj.textContent = "";
    actualizeazaRandul();
}

taste.forEach((buton) => {
    buton.addEventListener("click", () => {
        proceseazaTasta(buton.textContent.trim());
    });
});

document.addEventListener("keydown", (event) => {
    if (event.ctrlKey || event.altKey || event.metaKey || event.isComposing) return;
    const tasta = event.key === "Backspace" ? "⌫" : event.key.toUpperCase();
    if (tasta === "ENTER" || tasta === "⌫" || /^[A-Z]$/.test(tasta)) {
        event.preventDefault();
        proceseazaTasta(tasta);
    }
});
