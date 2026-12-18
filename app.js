{
  const aviso = document.getElementById('aviso');
  let relojAviso;
  const avisar = (texto) => {
    if (!aviso) return;
    aviso.textContent = texto;
    clearTimeout(relojAviso);
    relojAviso = setTimeout(() => { aviso.textContent = ''; }, 3500);
  };

  // Copiar el mail al portapapeles (si el navegador no deja, lo selecciona).
  const copiar = document.getElementById('copiar');
  if (copiar) {
    const textoOriginal = copiar.textContent;
    copiar.addEventListener('click', async () => {
      const mail = copiar.dataset.copiar;
      try {
        await navigator.clipboard.writeText(mail);
        copiar.textContent = 'Mail copiado';
        avisar('Copiaste el mail: ' + mail);
      } catch (error) {
        const texto = document.getElementById('mail');
        const rango = document.createRange();
        rango.selectNodeContents(texto);
        const seleccion = window.getSelection();
        seleccion.removeAllRanges();
        seleccion.addRange(rango);
        avisar('El mail quedó seleccionado: copialo con Ctrl+C.');
      }
      setTimeout(() => { copiar.textContent = textoOriginal; }, 3500);
    });
  }

  // Código Konami (↑ ↑ ↓ ↓ ← → ← → B A): prende y apaga el modo CRT.
  const codigo = ['ArrowUp', 'ArrowUp', 'ArrowDown', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'ArrowLeft', 'ArrowRight', 'b', 'a'];
  let paso = 0;
  window.addEventListener('keydown', (evento) => {
    const tecla = evento.key.length === 1 ? evento.key.toLowerCase() : evento.key;
    if (tecla === codigo[paso]) {
      paso += 1;
    } else if (tecla === 'ArrowUp') {
      paso = paso === 2 ? 2 : 1;
    } else {
      paso = 0;
    }
    if (paso === codigo.length) {
      paso = 0;
      const prendido = document.documentElement.classList.toggle('crt');
      avisar(prendido ? 'Código secreto: modo CRT activado. Repetilo para salir.' : 'Modo CRT desactivado.');
    }
  });
}
