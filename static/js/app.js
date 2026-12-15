// PrivacyLens App Core Interactions & Glass Effects

document.addEventListener('DOMContentLoaded', () => {
  // Specular Mouse Hover Effect on Interactive Glass Panels
  const glassCards = document.querySelectorAll('.glass-panel');

  glassCards.forEach(card => {
    card.addEventListener('mousemove', (e) => {
      const rect = card.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      card.style.setProperty('--mouse-x', `${x}px`);
      card.style.setProperty('--mouse-y', `${y}px`);
    });
  });

  // Global Toast / Copy helper
  window.copyToClipboard = function(text, elementId = null) {
    navigator.clipboard.writeText(text).then(() => {
      if (elementId) {
        const el = document.getElementById(elementId);
        if (el) {
          const original = el.innerHTML;
          el.innerHTML = '<i class="fa-solid fa-check" style="color: var(--color-success);"></i> Copied!';
          setTimeout(() => {
            el.innerHTML = original;
          }, 2000);
        }
      } else {
        alert("Copied to clipboard!");
      }
    }).catch(err => {
      console.error('Copy failed:', err);
    });
  };
});
