// Fade-in para la tarjeta Pokémon
const pokemonCard = document.querySelector(".pokemon-card");
if (pokemonCard) {
    pokemonCard.style.opacity = 0;
    pokemonCard.style.transition = "opacity 0.8s ease, transform 0.3s ease";
    setTimeout(() => {
        pokemonCard.style.opacity = 1;
    }, 100);

    // Efecto hover “zoom” en la tarjeta
    pokemonCard.addEventListener("mouseenter", () => {
        pokemonCard.style.transform = "scale(1.05)";
    });
    pokemonCard.addEventListener("mouseleave", () => {
        pokemonCard.style.transform = "scale(1)";
    });
}

// Efecto hover en el botón de búsqueda
const searchButton = document.querySelector("button[type='submit']");
if (searchButton) {
    searchButton.addEventListener("mouseenter", () => {
        searchButton.style.backgroundColor = "#e6b800"; // más oscuro
        searchButton.style.transform = "scale(1.05)";
    });
    searchButton.addEventListener("mouseleave", () => {
        searchButton.style.backgroundColor = "#ffcb05"; // original
        searchButton.style.transform = "scale(1)";
    });
}

