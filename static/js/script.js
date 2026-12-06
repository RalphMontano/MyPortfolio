document.addEventListener("DOMContentLoaded", () => {

    /* ===== 1. SMOOTH SCROLLING ===== */

    const navigationLinks = document.querySelectorAll(
        '.nav-links a[href^="#"], .hero-buttons a[href^="#"]'
    );

    navigationLinks.forEach(link => {
        link.addEventListener("click", event => {
            const targetId = link.getAttribute("href");
            const target = document.querySelector(targetId);

            if (target) {
                event.preventDefault();

                target.scrollIntoView({
                    behavior: "smooth",
                    block: "start"
                });
            }
        });
    });


    /* ===== 2. SCROLL REVEAL ANIMATIONS ===== */

    const revealElements = document.querySelectorAll(
        ".about-card, .skill-card, .project-card"
    );

    if ("IntersectionObserver" in window) {

        const revealObserver = new IntersectionObserver(
            (entries, observer) => {

                entries.forEach(entry => {

                    if (entry.isIntersecting) {
                        entry.target.classList.add("visible");
                        observer.unobserve(entry.target);
                    }

                });

            },
            {
                threshold: 0.15
            }
        );

        revealElements.forEach(element => {
            element.classList.add("reveal");
            revealObserver.observe(element);
        });

    }


    /* ===== 3. NAVIGATION SCROLL EFFECT ===== */

    const header = document.querySelector("header");

    function updateHeader() {

        if (header) {
            header.classList.toggle(
                "scrolled",
                window.scrollY > 30
            );
        }

    }

    window.addEventListener("scroll", updateHeader, {
        passive: true
    });

    updateHeader();


    /* ===== 4. CURRENT YEAR ===== */

    const yearElement = document.querySelector("#current-year");

    if (yearElement) {
        yearElement.textContent = new Date().getFullYear();
    }


    /* ===== 5. BUTTON INTERACTION ===== */

    const buttons = document.querySelectorAll(
        ".btn-primary, .btn-secondary"
    );

    buttons.forEach(button => {

        button.addEventListener("mouseenter", () => {
            button.classList.add("button-hover");
        });

        button.addEventListener("mouseleave", () => {
            button.classList.remove("button-hover");
        });

    });


    /* ===== 6. CONSOLE MESSAGE ===== */

    console.log(
        "%cWelcome to Ralph's Portfolio!",
        "color: #c084fc; font-size: 18px; font-weight: bold;"
    );

});
