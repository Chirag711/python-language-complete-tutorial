const search = document.querySelector("#course-search");
if (search) {
    const lessons = [...document.querySelectorAll("[data-lesson]")];
    const status = document.querySelector("#search-status");
    search.addEventListener("input", () => {
        const terms = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
        let visible = 0;
        for (const lesson of lessons) {
            const text = lesson.textContent.toLowerCase();
            const matches = terms.every(term => text.includes(term));
            lesson.hidden = !matches;
            if (matches) visible++;
        }
        status.textContent = terms.length ? visible + " matching lessons" : "";
    });
}
