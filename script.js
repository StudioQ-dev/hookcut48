const form = document.querySelector('#brief-form');
const note = document.querySelector('#form-note');
const contactUrl = document.body.dataset.contactUrl?.trim();

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const data = new FormData(form);
  const brief = [
    '[훅컷48 가능 여부 문의]',
    `브랜드 / 담당자: ${data.get('name')}`,
    `상품 링크: ${data.get('product')}`,
    `활용 채널: ${data.get('channel')}`,
    `현재 가장 바꾸고 싶은 지점: ${data.get('point')}`,
  ].join('\n');

  try {
    await navigator.clipboard.writeText(brief);
    note.textContent = '신청 내용이 복사됐습니다. 연결된 문의창에 붙여넣어 주세요.';
  } catch {
    note.textContent = brief;
  }

  if (contactUrl) {
    window.open(contactUrl, '_blank', 'noopener,noreferrer');
  } else {
    note.textContent = '신청 내용이 복사됐습니다. 문의 채널 연결 후 바로 전송할 수 있습니다.';
  }
});

document.querySelectorAll('a[href^="#"]').forEach((link) => {
  link.addEventListener('click', (event) => {
    const target = document.querySelector(link.getAttribute('href'));
    if (!target) return;
    event.preventDefault();
    target.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
});
