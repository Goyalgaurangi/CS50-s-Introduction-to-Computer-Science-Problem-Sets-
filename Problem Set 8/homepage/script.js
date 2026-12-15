document.addEventListener('DOMContentLoaded', function () {
    const helloButton = document.querySelector('#helloButton');
    const helloMessage = document.querySelector('#helloMessage');

    if (helloButton && helloMessage) {
        helloButton.addEventListener('click', function () {
            helloMessage.textContent = 'Hello! Thanks for stopping by. Have a lovely day.';
            helloButton.textContent = 'Hello to you too!';
            helloButton.classList.remove('btn-outline-dark');
            helloButton.classList.add('btn-dark');
        });
    }
});
