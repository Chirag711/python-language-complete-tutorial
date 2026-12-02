const search = document.querySelector("#course-search");
if (search) {
    const lessons = [...document.querySelectorAll("[data-lesson]")];
    const groups = [...document.querySelectorAll(".grid")];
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
        for (const group of groups) {
            const noneVisible = !group.querySelector("[data-lesson]:not([hidden])");
            group.hidden = noneVisible;
            group.previousElementSibling.hidden = noneVisible;
        }
        const noun = visible === 1 ? "lesson" : "lessons";
        status.textContent = terms.length ? visible + " matching " + noun : "";
    });
}
