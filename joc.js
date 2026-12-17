const primulRand = document.querySelector(".tabla .rand");
const casute = primulRand.querySelectorAll(".casuta");
const taste = document.querySelectorAll(".tasta");

let cuvant = "";

function actualizeazaRandul() {
    casute.forEach((casuta, pozitie) => {
        casuta.textContent = cuvant[pozitie] || "";
    });
}

taste.forEach((buton) => {
    buton.addEventListener("click", () => {
        const tasta = buton.textContent.trim();

        if (tasta === "⌫") {
            cuvant = cuvant.slice(0, -1);
        } else if (tasta.length === 1 && cuvant.length < 5) {
            cuvant += tasta;
        }

        actualizeazaRandul();
    });
});