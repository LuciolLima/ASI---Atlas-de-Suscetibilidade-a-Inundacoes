// ASI Custom JavaScript for MkDocs Material

document.addEventListener('DOMContentLoaded', () => {
  // Auto-copy code blocks with feedback
  document.querySelectorAll('pre code').forEach(block => {
    const btn = document.createElement('button');
    btn.className = 'md-clipboard';
    btn.innerHTML = '📋 Copiar';
    btn.style.cssText = `
      position: absolute;
      top: 0.5rem;
      right: 0.5rem;
      padding: 0.25rem 0.5rem;
      font-size: 0.7rem;
      font-family: 'IBM Plex Mono', monospace;
      background: var(--md-primary-fg-color);
      color: white;
      border: none;
      border-radius: 4px;
      cursor: pointer;
      opacity: 0;
      transition: opacity 0.2s;
    `;
    block.parentElement.style.position = 'relative';
    block.parentElement.appendChild(btn);

    block.parentElement.addEventListener('mouseenter', () => btn.style.opacity = '1');
    block.parentElement.addEventListener('mouseleave', () => btn.style.opacity = '0');

    btn.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(block.textContent);
        btn.innerHTML = '✅ Copiado!';
        btn.style.background = '#2ECC71';
        setTimeout(() => {
          btn.innerHTML = '📋 Copiar';
          btn.style.background = 'var(--md-primary-fg-color)';
        }, 2000);
      } catch (e) {
        btn.innerHTML = '❌ Erro';
        btn.style.background = '#E74C3C';
        setTimeout(() => {
          btn.innerHTML = '📋 Copiar';
          btn.style.background = 'var(--md-primary-fg-color)';
        }, 2000);
      }
    });
  });

  // Smooth scroll for anchor links
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', e => {
      const target = document.querySelector(anchor.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        history.pushState(null, '', anchor.getAttribute('href'));
      }
    });
  });

  // Add version badge to h1 on index
  const h1 = document.querySelector('.md-content h1');
  if (h1 && window.location.pathname.endsWith('/') || window.location.pathname.endsWith('/index.html')) {
    const badge = document.createElement('span');
    badge.className = 'asi-version-badge';
    badge.textContent = 'v3.1';
    badge.style.marginLeft = '1rem';
    badge.style.verticalAlign = 'middle';
    h1.appendChild(badge);
  }

  // Keyboard shortcut: '/' to focus search
  document.addEventListener('keydown', e => {
    if (e.key === '/' && !e.target.matches('input, textarea')) {
      e.preventDefault();
      const searchInput = document.querySelector('.md-search__input');
      if (searchInput) searchInput.focus();
    }
  });

  // External link indicator
  document.querySelectorAll('.md-content a[href^="http"]').forEach(link => {
    if (!link.hostname.includes(window.location.hostname)) {
      link.setAttribute('target', '_blank');
      link.setAttribute('rel', 'noopener noreferrer');
      const icon = document.createElement('span');
      icon.innerHTML = ' ⤴';
      icon.style.fontSize = '0.7em';
      icon.style.opacity = '0.6';
      link.appendChild(icon);
    }
  });

  console.log('🗺️ ASI MkDocs loaded — Custom JS active');
});
