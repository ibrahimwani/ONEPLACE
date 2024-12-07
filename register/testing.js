    // Search chapters
    function searchChapters() {
        const input = document.getElementById('searchInput').value.toLowerCase();
        const chapters = document.querySelectorAll('.chapter');
        chapters.forEach(chapter => {
          const text = chapter.innerText.toLowerCase();
          if (text.includes(input)) {
            chapter.style.display = 'block';
          } else {
            chapter.style.display = 'none';
          }
        });
      }
  