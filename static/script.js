document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('searchInput');
    const talkCards = document.querySelectorAll('.talk-card');
    const noResultsMsg = document.getElementById('noResults');

    searchInput.addEventListener('input', (e) => {
        const searchTerm = e.target.value.toLowerCase().trim();
        let visibleCount = 0;

        talkCards.forEach(card => {
            const title = card.querySelector('.talk-title').textContent.toLowerCase();
            const description = card.querySelector('.description').textContent.toLowerCase();
            const category = card.dataset.category.toLowerCase();

            // Speakers might not exist for all cards (e.g. Lunch)
            const speakersContainer = card.querySelector('.speakers');
            let speakersText = "";
            if (speakersContainer) {
                speakersText = speakersContainer.textContent.toLowerCase();
            }

            // Check if matches any criteria
            if (title.includes(searchTerm) ||
                description.includes(searchTerm) ||
                category.includes(searchTerm) ||
                speakersText.includes(searchTerm)) {

                card.style.display = 'flex'; // Restore original display type
                visibleCount++;
            } else {
                card.style.display = 'none';
            }
        });

        // Toggle "No Results" message
        if (visibleCount === 0) {
            noResultsMsg.style.display = 'block';
        } else {
            noResultsMsg.style.display = 'none';
        }
    });
});
