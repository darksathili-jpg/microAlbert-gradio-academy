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
    return true;
  } catch {
    return false;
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
const numeros = Array.from({length: Number(progression?.dataset.total ?? 0)}, (_, index) => String(index + 1));
const chapitre = document.querySelector("[data-chapitre]");
const actualiser = () => {
  if (progression) {
    const finis = numeros.filter((numero) => lire(cleProgression(numero)) === "oui").length;
    progression.textContent = `${finis} / ${numeros.length} chapitres terminés`;
  }
};

if (chapitre) {
  const cle = cleProgression(chapitre.dataset.chapitre);
  if (lire(cle) === "oui") {
    chapitre.disabled = true;
    document.querySelector("#etat").textContent = "Chapitre terminé";
  }
  chapitre.addEventListener("click", () => {
    if (!ecrire(cle, "oui")) {
      document.querySelector("#etat").textContent = "Le navigateur ne permet pas d’enregistrer la progression.";
      return;
    }
    chapitre.disabled = true;
    document.querySelector("#etat").textContent = "Chapitre terminé";
  });
}
document.querySelector("#reinitialiser")?.addEventListener("click", () => {
  const resultats = numeros.map((numero) => ecrire(cleProgression(numero), ""));
  if (resultats.every(Boolean)) {
    actualiser();
  } else {
    progression.textContent = "La progression n’a pas pu être réinitialisée.";
  }
});
actualiser();

for (const quiz of document.querySelectorAll(".quiz")) {
  quiz.addEventListener("submit", (event) => {
    event.preventDefault();
    const choix = quiz.querySelector("input:checked");
    if (choix) quiz.querySelector("[role=status]").textContent = choix.dataset.retour;
  });
}
