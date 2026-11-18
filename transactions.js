const entree = document.getElementById("euro");
const resultat = document.getElementById("xaf");

function convertir() {
    const montantEuro = ecouteur.value;
    resultat.textContent = montantEuro * 655
}

entree.addEventListener("input", convertir);
