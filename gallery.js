const previews = [...document.querySelectorAll('.poster-preview')];
const dialog = document.querySelector('#poster-dialog');

if (typeof dialog.showModal === 'function') {
  const dialogImage = dialog.querySelector('.poster-dialog-image');
  const title = dialog.querySelector('#poster-dialog-title');
  const count = dialog.querySelector('.poster-count');
  let active = 0;
  let opener;

  function showImage(index) {
    active = (index + previews.length) % previews.length;
    const link = previews[active];
    const image = link.querySelector('img');
    title.textContent = link.closest('figure').querySelector('h2').textContent;
    dialogImage.alt = image.alt;
    dialogImage.width = image.width;
    dialogImage.height = image.height;
    dialogImage.src = link.href;
    count.textContent = `${active + 1} / ${previews.length}`;
  }

  for (const [index, link] of previews.entries()) {
    link.setAttribute('aria-haspopup', 'dialog');
    link.addEventListener('click', (event) => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      opener = link;
      showImage(index);
      dialog.showModal();
    });
  }

  for (const button of dialog.querySelectorAll('[data-direction]')) {
    button.addEventListener('click', () => showImage(active + Number(button.dataset.direction)));
  }

  dialog.querySelector('.poster-close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => opener?.focus({ preventScroll: true }));
  dialog.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      showImage(active + (event.key === 'ArrowLeft' ? -1 : 1));
    }
  });
}
