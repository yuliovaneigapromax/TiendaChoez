const datos = JSON.parse(document.getElementById("manabi").textContent);
const canton = document.querySelector("[name=canton]"), parroquia = document.querySelector("[name=parroquia]");
function cargar() {
  const actual = parroquia.dataset.actual;
  parroquia.replaceChildren(new Option("Parroquia", ""));
  (datos[canton.value] || []).forEach(p => parroquia.add(new Option(p, p, false, p === actual)));
}
canton.addEventListener("change", cargar);
cargar();
