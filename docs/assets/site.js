const lire = (cle, defaut = "") => {
  try {
    return localStorage.getItem(cle) ?? defaut;
  } catch {
    return defaut;
  }
};

const ecrire = (cle, valeur) => {
  try {
    localStorage.setItem(cle, valeur);
  } catch {
    // Le réglage reste utilisable sur la page courante.
  }
};

const theme = document.querySelector("#theme");
theme.value = lire("academy-theme", "clair");
if (!theme.value) theme.value = "clair";
document.documentElement.dataset.theme = theme.value;
theme.addEventListener("change", () => {
  document.documentElement.dataset.theme = theme.value;
  ecrire("academy-theme", theme.value);
});

const normaliser = (texte) => texte.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase().trim();
const recherche = document.querySelector("#recherche");
if (recherche) {
  const cartes = [...document.querySelectorAll(".card")];
  recherche.addEventListener("input", () => {
    const requete = normaliser(recherche.value);
    for (const carte of cartes) carte.hidden = !normaliser(carte.textContent).includes(requete);
    const visibles = cartes.filter((carte) => !carte.hidden).length;
    document.querySelector("#resultats").textContent = visibles === 0 ? "Aucun chapitre." : `${visibles} chapitre(s).`;
  });
}

const cleProgression = (numero) => `academy-chapitre-${numero}`;
const progression = document.querySelector("#progression");
const chapitre = document.querySelector("[data-chapitre]");
const actualiser = () => {
  if (progression) {
    const finis = ["1", "2", "3"].filter((numero) => lire(cleProgression(numero)) === "oui").length;
    progression.textContent = `${finis} / 3 chapitres terminés`;
  }
};

if (chapitre) {
  const cle = cleProgression(chapitre.dataset.chapitre);
  if (lire(cle) === "oui") {
    chapitre.disabled = true;
    document.querySelector("#etat").textContent = "Chapitre terminé";
  }
  chapitre.addEventListener("click", () => {
    ecrire(cle, "oui");
    chapitre.disabled = true;
    document.querySelector("#etat").textContent = "Chapitre terminé";
  });
}
document.querySelector("#reinitialiser")?.addEventListener("click", () => {
  for (const numero of ["1", "2", "3"]) ecrire(cleProgression(numero), "");
  actualiser();
});
actualiser();

for (const quiz of document.querySelectorAll(".quiz")) {
  quiz.addEventListener("submit", (event) => {
    event.preventDefault();
    const choix = quiz.querySelector("input:checked");
    if (choix) quiz.querySelector("[role=status]").textContent = choix.dataset.retour;
  });
}
