document.addEventListener("DOMContentLoaded", function(){
    const btn = document.getElementById('toggle-theme');
    const html = document.documentElement;

    // Al cargar la página, aplica el tema guardado (o 'light' por defecto)
    const savedTheme = localStorage.getItem('theme') || 'light';
    html.setAttribute('data-bs-theme', savedTheme);

    btn.addEventListener('click', function(){
        const current = html.getAttribute('data-bs-theme');
        // op ternario: Si el tema actual es 'dark', el siguiente será 'light'; si no, será 'dark'
        const next = current === 'dark' ? 'light' : 'dark';
        html.setAttribute('data-bs-theme', next);

        // Guarda el tema elegido en el navegador
        localStorage.setItem('theme', next);
    });
});