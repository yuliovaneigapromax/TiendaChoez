document.querySelectorAll(".foto-editor").forEach(caja => {
  const vista = caja.querySelector(".vista"), archivo = caja.querySelector("[type=file]");
  const borrar = caja.querySelector("[type=checkbox]"), aviso = caja.querySelector(".aviso");
  const menu = caja.querySelector("details");
  function mostrar(url) {
    const el = document.createElement(url ? "img" : "i");
    if (url) el.src = url; else el.className = "fas " + vista.dataset.icono;
    vista.replaceChildren(el);
    menu.open = false;
  }
  archivo.onchange = () => {
    if (!archivo.files[0]) return;
    borrar.checked = false;
    mostrar(URL.createObjectURL(archivo.files[0]));
    aviso.textContent = "Pulsa Guardar para aplicar el cambio";
  };
  caja.querySelector(".quitar").onclick = () => {
    archivo.value = "";
    borrar.checked = true;
    mostrar("");
    aviso.textContent = "Se eliminará al guardar";
  };
});
