(function() {
    const labels = document.querySelectorAll('.section-label');
    labels.forEach(label => {
        if (!label.hasAttribute('role')) {
            label.setAttribute('role', 'heading');
            label.setAttribute('aria-level', '2');
        }
    });
})();
